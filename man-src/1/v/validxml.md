---
title: "validxml(1)"
name: "validxml"
section: "1"
letter: "v"
url: "/docs/linux/man/1-validxml/"
description: "validxml – Command-line driver for XML::Validate."
---

<p>validxml – Command-line driver for XML::Validate.</p> <h2>SYNOPSIS</h2>
<pre><code>    validxml *.xml
    validxml --assert-invalid *.xml</code></pre><h2>DESCRIPTION</h2>
<p>Command-line driver for XML::Validate using the 'BestAvailable' processing type.</p> <h3>Commandline Options</h3>
<dl> 
<dt>--assert-invalid</dt> 
<dd>Swap the ok/not ok so invalid things are OK - still output the validation error) - this is useful for schema &quot;unit tests&quot;.</dd> 
<dt>--backend [validator type]</dt> 
<dd>Specify an &quot;XML::Validate&quot; backend to use (e.g LibXML, Xerces). Defaults to <i>BestAvailable</i>.</dd>
</dl> <h3>Output</h3>
<p>Output is Test::Harness compatible.</p>

<pre>    1..scalar @files
    ok - filename/not ok - filename - validation error
</pre> <h2>VERSION</h2>
<p>$Revision: 1.10 $</p>
<p>$Id: validxml.pl,v 1.10 2006/04/07 09:43:10 johnl Exp $</p> <h2>AUTHOR</h2>
<p>Nicola Worthington</p>
<p>$Author: johnl $</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
