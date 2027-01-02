---
title: "Tirex::Source(3)"
name: "tirex-source"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-source/"
description: "Tirex::Source – A source of a job request"
---

<p>Tirex::Source – A source of a job request</p> <h2>SYNOPSIS</h2>
<pre><code> my $source = Tirex::Source::...-&gt;new();
 $source-&gt;readable($socket);
 $source-&gt;writable($socket);
 $source-&gt;notify();</code></pre><h2>DESCRIPTION</h2>
<p>This is a virtual parent class. Only instantiate subclasses: Tirex::Source::Command, Tirex::Source::ModTile, Tirex::Source::Test</p> <h2>METHODS</h2>
<p>Each subclass must define the following methods:</p> <h3>Tirex::Source::...-&gt;<b>new()</b></h3>
<p>Create new object of this source class.</p> <h3>$source-&gt;readable($socket) =head2 $source-&gt;writable($socket)</h3>
<p>These methods are called if the socket that was associated to this source object becomes readable or writable.</p>
<p>The source will return true from any of these if reading/writing has been completed, and false if waits for another chance to read/write.</p> <h3>$source-&gt;<b>notify()</b></h3>
<p>This method is called once a tile has been rendered to notify the source.</p>
