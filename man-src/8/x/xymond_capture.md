---
title: "xymond_capture(8)"
name: "xymond_capture"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_capture/"
description: "xymond_capture – catch selected messages from a xymond channel"
---

<p>xymond_capture – catch selected messages from a xymond channel</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=status xymond_capture [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_capture is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives messages from xymond via stdin and filters them to select messages based on the hostname, testname or color of the status. By default the resulting messages are printed on stdout, but they can also be fed into a command for further processing.</p>
<p>xymond_capture supports the <b>status</b>, <b>data</b>, <b>client</b> and <b>hostdata</b> channels.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--hosts=PATTERN</dt> 
<dd>Select messages only from hosts matching PATTERN (regular expression).  </dd> 
<dt>--exhosts=PATTERN</dt> 
<dd>Exclude messages from hosts matching PATTERN. If used with the --hosts option, then the hostname must match the --hosts pattern, but NOT the --exhosts pattern.  </dd> 
<dt>--tests=PATTERN</dt> 
<dd>Select messages only from tests matching PATTERN (regular expression).  </dd> 
<dt>--extests=PATTERN</dt> 
<dd>Exclude messages from tests matching PATTERN. If used with the --tests option, then the testname must match the --tests pattern, but NOT the --extests pattern.  </dd> 
<dt>--colors=COLOR[,color]</dt> 
<dd>Select messages based on the color of the status message. Multiple colors can be listed, separated by comma. Default: Accept all colors.  </dd> 
<dt>--batch-command=COMMAND</dt> 
<dd>Instead of printing the messages to stdout, feed them to COMMAND on stdin. COMMAND can be any command which accepts the mssage on standard input.  </dd> 
<dt>--batch-timeout=SECONDS</dt> 
<dd>Collect messages until no messages have arrived in SECONDS seconds, before sending them to the --batch-command COMMAND.  </dd> 
<dt>--client</dt> 
<dd>Capture data from the &quot;client&quot; channel instead of the default &quot;status&quot; channel.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymond_channel(8), xymond(8), xymon(7)</p>
