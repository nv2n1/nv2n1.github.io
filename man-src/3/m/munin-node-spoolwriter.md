---
title: "Munin::Node::SpoolWriter(3)"
name: "munin-node-spoolwriter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-spoolwriter/"
description: "Munin::Node::SpoolWriter – Writing side of the spool functionality"
---

<p>Munin::Node::SpoolWriter – Writing side of the spool functionality</p> <h2>SYNOPSIS</h2>
<pre><code>  my $spool = Munin::Node::SpoolWriter-&gt;new(spooldir =&gt; $spooldir);
  $spool-&gt;write(1234567890, 'cpu', \@results);</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new(%args)</b></dt> 
<dd>Constructor. 'spooldir' key should be the directory Munin::Node::SpoolReader is reading from.</dd> 
<dt><b>write($timestamp, </b><b>$service</b><b>, \@results)</b></dt> 
<dd>Takes a timestamp, service name, and the results of running config and fetch on it. Writes it to the spool directory for Munin::Node::SpoolReader to read.</dd> 
<dt><b>cleanup($timestamp)</b></dt> 
<dd>Removes any items in the spool directory older than $timestamp.</dd>
</dl>
