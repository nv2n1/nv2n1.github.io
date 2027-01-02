---
title: "typemaker2(1)"
name: "typemaker2"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typemaker2/"
description: "typemaker2 – creates source and header files for the given XML file"
---

<p>typemaker2 – creates source and header files for the given XML file</p> <h2>SYNOPSIS</h2>
<pre><code>typemaker2 [global options] &lt;command&gt; [local options]</code></pre><h2>DESCRIPTION</h2>
<p>This tool generates source and header files for simple data containers from XML files. It creates fromDb and toDb functions for structs and getters and setters for any member.</p>
<p>This makes it easier to maintain data containers with many members (as in AB_TRANSACTION).</p>
<p>A member you add to the XML file will immediately be loaded, saved, destroyed and copied with the rest of the struct upon request (e.g. _fromDb() will load all members from a GWEN_DB).</p>
<p>The current version creates a C file and headers for it.</p>
<p>It also creates appropriate API documentation if provided with the source XML file.</p> <h2>GLOBAL OPTIONS</h2>
<p>-D PARAM, --api=PARAM</p>
<p>API declaration prefix (like GWENHYWFAR_API)</p>
<p>--public=PARAM</p>
<p>Name of the public header file to create</p>
<p>--library=PARAM</p>
<p>Name of the library header file to create</p>
<p>--protected=PARAM</p>
<p>Name of the protected header file to create</p>
<p>--private=PARAM</p>
<p>Name of the private header file to create</p>
<p>--code=PARAM</p>
<p>Name of the code file to create</p>
<p>--destfolder=PARAM</p>
<p>Destination folder</p>
<p>--lang=PARAM</p>
<p>Language for which to create the headers and code</p>
<p>-I PARAM, --include=PARAM</p>
<p>Add folder to include for type lookup</p>
<p>-d, --defs-only</p>
<p>Only write def files (*.tm2)</p>
<p>--no-defs</p>
<p>Dont write def files (*.tm2)</p>
<p>-h, --help</p>
<p>Show this help screen</p> <h2>COMMANDS</h2>
<p>build</p>
<p>This command creates source and header files for the given file</p> <h2>BUGS</h2>
<p>No bugs known at the time of writing this manual page.</p> <h2>COPYING</h2>
<p>Copyright (C) Martin Preuß. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p>
<p>The manpage was composed by Micha Lenk and converted by the nifty tool Asciidoctor into a manpage.</p> <h2>AUTHOR</h2>
<p>Micha Lenk</p>
