---
title: "odt2txt.odt2txt(1)"
name: "odt2txt-odt2txt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odt2txt-odt2txt/"
description: "odt2txt – a simple converter from OpenDocument Text to plain text"
---

<p>odt2txt – a simple converter from OpenDocument Text to plain text</p> <h2>SYNOPSIS</h2>
<pre><code>odt2txt [OPTIONS] FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>odt2txt is a command-line tool which extracts the text out of OpenDocument Texts, as produced by OpenOffice.org, KOffice, StarOffice and others.</p>
<p>odt2txt can also extract text from some file formats similar to OpenDocument Text, such as OpenOffice.org XML (*.sxw), which was used by OpenOffice.org version 1.x and older StarOffice versions. To a lesser extent, odt2txt may be useful to extract content from OpenDocument spreadsheets (*.ods) and OpenDocument presentations (*.odp).</p>
<p>The FILENAME argument is mandatory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--width</b>=<i>WIDTH</i></dt> 
<dd>Wrap text lines after <i>WIDTH</i> characters. The default value is <i>65</i>, which means that any words which would extend beyond column <i>65</i> are moved to a new line.</dd>
<dd>If <i>WIDTH</i> is set to <i>-1</i> then no lines will be broken</dd></dl>
<dl> 
<dt><b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to <i>FILE</i> and not to standard output.</dd> 
<dt><b>--subst</b>=<i>SUBST</i></dt> 
<dd>Select which non-ascii characters shall be replaced by ascii look-a-likes. Valid values for <i>SUBST</i> are <i>all</i>, <i>some</i> and <i>none</i>.</dd>
<dd><b>--subst</b>=<i>all</i> Substitute all characters for which substitutions are known</dd> 
 
<dd><b>--subst</b>=<i>some</i> Substitute all characters which the output charset does not contain This is the default</dd> 
 
<dd><b>--subst</b>=<i>none</i> Substitute no characters</dd></dl>
<dl> 
<dt><b>--encoding</b>=<i>X</i></dt> 
<dd>Do not try to autodetect the terminal encoding, but convert the document to encoding <i>X</i> unconditionally To find out, which terminal encoding will be used in automatic mode, use <b>--encoding</b>=<i>show</i></dd> 
<dt><b>--raw</b></dt> 
<dd>Print raw XML</dd> 
<dt><b>--version</b></dt> 
<dd>Show version and copyright information</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006,2007 Dennis Stosberg &lt;dennis@stosberg.net&gt; <br/> Uses parts of the kunzip library, Copyright 2005,2006 by Michael Kohn</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, version 2 as published by the Free Software Foundation</p> <h2>SEE ALSO</h2>
<dl> 
<dt>https://github.com/dstosberg/odt2txt</dt> 

</dl>
