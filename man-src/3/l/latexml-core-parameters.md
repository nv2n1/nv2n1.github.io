---
title: "LaTeXML::Core::Parameters(3)"
name: "latexml-core-parameters"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-parameters/"
description: "\"LaTeXML::Core::Parameters\" – formal parameters."
---

<p>&quot;LaTeXML::Core::Parameters&quot; – formal parameters.</p> <h2>DESCRIPTION</h2>
<p>Provides a representation for the formal parameters of LaTeXML::Core::Definitions: It extends LaTeXML::Common::Object.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;@parameters = $parameters-&gt;getParameters;&quot;</dt> 
<dd>Return the list of &quot;LaTeXML::Core::Parameter&quot; contained in $parameters.</dd> 
<dt>&quot;@tokens = $parameters-&gt;revertArguments(@args);&quot;</dt> 
<dd>Return a list of LaTeXML::Core::Token that would represent the arguments such that they can be parsed by the Gullet.</dd> 
<dt>&quot;@args = $parameters-&gt;readArguments($gullet,$fordefn);&quot;</dt> 
<dd>Read the arguments according to this $parameters from the $gullet. This takes into account any special forms of arguments, such as optional, delimited, etc.</dd> 
<dt>&quot;@args = $parameters-&gt;readArgumentsAndDigest($stomach,$fordefn);&quot;</dt> 
<dd>Reads and digests the arguments according to this $parameters, in sequence. this method is used by Constructors.</dd>
</dl> <h2>SEE ALSO</h2>
<p>LaTeXML::Core::Parameter.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
