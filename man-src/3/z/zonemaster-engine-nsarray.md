---
title: "Zonemaster::Engine::NSArray(3)"
name: "zonemaster-engine-nsarray"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-nsarray/"
description: "Zonemaster::Engine::NSArray – Class implementing arrays that lazily looks up name server addresses from their names"
---

<p>Zonemaster::Engine::NSArray – Class implementing arrays that lazily looks up name server addresses from their names</p> <h2>SYNOPSIS</h2>
<pre><code>    tie @ary, 'Zonemaster::Engine::NSArray', @ns_names</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for the &quot;glue&quot; and &quot;ns&quot; attributes of the Zonemaster::Engine::Zone class. It is initially seeded with a list of names, which will be expanded into proper Zonemaster::Engine::Nameserver objects on demand. Be careful with using Perl functions that act on whole arrays (particularly &quot;foreach&quot;), since they will usually force the entire array to expand, negating the use of the lazy-loading.</p> <h2>METHODS</h2>
<p>These are all methods implementing the Perl tie interface. They have no independent use.</p>
<dl> 
<dt>TIEARRAY</dt> 
 
<dt>STORE</dt> 
 
<dt>STORESIZE</dt> 
 
<dt>FETCH</dt> 
 
<dt>FETCHSIZE</dt> 
 
<dt>EXISTS</dt> 
 
<dt>DELETE</dt> 
 
<dt>CLEAR</dt> 
 
<dt>PUSH</dt> 
 
<dt>UNSHIFT</dt> 
 
<dt>POP</dt> 
 
<dt>SHIFT</dt> 
 
<dt>SPLICE</dt> 
 
<dt>UNTIE</dt> 

</dl> <h2>AUTHOR</h2>
<p>Calle Dybedahl, &quot;&lt;calle at init.se&gt;&quot;</p>
