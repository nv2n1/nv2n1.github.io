---
title: "rq(1)"
name: "rq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rq/"
description: "rq – RQ command line tool."
---

<p>rq – RQ command line tool.</p> <h2>SYNOPSIS</h2>
<pre><code>rq [OPTIONS] COMMAND [ARGS] ...</code></pre><h2>DESCRIPTION</h2>
<p>RQ command line tool. This command is part of rq python module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>empty</b></dt> 
<dd>Empty given queues.</dd> 
<dt><b>info</b></dt> 
<dd>RQ command-line monitor.</dd> 
<dt><b>enqueue</b></dt> 
<dd>Enqueues a job from the command line.</dd> 
<dt><b>requeue</b></dt> 
<dd>Requeue failed jobs.</dd> 
<dt><b>resume</b></dt> 
<dd>Resumes processing of queues, that where suspended with `rq...</dd> 
<dt><b>suspend</b></dt> 
<dd>Suspends all workers, to resume run 'rq resume'</dd> 
<dt><b>worker</b></dt> 
<dd>Starts an RQ worker.</dd> 
<dt><b>worker-pool</b></dt> 
<dd>Starts an RQ worker pool.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rqinfo(1),</b> <b>rqworker(1),</b> <br/> <a href="https://python-rq.org/docs/">Full rq documentation</a></p>
