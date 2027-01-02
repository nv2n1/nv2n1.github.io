---
title: "celery(1)"
name: "celery"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery/"
description: "celery – Celery command entrypoint."
---

<p>celery – Celery command entrypoint.</p> <h2>SYNOPSIS</h2>
<pre><code>celery [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Celery command entrypoint.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A,</b> --app TEXT</dt> 
 
<dt><b>-b,</b> --broker TEXT</dt> 
 
<dt><b>--result-backend</b> TEXT</dt> 
 
<dt><b>--loader</b> TEXT</dt> 
 
<dt><b>--config</b> TEXT</dt> 
 
<dt><b>--workdir</b> PATH</dt> 
 
<dt><b>-C,</b> --no-color</dt> 
 
<dt><b>-q,</b> --quiet</dt> 
 
<dt><b>--version</b></dt> 
 
<dt><b>--skip-checks</b></dt> 
<dd>Skip Django core checks on startup. Setting the SKIP_CHECKS environment variable to any non-empty string will have the same effect.</dd>
</dl> <h2>COMMANDS</h2>
<p><b>report</b> <br/> Shows information useful to include in... <br/> See <b>celery-report(1)</b> for full documentation on the <b>report</b> command.</p>
<p><b>purge</b> <br/> Erase all messages from all known task... <br/> See <b>celery-purge(1)</b> for full documentation on the <b>purge</b> command.</p>
<p><b>call</b> <br/> Call a task by name. <br/> See <b>celery-call(1)</b> for full documentation on the <b>call</b> command.</p>
<p><b>beat</b> <br/> Start the beat periodic task scheduler. <br/> See <b>celery-beat(1)</b> for full documentation on the <b>beat</b> command.</p>
<p><b>list</b> <br/> Get info from broker. <br/> See <b>celery-list(1)</b> for full documentation on the <b>list</b> command.</p>
<p><b>result</b> <br/> Print the return value for a given task id. <br/> See <b>celery-result(1)</b> for full documentation on the <b>result</b> command.</p>
<p><b>migrate</b> <br/> Migrate tasks from one broker to another. <br/> See <b>celery-migrate(1)</b> for full documentation on the <b>migrate</b> command.</p>
<p><b>status</b> <br/> Show list of workers that are online. <br/> See <b>celery-status(1)</b> for full documentation on the <b>status</b> command.</p>
<p><b>worker</b> <br/> Start worker instance. <br/> See <b>celery-worker(1)</b> for full documentation on the <b>worker</b> command.</p>
<p><b>events</b> <br/> Event-stream utilities. <br/> See <b>celery-events(1)</b> for full documentation on the <b>events</b> command.</p>
<p><b>inspect</b> <br/> Inspect the workers by sending them the... <br/> See <b>celery-inspect(1)</b> for full documentation on the <b>inspect</b> command.</p>
<p><b>control</b> <br/> Send the COMMAND control command to the... <br/> See <b>celery-control(1)</b> for full documentation on the <b>control</b> command.</p>
<p><b>graph</b> <br/> The ``celery graph`` command. <br/> See <b>celery-graph(1)</b> for full documentation on the <b>graph</b> command.</p>
<p><b>upgrade</b> <br/> Perform upgrade between versions. <br/> See <b>celery-upgrade(1)</b> for full documentation on the <b>upgrade</b> command.</p>
<p><b>logtool</b> <br/> The ``celery logtool`` command. <br/> See <b>celery-logtool(1)</b> for full documentation on the <b>logtool</b> command.</p>
<p><b>amqp</b> <br/> AMQP Administration Shell. <br/> See <b>celery-amqp(1)</b> for full documentation on the <b>amqp</b> command.</p>
<p><b>shell</b> <br/> Start shell session with convenient access... <br/> See <b>celery-shell(1)</b> for full documentation on the <b>shell</b> command.</p>
<p><b>multi</b> <br/> Start multiple worker instances. <br/> See <b>celery-multi(1)</b> for full documentation on the <b>multi</b> command.</p>
