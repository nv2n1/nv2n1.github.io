---
title: "xynagios(1)"
name: "xynagios"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xynagios/"
description: "xynagios – adaptor for using Nagios checks with Xymon"
---

<p>xynagios – adaptor for using Nagios checks with Xymon</p> <h2>SYNOPSIS</h2>
<pre><code>xynagios [options --] plugin [options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>xynagios</b> runs a Nagios check, and reports its output in a way compatible with the Xymon (Hobbit, BB) monitoring system.</p>
<p>The Xymon test name is taken from the plugin output if it starts with <i>test_name</i> <i>OK|WARNING|CRITICAL|ERROR|UNKNOWN</i><b>:</b>. Otherwise, the basename of the plugin filename is used. A <b>check_</b> prefix is removed for brevity.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--hostname=</b><i>host</i></dt> 
<dd>Report tests as this host.</dd> 
<dt><b>--strip=</b><i>prefix</i></dt> 
<dd>Remove <i>prefix</i> (regexp) from test names. The prefix &quot;check_&quot; is always removed before stripping other prefixes. Useful for trimming down overly verbose Nagios test names, e.g. &quot;check_postgres_database_size&quot; to &quot;database_size&quot;.</dd> 
<dt><b>--test=</b><i>name</i></dt> 
<dd>Test name to submit. Per default, the test name is derived from the plugin output, or from the plugin name, if the output doesn't indicate the name.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print help text and version, and exit.</dd>
</dl>
<p>Options for sending RRD trends messages. If any of these is set, a data <i>host</i>.trends message is sent.</p>
<dl> 
<dt><b>--trends</b></dt> 
<dd>In addition to printing performance data in the status report (suitable for the NCV/SPLITNCV xymond_rrd modules), send in a data report for <i>hostname</i><b>.trends</b>. This rrd module is more robust.</dd> 
<dt><b>--ds=</b><i>name</i></dt> 
<dd>The data source (DS) <i>name</i> used in the RRD files, defaults to <b>lambda</b>.</dd> 
<dt><b>--dst=</b><i>type</i></dt> 
<dd>The data source <i>type</i> used in the RRD files. Useful values are <b>GAUGE</b> (the default), <b>COUNTER</b>, <b>DCOUNTER</b>, <b>DERIVE</b>, <b>DDERIVE</b>, and <b>ABSOLUTE</b>. See <b><a href="/docs/linux/man/1-rrdcreate/">rrdcreate</a></b>(1) for details.</dd> 
<dt><b>--heartbeat=</b><i>secs</i></dt> 
<dd>RRD heartbeat in seconds, default is 600.</dd> 
<dt><b>--min=</b><i>N</i></dt> 
<dd>Data source minimum value, default is <b>U</b> for unknown.</dd> 
<dt><b>--max=</b><i>N</i></dt> 
<dd>Data source maximum value, default is <b>U</b> for unknown.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xymon</b>(7), <b>xymon</b>(1), <b>xymoncmd</b>(1), <b>nagios3</b>(8).</p> <h2>AUTHOR</h2>
<p>Christoph Berg &lt;myon@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) Christoph Berg &lt;myon@debian.org&gt;</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<pre>  1. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.
  2. Redistributions in binary form must reproduce the above copyright notice,
     this list of conditions and the following disclaimer in the documentation
     and/or other materials provided with the distribution.
</pre>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
