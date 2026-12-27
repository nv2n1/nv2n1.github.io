---
title: "Dpkg::Source::Format(3)"
name: "dpkg-source-format"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-source-format/"
description: "Dpkg::Source::Format – manipulate debian/source/format files"
---

<p>Dpkg::Source::Format – manipulate debian/source/format files</p> <h2>DESCRIPTION</h2>
<p>This module provides a class that can manipulate Debian source package <i>debian/source/format</i> files.</p> <h2>METHODS</h2>
<dl> 
<dt>$f = Dpkg::Source::Format-&gt;new(%opts)</dt> 
<dd>Creates a new object corresponding to a source package's <i>debian/source/format</i> file. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>Set the filename to use to parse and set the format.</dd> 
<dt><b>format</b></dt> 
<dd>Set and validate the format to use instead of loading the default file, if no filename has been specified.</dd>
</dl> 
<dl> 
<dt>$f-&gt;set_from_parts($major[, $minor[, $variant]])</dt> 
<dd>Sets the source format from its parts. The $major part is mandatory. The $minor and $variant parts are optional. <p><b>Notice</b>: This function performs no validation.</p> </dd> 
<dt>($major, $minor, $variant) = $f-&gt;set($format)</dt> 
<dd>Sets (and validates) the source $format specified. Will return the parsed format parts as a list, the optional $minor and $variant parts might be undef.</dd> 
<dt>($major, $minor, $variant) = $f-&gt;<b>get()</b></dt> 
 
<dt>$format = $f-&gt;<b>get()</b></dt> 
<dd>Gets the source format, either as properly formatted scalar, or as a list of its parts, where the optional $minor and $variant parts might be undef.</dd> 
<dt>$count = $f-&gt;parse($fh, $desc)</dt> 
<dd>Parse the source format string from $fh, with filehandle description $desc.</dd> 
<dt>$count = $f-&gt;load($filename)</dt> 
<dd>Parse $filename contents for a source package format string.</dd> 
<dt>$str = $f-&gt;output([$fh])</dt> 
 
<dt>&quot;$f&quot;</dt> 
<dd>Returns a string representing the source package format version. If $fh is set, it prints the string to the filehandle.</dd> 
<dt>$f-&gt;save($filename)</dt> 
<dd>Save the source package format into the given $filename.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.19.3)</h3>
<p>Mark the module as public.</p>
