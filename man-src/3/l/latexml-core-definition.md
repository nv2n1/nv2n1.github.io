---
title: "LaTeXML::Core::Definition(3)"
name: "latexml-core-definition"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-definition/"
description: "\"LaTeXML::Core::Definition\" – Control sequence definitions."
---

<p>&quot;LaTeXML::Core::Definition&quot; – Control sequence definitions.</p> <h2>DESCRIPTION</h2>
<p>This abstract class represents the various executables corresponding to control sequences. See LaTeXML::Package for the most convenient means to create them.</p>
<p>It extends LaTeXML::Common::Object.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;$token = $defn-&gt;getCS;&quot;</dt> 
<dd>Returns the (main) token that is bound to this definition.</dd> 
<dt>&quot;$string = $defn-&gt;getCSName;&quot;</dt> 
<dd>Returns the string form of the token bound to this definition, taking into account any alias for this definition.</dd> 
<dt>&quot;$defn-&gt;readArguments($gullet);&quot;</dt> 
<dd>Reads the arguments for this $defn from the $gullet, returning a list of LaTeXML::Core::Tokens.</dd> 
<dt>&quot;$parameters = $defn-&gt;getParameters;&quot;</dt> 
<dd>Return the &quot;LaTeXML::Core::Parameters&quot; object representing the formal parameters of the definition.</dd> 
<dt>&quot;@tokens = $defn-&gt;invocation(@args);&quot;</dt> 
<dd>Return the tokens that would invoke the given definition with the provided arguments. This is used to recreate the TeX code (or it's equivalent).</dd> 
<dt>&quot;$defn-&gt;invoke;&quot;</dt> 
<dd>Invoke the action of the $defn. For expandable definitions, this is done in the Gullet, and returns a list of LaTeXML::Core::Tokens. For primitives, it is carried out in the Stomach, and returns a list of LaTeXML::Core::Boxes. For a constructor, it is also carried out by the Stomach, and returns a LaTeXML::Core::Whatsit. That whatsit will be responsible for constructing the XML document fragment, when the LaTeXML::Core::Document invokes &quot;$whatsit-&quot;beAbsorbed($document);&gt;. <p>Primitives and Constructors also support before and after daemons, lists of subroutines that are executed before and after digestion. These can be useful for changing modes, etc.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>LaTeXML::Core::Definition::Expandable, LaTeXML::Core::Definition::Conditional, LaTeXML::Core::Definition::Primitive, LaTeXML::Core::Definition::Register, LaTeXML::Core::Definition::CharDef and LaTeXML::Core::Definition::Constructor.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
