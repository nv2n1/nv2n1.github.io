---
title: "Rex::Commands::Process(3)"
name: "rex-commands-process"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-process/"
description: "Rex::Commands::Process – Process management commands"
---

<p>Rex::Commands::Process – Process management commands</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage processes. List, Kill, and so on.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> kill $pid;
 killall "apache2";
 nice($pid, $level);</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>kill($pid, $sig)</h3>
<p>Will kill the given process id. If $sig is specified it will kill with the given signal.</p>

<pre> task &quot;kill&quot;, &quot;server01&quot;, sub {
   kill 9931;
   kill 9931, -9;
 };
</pre> <h3>killall($name, $sig)</h3>
<p>Will kill the given process. If $sig is specified it will kill with the given signal.</p>

<pre> task &quot;kill-apaches&quot;, &quot;server01&quot;, sub {
   killall &quot;apache2&quot;;
   killall &quot;apache2&quot;, -9;
 };
</pre> <h3>ps</h3>
<p>List all processes on a system. Will return all fields of a <i>ps aux</i>.</p>

<pre> task &quot;ps&quot;, &quot;server01&quot;, sub {
   for my $process (ps()) {
    say &quot;command  &gt; &quot; . $process-&gt;{&quot;command&quot;};
    say &quot;pid    &gt; &quot; . $process-&gt;{&quot;pid&quot;};
    say &quot;cpu-usage&gt; &quot; . $process-&gt;{&quot;cpu&quot;};
   }
 };
</pre>
<p>On most operating systems it is also possible to define custom parameters for <b>ps()</b> function.</p>

<pre> task &quot;ps&quot;, &quot;server01&quot;, sub {
   my @list = grep { $_-&gt;{&quot;ni&quot;} == -5 } ps(&quot;command&quot;,&quot;ni&quot;);
 };
</pre>
<p>This example would contain all processes with a nice of -5.</p> <h3>nice($pid, $level)</h3>
<p>Renice a process identified by $pid with the priority $level.</p>

<pre> task &quot;renice&quot;, &quot;server01&quot;, sub {
   nice (153, -5);
 };
</pre>
