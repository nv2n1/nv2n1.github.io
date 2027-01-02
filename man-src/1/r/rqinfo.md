---
title: "rqinfo(1)"
name: "rqinfo"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rqinfo/"
description: "rqinfo – Command line monitor for RQ"
---

<p>rqinfo – Command line monitor for RQ</p> <h2>SYNOPSIS</h2>
<pre><code>rqinfo [OPTIONS] [QUEUES]...</code></pre><h2>DESCRIPTION</h2>
<p>RQ is a command-line monitor for rq. It is part of python-rq module package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i, --interval</b> <i>FLOAT</i></dt> 
<dd>Updates stats every N seconds (default: don’t poll)</dd> 
<dt><b>-r, --raw</b></dt> 
<dd>Print only the raw numbers, no bar charts</dd> 
<dt><b>-Q, --only-queues</b></dt> 
<dd>Show only queue info</dd> 
<dt><b>-W, --only-workers</b></dt> 
<dd>Show only worker info</dd> 
<dt><b>-R, --by-queue</b></dt> 
<dd>Shows workers by queue</dd> 
<dt><b>-S, --serializer</b> <i>TEXT</i></dt> 
<dd>Path to serializer, defaults to rq.serializers.DefaultSerializer</dd> 
<dt><b>-P</b>, <b>--path</b> <i>TEXT</i></dt> 
<dd>Specify the import path.</dd> 
<dt><b>--connection-class</b> <i>TEXT</i></dt> 
<dd>Redis client class to use</dd> 
<dt><b>--queue-class</b> <i>TEXT</i></dt> 
<dd>RQ Queue class to use</dd> 
<dt><b>-j</b>, <b>--job-class</b> <i>TEXT</i></dt> 
<dd>RQ Job class to use</dd> 
<dt><b>-w</b>, <b>--worker-class</b> <i>TEXT</i></dt> 
<dd>RQ Worker class to use</dd> 
<dt><b>-c</b>, <b>--config</b> <i>TEXT</i></dt> 
<dd>Module containing RQ settings.</dd> 
<dt><b>-u, --url</b> <i>TEXT</i></dt> 
<dd>URL describing Redis connection details.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rq(1),</b> <b>rqworker(1),</b> <br/> <a href="https://python-rq.org/docs/">Full rq documentation</a></p>
