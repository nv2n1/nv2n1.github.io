---
title: "m17nDebug(3)"
name: "m17ndebug"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ndebug/"
description: "m17nDebug_-_Debug – – Support for m17n library users to debug their programs."
---

<p>m17nDebug_-_Debug – - Support for m17n library users to debug their programs.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>MFace * mdebug_dump_face (MFace *face, int indent) Dump a face. MInputMethod * mdebug_dump_im (MInputMethod *im, int indent) Dump an input method. int mdebug_hook () Hook function called on an error. MText * mdebug_dump_mtext (MText *mt, int indent, int fullp) Dump an M-text. MSymbol mdebug_dump_symbol (MSymbol symbol, int indent) Dump a symbol. MSymbol mdebug_dump_all_symbols (int indent) Dump all symbol names.</p><h2>Detailed Description</h2>
<p>Support for m17n library users to debug their programs.</p>
<p>The m17n library provides the following facilities to support the library users to debug their programs.</p>

<dl> 
<dt>•</dt> 
<dd>Environment variables to control printing of various information to stderr.</dd>
</dl>

<dl> 
<dt> •</dt> 
<dd>MDEBUG_INIT -- If set to 1, print information about the library initialization on the call of <b>M17N_INIT()</b>.</dd> 
<dt> •</dt> 
<dd>MDEBUG_FINI -- If set to 1, print counts of objects that are not yet freed on the call of <b>M17N_FINI()</b>.</dd> 
<dt> •</dt> 
<dd>MDEBUG_CHARSET -- If set to 1, print information about charsets being loaded from the m17n database.</dd> 
<dt> •</dt> 
<dd>MDEBUG_CODING -- If set to 1, print information about coding systems being loaded from the m17n database.</dd> 
<dt> •</dt> 
<dd>MDEBUG_DATABASE -- If set to 1, print information about data being loaded from the m17n database.</dd> 
<dt> •</dt> 
<dd>MDEBUG_FONT -- If set to 1, print information about fonts being selected and opened.</dd> 
<dt> •</dt> 
<dd>MDEBUG_FLT -- If set to 1, 2, or 3, print information about which command of Font Layout Table are being executed. The bigger number prints the more detailed information.</dd> 
<dt> •</dt> 
<dd>MDEBUG_INPUT -- If set to 1, print information about how an input method is running.</dd> 
<dt> •</dt> 
<dd>MDEBUG_ALL -- Setting this variable to 1 is equivalent to setting all the above variables to 1.</dd> 
<dt> •</dt> 
<dd>MDEBUG_OUTPUT_FILE -- If set to a file name, the above debugging information is appended to the file. If set to 'stdout', the information is printed to stdout.</dd>
</dl>
<ul> <li>Functions to print various objects in a human readable way. See the documentation of mdebug_dump_XXXX() functions.</li> <li>The hook function called on an error. See the documentation of <b>mdebug_hook()</b>.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
