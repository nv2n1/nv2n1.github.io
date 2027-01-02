---
title: "Rex::Commands::Tail(3)"
name: "rex-commands-tail"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-tail/"
description: "Rex::Commands::Tail – Tail a file"
---

<p>Rex::Commands::Tail – Tail a file</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>DESCRIPTION</h2>
<p>With this module you can tail a file.</p> <h2>SYNOPSIS</h2>
<pre><code> tail "/var/log/syslog";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>tail($file)</h3>
<p>This function will tail the given file.</p>

<pre> task &quot;syslog&quot;, &quot;server01&quot;, sub {
   tail &quot;/var/log/syslog&quot;;
 };
</pre>
<p>If you want to control the output format, you can define a callback function:</p>

<pre> task &quot;syslog&quot;, &quot;server01&quot;, sub {
   tail &quot;/var/log/syslog&quot;, sub {
    my ($data) = @_;
    my $server = Rex-&gt;get_current_connection()-&gt;{'server'};
    print &quot;$server&gt;&gt; $data\n&quot;;
   };
 };
</pre>
