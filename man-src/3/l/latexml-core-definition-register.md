---
title: "LaTeXML::Core::Definition::Register(3)"
name: "latexml-core-definition-register"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-definition-register/"
description: "\"LaTeXML::Core::Definition::Register\" – Control sequence definitions for Registers."
---

<p>&quot;LaTeXML::Core::Definition::Register&quot; – Control sequence definitions for Registers.</p> <h2>DESCRIPTION</h2>
<p>These are set up as a speciallized primitive with a getter and setter to access and store values in the Stomach. See LaTeXML::Package for the most convenient means to create them.</p>
<p>It extends LaTeXML::Core::Definition::Primitive.</p>
<p>Registers generally store some value in the current &quot;LaTeXML::Core::State&quot;, but are not required to. Like TeX's registers, when they are digested, they expect an optional &quot;=&quot;, and then a value of the appropriate type. Register definitions support these additional methods:</p> <h2>Methods</h2>
<dl> 
<dt>&quot;$value = $register-&gt;valueOf(@args);&quot;</dt> 
<dd>Return the value associated with the register, by invoking it's &quot;getter&quot; function. The additional args are used by some registers to index into a set, such as the index to &quot;\count&quot;.</dd> 
<dt>&quot;$register-&gt;setValue($value,$scope,@args);&quot;</dt> 
<dd>Assign a value to the register, by invoking it's &quot;setter&quot; function.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
