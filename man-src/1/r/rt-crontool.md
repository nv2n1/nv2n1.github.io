---
title: "rt-crontool(1)"
name: "rt-crontool"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rt-crontool/"
description: "rt-crontool – Command-line interface to Request Tracker"
---

<p>rt-crontool – Command-line interface to Request Tracker</p> <h2>SYNOPSIS</h2>
<pre><code>    # find all active tickets in the queue 'general' and set their priority to 99 if they are overdue:
    rt-crontool \
      --search RT::Search::ActiveTicketsInQueue  --search-arg general \
      --condition RT::Condition::Overdue \
      --action RT::Action::SetPriority --action-arg 99 \
      --verbose
    # Escalate tickets
      rt-crontool \
        --search RT::Search::ActiveTicketsInQueue  --search-arg general \
        --action RT::Action::EscalatePriority
    # Process tickets in parallel
      rt-crontool \
        --search RT::Search::ActiveTicketsInQueue  --search-arg general \
        --action RT::Action::SomeTimeConsumingAction
        --max-processes 10 --max-tickets-per-process 100
    # Combine multiple actions:
    # Find all tickets that are 'new' or 'stalled' and set their priority to 99 if they are overdue
    # also, escalate them and set their status to open:
      rt-crontool \
        --search RT::Search::FromSQL \
        --search-arg "(Status='new' OR Status = 'stalled')" \
        --condition RT::Condition::Overdue \
        --action RT::Action::SetPriority \
        --action-arg 99 \
        --action RT::Action::LinearEscalate \
        --action-arg "RecordTransaction: 1" \
        --action RT::Action::SetStatus \
        --action-arg open</code></pre><h2>DESCRIPTION</h2>
<p>This script is a tool to act on tickets from an external scheduling tool, such as cron.</p>
<p>Security:</p>
<p>This tool allows the user to run arbitrary Perl modules from within RT. If this tool were setgid, a hostile local user could use this tool to gain administrative access to RT. It is incredibly important that non-privileged users not be allowed to run this tool. It is suggested that you create a non-privileged Unix user with the correct group membership and RT access to run this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt>search</dt> 
<dd>Specify the search module you want to use</dd> 
<dt>search-arg</dt> 
<dd>An argument to pass to --search</dd> 
<dt>condition</dt> 
<dd>Specify the condition module you want to use</dd> 
<dt>condition-arg</dt> 
<dd>An argument to pass to --condition</dd> 
<dt>action</dt> 
<dd>Specify the action module you want to use. <p>This option may be repeated to apply multiple actions to found tickets.</p> </dd> 
<dt>action-arg</dt> 
<dd>An argument to pass to --action. <p>This option may be repeated to pass corresponding arguments to multiple calls of --action. In this case, each --action-arg option must come after the --action argument it applies to. Actions with no --action-arg must come at the end.</p> </dd> 
<dt>template</dt> 
<dd>Specify name or id of template(s) you want to use</dd> 
<dt>transaction</dt> 
<dd>Specify if you want to use either 'first', 'last' or 'all' transactions</dd> 
<dt>transaction-type</dt> 
<dd>Specify the comma separated list of transactions' types you want to use</dd> 
<dt>reload-ticket</dt> 
<dd>Reload ticket before processing in tickets iteration. This is to refresh ticket metadata, which is useful especially for long-running jobs.</dd> 
<dt>max-processes</dt> 
<dd>Specify the max number of children to maintain. This implies parallel processing, which is false by default.</dd> 
<dt>max-tickets-per-process</dt> 
<dd>Specify the max number of tickets to process in each child. Only take effect with --max-processes. Default is 100.</dd> 
<dt>log</dt> 
<dd>Adjust LogToSTDERR config option</dd> 
<dt>verbose</dt> 
<dd>Output status updates to STDOUT</dd> 
<dt>dry-run</dt> 
<dd>Actions are composed of 2 parts: &quot;Prepare&quot; and &quot;Commit&quot;. &quot;dry-run&quot; skips the &quot;Commit&quot; part.</dd>
</dl>
