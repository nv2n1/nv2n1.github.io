---
title: "barman-terminate-process(1)"
name: "barman-terminate-process"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-terminate-process/"
description: "barman-terminate-process – Barman Sub-Commands"
---

<p>barman-terminate-process – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>terminate-process SERVER_NAME TASK_NAME</code></pre><h2>DESCRIPTION</h2>
<p>The <b>barman terminate-process</b> command terminates an active Barman subprocess on a specified server. The target process is identified by its task name (for example, <b>backup</b> or <b>receive-wal</b>). Note that only processes that are running on the server level can be terminated, so global processes like <b>cron</b> or <b>config-update</b> can not be terminated by this command.</p>
<p>You can also use the output of <b>barman list-processes</b> to display all active processes for a given server and determine which tasks can be terminated. More details about this command can be found in barman list-processes.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The name of the server where the subprocess is running.</dd> 
<dt><b><b>TASK_NAME</b></b></dt> 
<dd>The task name that identifies the subprocess to be terminated.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
