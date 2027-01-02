---
title: "LaTeXML::Common::Locator(3)"
name: "latexml-common-locator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-locator/"
description: "\"LaTeXML::Common::Locator\" – represents a reference to a point or range in the source file."
---

<p>&quot;LaTeXML::Common::Locator&quot; – represents a reference to a point or range in the source file.</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Common::Locator&quot; contains a reference to a point or range within a source file. This data structure is intended to be used both programtically (for &quot;source references&quot;) and to display error messages to the user.</p>
<p>It extends LaTeXML::Common::Object.</p> <h3>Locator Creation</h3>
<dl> 
<dt>&quot;$locator = LaTeXML::Common::Locator-&gt;new($source, $fromLine, $fromCol, $toLine, $toCol);&quot;</dt> 
<dd>Creates a new locator. $source should be a string containing the full path of the source file, an empty string in case of a literal string, or undef in case of an anonymous string. $fromLine and $fromCol should be integers containing the line and column numbers of the start of the range in the source file, or undef if unknown. $toLine and $toCol should be the integers containing the line and column numbers of the end of the range, or undef if a point is being referred to.</dd> 
<dt>&quot;$locator = LaTeXML::Common::Locator-&gt;newRange($from, $to);&quot;</dt> 
<dd>Creates a new locator, starting at the locator $from and ending at the locator $to. Either locator may be undef, in which case the other one is returned.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;$str = $locator-&gt;toString;&quot;</dt> 
<dd>Turns this locator into a short string for output in user messages.</dd> 
<dt>&quot;$str = $locator-&gt;stringify;&quot;</dt> 
<dd>Turns this locator into a long string, including the full filename of the input.</dd> 
<dt>&quot;$attr = $locator-&gt;toAttribute;&quot;</dt> 
<dd>Turns this locator into an XPointer expression, for usage within an XML attribute.</dd> 
<dt>&quot;$isRange = $locator-&gt;isRange;&quot;</dt> 
<dd>Checks if this locator points to a range or a point.</dd> 
<dt>&quot;$source = $locator-&gt;getShortSource($stringSource);&quot;</dt> 
<dd>Gets a short string referring to the source of this locator. $stringSource will be used if the source refers to an anonymous or literal string input.</dd> 
<dt>&quot;$from = $locator-&gt;getFromLocator;&quot;</dt> 
<dd>Gets a locator pointing to the first point in the range of this locator. Works for both point and range locators.</dd> 
<dt>&quot;$from = $locator-&gt;getToLocator;&quot;</dt> 
<dd>Gets a locator pointing to the last point in the range of this locator. Does not work for point locators.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt; Tom Wiesing &lt;tom.wiesing@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
