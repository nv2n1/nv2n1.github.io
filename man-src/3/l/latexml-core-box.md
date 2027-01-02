---
title: "LaTeXML::Core::Box(3)"
name: "latexml-core-box"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-box/"
description: "\"LaTeXML::Core::Box\" – Representations of digested objects; extends LaTeXML::Common::Object."
---

<p>&quot;LaTeXML::Core::Box&quot; – Representations of digested objects; extends LaTeXML::Common::Object.</p> <h3>Exported Functions</h3>
<dl> 
<dt>&quot;$box = Box($string,$font,$locator,$tokens);&quot;</dt> 
<dd>Creates a Box representing the $string in the given $font. The $locator records the document source position. The $tokens is a Tokens list containing the TeX that created (or could have) the Box. If $font or $locator are undef, they are obtained from the currently active LaTeXML::Core::State. Note that $string can be undef which contributes nothing to the generated document, but does record the TeX code (in $tokens).</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>&quot;$font = $digested-&gt;getFont;&quot;</dt> 
<dd>Returns the font used by $digested.</dd> 
<dt>&quot;$boole = $digested-&gt;isMath;&quot;</dt> 
<dd>Returns whether $digested was created in math mode.</dd> 
<dt>&quot;@boxes = $digested-&gt;unlist;&quot;</dt> 
<dd>Returns a list of the boxes contained in $digested. It is also defined for the Boxes and Whatsit (which just return themselves) so they can stand-in for a List.</dd> 
<dt>&quot;$string = $digested-&gt;toString;&quot;</dt> 
<dd>Returns a string representing this $digested.</dd> 
<dt>&quot;$string = $digested-&gt;revert;&quot;</dt> 
<dd>Reverts the box to the list of &quot;Token&quot;s that created (or could have created) it.</dd> 
<dt>&quot;$string = $digested-&gt;getLocator;&quot;</dt> 
<dd>Get an object describing the location in the original source that gave rise to $digested.</dd> 
<dt>&quot;$digested-&gt;beAbsorbed($document);&quot;</dt> 
<dd>$digested should get itself absorbed into the $document in whatever way is apppropriate.</dd> 
<dt>&quot;$string = $box-&gt;getString;&quot;</dt> 
<dd>Returns the string part of the $box.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
