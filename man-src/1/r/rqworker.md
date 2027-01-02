---
title: "rqworker(1)"
name: "rqworker"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rqworker/"
description: "rqworker – Command line monitor to start an RQ worker."
---

<p>rqworker – Command line monitor to start an RQ worker.</p> <h2>SYNOPSIS</h2>
<pre><code>rqworker [OPTIONS] [QUEUES]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>rqworker is a command-line monitor to start an RQ worker. It is part of python-rq module package. A worker is a Python process that typically runs in the background and exists solely as a work horse to perform lengthy or blocking tasks that you don’t want to perform inside web processes.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--burst</b></dt> 
<dd>Run in burst mode (quit after all work is done)</dd> 
<dt><b>--logging_level</b> <i>TEXT </i></dt> 
<dd>Set logging level</dd> 
<dt><b>--log-format</b> <i>TEXT </i></dt> 
<dd>Set the format of the logs</dd> 
<dt><b>--date-format</b> <i>TEXT </i></dt> 
<dd>Set the date format of the logs</dd> 
<dt><b>-n, --name </b> <i>TEXT </i></dt> 
<dd>Specify a different name</dd> 
<dt><b>--results-ttl</b> <i>INTEGER </i></dt> 
<dd>Default results timeout to be used</dd> 
<dt><b>--worker-ttl</b> <i>INTEGER </i></dt> 
<dd>Default worker timeout to be used</dd> 
<dt><b>--maintenance-interval-ttl</b> <i>INTEGER </i></dt> 
<dd>Maintenance task interval (in seconds) to be used</dd> 
<dt><b>--job-monitoring-interval</b> <i>INTEGER </i></dt> 
<dd>Default job monitoring interval to be used</dd> 
<dt><b>--disable-job-desc-logging </b></dt> 
<dd>Turn off description logging.</dd> 
<dt><b>-v, --verbose </b></dt> 
<dd>Show more output</dd> 
<dt><b>-q, --quiet </b></dt> 
<dd>Show less output</dd> 
<dt><b>--sentry-ca-certs</b> <i>TEXT </i></dt> 
<dd>Path to CRT file for Sentry DSN</dd> 
<dt><b>--sentry-debug</b> <i>TEXT </i></dt> 
<dd>Enable debug</dd> 
<dt><b>--sentry-dsn</b>  <i>TEXT</i><b>R</b></dt> 
<dd>Report exceptions to this Sentry DSN</dd> 
<dt><b>--exception-handler</b> <i>TEXT</i></dt> 
<dd>Exception handler(s) to use</dd> 
<dt><b>--pid</b>  <i>TEXT</i></dt> 
<dd>Write the process ID number to a file at the specified path</dd> 
<dt><b>-d, --disable-default-exception-handler</b></dt> 
<dd>Disable RQ's default exception handler</dd> 
<dt><b>--max-jobs</b> <i>INTEGER</i></dt> 
<dd>Maximum number of jobs to execute</dd> 
<dt><b>--max-idle-time</b> <i>INTEGER</i></dt> 
<dd>Maximum seconds to stay alive without jobs to execute</dd> 
<dt><b>-s, --with-scheduler</b></dt> 
<dd>Run worker with scheduler</dd> 
<dt><b>-S, --serializer</b> <i>TEXT</i></dt> 
<dd>Run worker with custom serializer</dd> 
<dt><b>-ds, --dequeue-strategy</b> <i>TEXT</i></dt> 
<dd>Sets a custom stratey to dequeue from multiple queues</dd> 
<dt><b>-S, --serializer</b> <i>TEXT</i></dt> 
<dd>Path to serializer, defaults to rq.serializers.DefaultSerializer</dd> 
<dt><b>-P, --path</b> <i>TEXT</i></dt> 
<dd>Specify the import path.</dd> 
<dt><b>--connection-class</b> <i>TEXT</i></dt> 
<dd>Redis client class to use</dd> 
<dt><b>--queue-class</b> <i>TEXT</i></dt> 
<dd>RQ Queue class to use</dd> 
<dt><b>-j, --job-class</b> <i>TEXT</i>RQ Job class to use</dt> 
 
<dt><b>-w, --worker-class</b> <i>TEXT</i></dt> 
<dd>RQ Worker class to use</dd> 
<dt><b>-c, --config</b> <i>TEXT</i></dt> 
<dd>Module containing RQ settings.</dd> 
<dt><b>-u, --url</b> <i>TEXT</i></dt> 
<dd>URL describing Redis connection details.</dd> 
<dt><b>--help</b></dt> 
<dd>Show help message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rq(1),</b> <b>rqinfo(1),</b> <br/> <a href="https://python-rq.org/docs/">Full rq documentation</a></p>
