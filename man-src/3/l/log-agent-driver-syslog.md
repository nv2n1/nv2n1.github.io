---
title: "Log::Agent::Driver::Syslog(3)"
name: "log-agent-driver-syslog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-syslog/"
description: "Log::Agent::Driver::Syslog – syslog logging driver for Log::Agent"
---

<p>Log::Agent::Driver::Syslog – syslog logging driver for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;
 require Log::Agent::Driver::Syslog;
 my $driver = Log::Agent::Driver::Syslog-&gt;make(
     -prefix     =&gt; prefix,
     -facility   =&gt; "user",
     -showpid    =&gt; 1,
     -socktype   =&gt; { port =&gt; 514, proto =&gt; "udp" },
     -logopt     =&gt; "ndelay",
 );
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>The syslog logging driver delegates <b>logxxx()</b> operations to <b>syslog()</b> via the <b>Sys::Syslog</b>(3) interface.</p>
<p>The creation routine <b>make()</b> takes the following switches:</p>
<dl> 
<dt>&quot;-facility&quot; =&gt; <i>facility</i></dt> 
<dd>Tell <b>syslog()</b> which facility to use (e.g. &quot;user&quot;, &quot;auth&quot;, &quot;daemon&quot;). Unlike the <b>Sys::Syslog</b>(3) interface, the facility is set once and for all: every logging message will use the same facility. <p>If you wish to log something to &quot;auth&quot; for instance, then do so via Sys::Syslog directly: there is no guarantee that the application will configure its Log::Agent to use syslog anyway!</p> </dd> 
<dt>&quot;-logopt&quot; =&gt; <i>syslog options</i></dt> 
<dd>Specifies logging options, under the form of a string containing zero or more of the words <i>ndelay</i>, <i>cons</i> or <i>nowait</i>.</dd> 
<dt>&quot;-prefix&quot; =&gt; <i>prefix</i></dt> 
<dd>The <i>prefix</i> here is syslog's identification string.</dd> 
<dt>&quot;-showpid&quot; =&gt; <i>flag</i></dt> 
<dd>Set to true to have the PID of the process logged. It is false by default.</dd> 
<dt>&quot;-socktype&quot; =&gt; <i>options</i></dt> 
<dd>Specifies the logging socket to use (protocol, destination, etc.). The value given is not interpreted and passed as-is to the &quot;setlogsock()&quot; routine in <b>Sys::Syslog</b>(3). <p>Please refer to <b>Log::Agent::Channel::Syslog</b>(3) for more information.</p> </dd>
</dl> <h2>CHANNELS</h2>
<p>All the channels go to <b>syslog()</b>, of course.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b>Log::Agent::Channel::Syslog</b>(3), <b>Sys::Syslog</b>(3).</p>
