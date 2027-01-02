---
title: "Log::Agent::Driver::Default(3)"
name: "log-agent-driver-default"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-default/"
description: "Log::Agent::Driver::Default – default logging driver for Log::Agent"
---

<p>Log::Agent::Driver::Default – default logging driver for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> # Implicit use
 use Log::Agent;
 logconfig(-prefix =&gt; "prefix");   # optional
 # Explicit use
 use Log::Agent;
 require Log::Agent::Driver::Default;
 my $driver = Log::Agent::Driver::Default-&gt;make("prefix");
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>The default logging driver remaps the <b>logxxx()</b> operations to their default Perl counterpart. For instance, <b>logerr()</b> will issue a <b>warn()</b> and <b>logwarn()</b> will call <b>warn()</b> with a clear &quot;WARNING: &quot; emphasis (to distinguish between the two calls).</p>
<p>The only routine of interest here is the creation routine:</p>
<dl> 
<dt>make($prefix)</dt> 
<dd>Create a Log::Agent::Driver::Default driver whose prefix string will be $prefix. When no prefix is configured, the first letter of each logged string will be uppercased.</dd>
</dl> <h2>CHANNELS</h2>
<p>The &quot;error&quot;, &quot;output&quot; and &quot;debug&quot; channels all go to STDERR.</p> <h2>BUGS</h2>
<p>If <b>logdie()</b> is used within an <b>eval()</b>, the string you will get in $@ will be prefixed. It's not really a bug, simply that wrapping a code into <b>eval()</b> and parsing $@ is poor's man exception handling which shows its limit here: since the programmer using <b>logdie()</b> cannot foresee which driver will be used, the returned string cannot be determined precisely. Morality: use <b>die()</b> if you mean it, and document the string as an exception.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b>Log::Agent</b>(3).</p>
