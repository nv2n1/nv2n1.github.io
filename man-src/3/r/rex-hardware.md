---
title: "Rex::Hardware(3)"
name: "rex-hardware"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-hardware/"
description: "Rex::Hardware – Base Class for hardware / information gathering"
---

<p>Rex::Hardware – Base Class for hardware / information gathering</p> <h2>DESCRIPTION</h2>
<p>This module is the base class for hardware/information gathering.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Hardware;
 my %host_info = Rex::Hardware-&gt;get(qw/ Host /);
 my %all_info  = Rex::Hardware-&gt;get(qw/ All /);</code></pre><h2>CLASS METHODS</h2> <h3>get(@modules)</h3>
<p>Returns a hash with the wanted information.</p>

<pre> task &quot;get-info&quot;, &quot;server1&quot;, sub {
   %hw_info = Rex::Hardware-&gt;get(qw/ Host Network /);
 };
</pre>
<p>Or if you want to get all information</p>

<pre> task &quot;get-all-info&quot;, &quot;server1&quot;, sub {
   %hw_info = Rex::Hardware-&gt;get(qw/ All /);
 };
</pre>
<p>Available modules:</p>
<dl> 
<dt>Host</dt> 
 
<dt>Kernel</dt> 
 
<dt>Memory</dt> 
 
<dt>Network</dt> 
 
<dt>Swap</dt> 
 
<dt>VirtInfo</dt> 

</dl>
