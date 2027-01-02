---
title: "Log::Agent::Channel::Syslog(3)"
name: "log-agent-channel-syslog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-channel-syslog/"
description: "Log::Agent::Channel::Syslog – syslog logging channel for Log::Agent::Logger"
---

<p>Log::Agent::Channel::Syslog – syslog logging channel for Log::Agent::Logger</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Channel::Syslog;
 my $channel = Log::Agent::Channel::Syslog-&gt;make(
     # Specific attributes
     -prefix     =&gt; prefix,
     -facility   =&gt; "user",
     -showpid    =&gt; 1,
     -socktype   =&gt; { port =&gt; 514, type =&gt; "udp" },
     -logopt     =&gt; "ndelay",
 );</code></pre><h2>DESCRIPTION</h2>
<p>The syslog logging channels directs operations to <b>syslog()</b> via the <b>Sys::Syslog</b>(3) interface.</p>
<p>The creation routine <b>make()</b> takes the following switches:</p>
<dl> 
<dt>&quot;-facility&quot; =&gt; <i>facility</i></dt> 
<dd>Tell <b>syslog()</b> which facility to use (e.g. &quot;user&quot;, &quot;auth&quot;, &quot;daemon&quot;). Unlike the <b>Sys::Syslog</b>(3) interface, the facility is set once and for all: every message logged through this channel will use the same facility.</dd> 
<dt>&quot;-logopt&quot; =&gt; <i>syslog options</i></dt> 
<dd>Specifies logging options, under the form of a string containing zero or more of the words <i>ndelay</i>, <i>cons</i> or <i>nowait</i>.</dd> 
<dt>&quot;-prefix&quot; =&gt; <i>prefix</i></dt> 
<dd>The <i>prefix</i> here is syslog's identification string.</dd> 
<dt>&quot;-showpid&quot; =&gt; <i>flag</i></dt> 
<dd>Set to true to have the PID of the process logged. It is false by default.</dd> 
<dt>&quot;-socktype&quot; =&gt; <i>options</i></dt> 
<dd>Configures the logging socket. <p>The given <i>options</i> are passed without interpretation to &quot;setlogsock()&quot; hence refer to <b>Sys::Sylog</b>(3) for the exhaustive set of configuration options there.</p> <p>If you run &quot;rsyslogd&quot; over TCP on a non-standard port 60514 for instance, you could say:</p> </dd>
</dl> 
<pre>        -socktype =&gt; { port =&gt; 60514, type =&gt; &quot;tcp&quot; }
</pre> <p>but there are many other configuration possibilities.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Logger</b>(3), <b>Sys::Syslog</b>(3).</p>
