---
title: "Munin::Node::SpoolReader(3)"
name: "munin-node-spoolreader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-spoolreader/"
description: "Munin::Node::SpoolReader – Reading side of the spool functionality"
---

<p>Munin::Node::SpoolReader – Reading side of the spool functionality</p> <h2>SYNOPSIS</h2>
<pre><code>  my $spool = Munin::Node::SpoolReader-&gt;new(spooldir =&gt; $spooldir);
  print $spool-&gt;fetch(1234567890);</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new($args)</b></dt> 
<dd>Constructor. 'spooldir' should be the directory Munin::Node::SpoolWriter is writing to.</dd> 
<dt><b>fetch($timestamp)</b></dt> 
<dd>Fetches all the plugin results that have been recorded since $timestamp, in a form suitable to be sent straight over the wire.</dd> 
<dt><b>list()</b></dt> 
<dd>Lists all the plugin that have been recorded in the spool, in a form suitable to be sent straight over the wire.</dd>
</dl>
