---
title: "Tirex::Manager::Test(3)"
name: "tirex-manager-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-manager-test/"
description: "Tirex::Manager::Test – Dummy rendering manager for testing"
---

<p>Tirex::Manager::Test – Dummy rendering manager for testing</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Manager::Test;
 my $queue = Tirex::Queue-&gt;new();
 my $rm = Tirex::Manager::Test-&gt;new( queue =&gt; $queue );
 $rm-&gt;set_load(1.5);
 print $rm-&gt;get_load();
 $rm-&gt;schedule();</code></pre><h2>DESCRIPTION</h2>
<p>This is a dummy version of the Tirex::Manager rendering manager class for testing. It is a child class of the normal Tirex::Manager class and behaves just like it except that you can set the &quot;system load&quot; with <b>set_load()</b> and this load is returned by the <b>get_load()</b> method. This way the system load can be simulated in tests.</p>
<p>This class also has a dummy version of the <b>send()</b> method that doesn't actually send the message.</p> <h2>METHODS</h2> <h3>$rm-&gt;<b>get_load()</b></h3>
<p>Get the load that was set with <b>set_load()</b>.</p> <h3>$rm-&gt;set_load($load)</h3>
<p>Set the load.</p> <h3>$rm-&gt;send($job)</h3>
<p>Simulate sending a job to the rendering daemon.</p> <h2>SEE ALSO</h2>
<p>Tirex::Manager</p>
