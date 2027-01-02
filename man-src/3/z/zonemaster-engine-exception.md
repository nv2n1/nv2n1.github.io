---
title: "Zonemaster::Engine::Exception(3)"
name: "zonemaster-engine-exception"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-exception/"
description: "Zonemaster::Engine::Exception – base class for Zonemaster::Engine exceptions"
---

<p>Zonemaster::Engine::Exception -- base class for Zonemaster::Engine exceptions</p> <h2>SYNOPSIS</h2>
<pre><code>   die Zonemaster::Engine::Exception-&gt;new({ message =&gt; "This is an exception" });</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>message</dt> 
<dd>A string attribute holding a message for possible human consumption.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>string()</b></dt> 
<dd>Method that stringifies the object by returning the &quot;message&quot; attribute. Stringification is overloaded to this.</dd>
</dl>
