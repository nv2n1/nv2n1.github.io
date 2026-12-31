---

title: "carbon-cache(1)"
name: "carbon-cache"
section: "1"
letter: "c"
url: "/docs/linux/man/1-carbon-cache/"
description: "carbon-cache – accepts metrics over various protocols and writes them to disk"
---

<p>carbon-cache – accepts metrics over various protocols and writes them to disk</p> <h2>SYNOPSIS</h2>
<pre><code>carbon-cache [options] start</code></pre><h2>DESCRIPTION</h2>
<p>carbon-cache accepts metrics over various protocols and writes them to disk as efficiently as possible. This requires caching metric values in RAM as they are received, and flushing them to disk on an interval using the underlying whisper library.</p>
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
</dl> <h2>AUTHOR</h2>
<p><b>carbon-cache</b>, created by Chris Davis.</p>
<p>This manual page was written by Jonas Genannt &lt;jonas.genannt@capi2name.de, for the Debian project (but may be used by others).</p>
