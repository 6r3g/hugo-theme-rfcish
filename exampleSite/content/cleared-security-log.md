---
title: "Spotting a cleared Security log"
date: 2026-11-23
author: "A. Martin"
description: "Event 1102, and the same search in PowerShell, KQL, SOL, Sigma and Splunk SPL."
categories: ["Security"]
tags: ["windows", "detection", "kql", "splunk", "sigma"]
---

## Introduction

When the Security log of a Windows machine is cleared, Windows writes event
1102 in the fresh log, with the account that cleared it. An attacker who
wipes their tracks leaves this one behind.

This post shows the same search in five languages. KQL, SOL and SPL are
coloured by the theme itself, since Chroma, the highlighter of Hugo, does
not know them. Mark their blocks `kusto` and `splunk-spl`: Obsidian colours
those names too.

> [!important]
> Event 1102 is written whatever the audit policy, so this search works even
> where nothing else is audited.

## PowerShell

```powershell {title="Clearings of the Security log"}
Get-WinEvent -FilterHashtable @{ LogName = 'Security'; Id = 1102 } -ErrorAction SilentlyContinue |
  ForEach-Object {
    $u = ([xml]$_.ToXml()).Event.UserData.LogFileCleared
    [pscustomobject]@{ Time = $_.TimeCreated; User = "$($u.SubjectDomainName)\$($u.SubjectUserName)" }
  }
```

## KQL (Microsoft Sentinel)

```kusto {title="Security log cleared"}
SecurityEvent
| where TimeGenerated > ago(30d) and EventID == 1102
| extend Account = coalesce(SubjectUserName, extract(@"<SubjectUserName>([^<]+)</SubjectUserName>", 1, EventData))
| project TimeGenerated, Computer, Account, SubjectDomainName
```

## SOL (Sekoia)

SOL looks like KQL, so the same `kusto` name colours it in Obsidian.

```kusto {title="Security log cleared"}
events
| where timestamp > ago(30d) and event.code == '1102'
| select timestamp, host.hostname, user.name, user.domain
```

## Sigma

```yaml {title="Security log cleared (extract of the SigmaHQ rule)"}
title: Security Eventlog Cleared
logsource:
    product: windows
    service: security
detection:
    selection:
        EventID: 1102
        Provider_Name: Microsoft-Windows-Eventlog
    condition: selection
level: high
```

## Splunk SPL

```splunk-spl {title="Security log cleared"}
index=wineventlog source="XmlWinEventLog:Security" EventCode=1102
| stats count, latest(_time) as last by host, SubjectUserName
| convert ctime(last)
```

## Noise

A machine being rebuilt, or an agent that resets the log when it is
installed, clears the log for good reasons. Keep a list of such hosts
rather than lowering the level of the rule.
