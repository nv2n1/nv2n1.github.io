---
title: "rumbad(1)"
name: "rumbad"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rumbad/"
description: "rumbad – rumbad"
---

<p>rumbad – rumbad</p> <h2>SYNOPSIS</h2>
<pre><code>rumbad</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--log-file-path</b></dt> 
<dd>File path to store the log. [optional]</dd> 
<dt>port</dt> 
<dd>POSITIONAL [required]</dd> 
<dt>stats_filepath</dt> 
<dd>POSITIONAL [optional]</dd>
</dl>
<p>rumbad is a daemon for the recc compiler wrapper. It listens to compilation data protobuf messages sent to a UDP port, and handles writing them to some persistent storage in batches. Environment Variables:</p>
<dl> 
 
<dd>RUMBAD_RECV_BUFFER_SIZE: Used to set the value of SO_RCVBUF. Will be ignored if set to a non-integer value. RUMBAD_PUBLISH_INTERVAL: Number of seconds to wait between writing batches of messages to the persistent storage. RUMBAD_USE_STDOUT: If set to non-null, then rumbad will send records to stdout</dd>
</dl>
