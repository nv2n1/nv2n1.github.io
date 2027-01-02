---
title: "celery-migrate(1)"
name: "celery-migrate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-migrate/"
description: "celery-migrate – Migrate tasks from one broker to another."
---

<p>celery-migrate – Migrate tasks from one broker to another.</p> <h2>SYNOPSIS</h2>
<pre><code>celery migrate [OPTIONS] SOURCE DESTINATION</code></pre><h2>DESCRIPTION</h2>
<p>Migrate tasks from one broker to another.</p>
<p>Warning:</p>
<p> <br/> This command is experimental, make sure you have a backup of <br/> the tasks before you continue.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n,</b> --limit INTEGER</dt> 
<dd>Number of tasks to consume.</dd> 
<dt><b>-t,</b> --timeout FLOAT</dt> 
<dd>Timeout in seconds waiting for tasks.</dd> 
<dt><b>-a,</b> --ack-messages</dt> 
<dd>Ack messages from source broker.</dd> 
<dt><b>-T,</b> --tasks TEXT</dt> 
<dd>List of task names to filter on.</dd> 
<dt><b>-Q,</b> --queues TEXT</dt> 
<dd>List of queues to migrate.</dd> 
<dt><b>-F,</b> --forever</dt> 
<dd>Continually migrate tasks until killed.</dd>
</dl>
