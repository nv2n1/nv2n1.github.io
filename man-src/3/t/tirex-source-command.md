---
title: "Tirex::Source::Command(3)"
name: "tirex-source-command"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-source-command/"
description: "Tirex::Source – A source of a job request"
---

<p>Tirex::Source -- A source of a job request</p> <h2>SYNOPSIS</h2>
<pre><code> my $source = Tirex::Source::Command-&gt;new();
 $source-&gt;notify();</code></pre><h2>DESCRIPTION</h2>
<p>Source using Tirex messages sent through UDP.</p> <h2>METHODS</h2> <h3>Tirex::Source::Command-&gt;new( socket =&gt; $socket )</h3>
<p>Create source object for UDP connection.</p> <h3>$source-&gt;notify($job)</h3>
<p>Send notify that a tile was rendered back to source.</p> <h3>$source-&gt;reply($msg)</h3>
<p>Send a reply message to this source. The id is automatically filled in. The parameter is a hash with the message.</p>
<p>Returns the result of the sockets send method.</p>
