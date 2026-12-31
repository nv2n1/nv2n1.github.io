---

title: "carbon-aggregator(1)"
name: "carbon-aggregator"
section: "1"
letter: "c"
url: "/docs/linux/man/1-carbon-aggregator/"
description: "carbon-aggregator – buffer metrics over time before reporting to carbon-cache"
---

<p>carbon-aggregator – buffer metrics over time before reporting to carbon-cache</p> <h2>SYNOPSIS</h2>
<pre><code>carbon-aggregator [options] start</code></pre><h2>DESCRIPTION</h2>
<p>carbon-aggregator can be run in front of carbon-cache to buffer metrics over time before reporting them into whisper.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the embedded help.</dd> 
<dt><b>--debug</b></dt> 
<dd>Run in the foreground, log to stdout</dd> 
<dt><b>--profile=PROFILE</b></dt> 
<dd>Record performance profile data to the given file</dd> 
<dt><b>--pidfile=PIDFILE</b></dt> 
<dd>Write pid to the given file</dd> 
<dt><b>--config=CONFIG</b></dt> 
<dd>Use the given config file</dd> 
<dt><b>--logdir=LOGDIR</b></dt> 
<dd>Write logs in the given directory</dd> 
<dt><b>--instance=INSTANCE</b></dt> 
<dd>Manage a specific carbon instance</dd> 
<dt><b>--rules=RULES</b></dt> 
<dd>Use the given aggregation rules file.</dd> 
<dt><b>--rewrite-rules=REWRITE_RULES</b></dt> 
<dd>Use the given rewrite rules file.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>carbon-aggregator</b>, created by Chris Davis.</p>
<p>This manual page was written by Jonas Genannt &lt;jonas.genannt@capi2name.de, for the Debian project (but may be used by others).</p>
