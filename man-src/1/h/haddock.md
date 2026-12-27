---
title: "haddock(1)"
name: "haddock"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haddock/"
description: "haddock – documentation tool for annotated Haskell source code"
---

<p>haddock – documentation tool for annotated Haskell source code</p>

 <h2>SYNOPSIS</h2>
<pre><code>haddock [options] file...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>haddock</b> command. Extensive documentation is available in various other formats including DVI, PostScript and HTML; see below.</p>

<p><i>file</i> is a filename containing a Haskell source module. All the modules specified on the command line will be processed together. When one module refers to an entity in another module being processed, the documentation will link directly to that entity.</p>
<p>Entities that cannot be found, for example because they are in a module that is not being processed as part of the current batch, simply will not be hyperlinked in the generated documentation. <b>haddock</b> will emit warnings listing all the identifiers it could not resolve.</p>
<p>The modules should not be mutually recursive, as <b>haddock</b> does not like swimming in circles.</p>

 <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`--'). A summary of options is included below. For a complete description, see the other documentation.</p>

<dl> 
<dt><b>-o </b><i>DIR</i><b>, --odir=</b><i>DIR</i><b></b></dt> 
<dd>directory in which to put the output files  </dd> 
<dt><b>-i </b><i>FILE</i><b>, --read-interface=</b><i>FILE</i><b></b></dt> 
<dd>read an interface from <i>FILE</i>.  </dd> 
<dt><b>-D </b><i>FILE</i><b>, --dump-interface=</b><i>FILE</i><b></b></dt> 
<dd>dump an interface for these modules in <i>FILE</i>.  </dd> 
<dt><b>-l </b><i>DIR</i><b>, --lib=</b><i>DIR</i><b></b></dt> 
<dd>location of Haddock's auxiliary files  </dd> 
<dt><b>-h</b>, <b>--html</b></dt> 
<dd>Generate documentation in HTML format. Several files will be generated into the current directory (or the specified directory if the <b>-o</b> option is given), including the following:</dd>
</dl> <dl> 
<dt><i>index.html</i></dt> 
<dd>The top level page of the documentation: lists the modules available, using indentation to represent the hierarchy if the modules are hierarchical.</dd> 
<dt><i>haddock.css</i></dt> 
<dd>The stylesheet used by the generated HTML. Feel free to modify this to change the colors or layout, or even specify your own stylesheet using the <b>--css</b> option.</dd> 
<dt><i>module.html</i></dt> 
<dd>An HTML page for each module.</dd> 
<dt><i>doc-index.html</i>, <i>doc-index-XX.html</i></dt> 
<dd>The index, split into two (functions/constructors and types/classes, as per Haskell namespaces) and further split alphabetically.</dd>
</dl> 
<dl> 
<dt><b>--hoogle</b></dt> 
<dd>output for Hoogle  </dd> 
<dt><b>--html-help=</b><i>format</i></dt> 
<dd>produce index and table of contents in mshelp, mshelp2 or devhelp format (with <i>-h</i>)  </dd> 
<dt><b>--source-base=</b>URL</dt> 
<dd>Include links to the source files in the generated documentation, where URL is the base URL where the source files can be found.  </dd> 
<dt><b>-s </b>URL, <b>--source-module=</b>URL</dt> 
<dd>Include links to the source files in the generated documentation, where URL is a source code link for each module (using the %{FILE} or %{MODULE} vars).  </dd> 
<dt><b>--source-entity=</b>URL</dt> 
<dd>Include links to the source files in the generated documentation, where URL is a source code link for each entity (using the %{FILE}, %{MODULE} or %{NAME} vars).  </dd> 
<dt><b>--comments-base=</b>URL</dt> 
<dd>URL for a comments link on the contents and index pages.</dd> 
<dt><b>--comments-module=</b>URL</dt> 
<dd>URL for a comments link for each module (using the %{MODULE} var).</dd> 
<dt><b>--comments-entity=</b>URL</dt> 
<dd>URL for a comments link for each entity (using the %{FILE}, %{MODULE} or %{NAME} vars).</dd> 
<dt><b>--css=</b><i>FILE</i></dt> 
<dd>Use the CSS <i>FILE</i> instead of the default stylesheet that comes with <b>haddock</b> for HTML output. It should specify certain classes: see the default stylesheet for details.  </dd> 
<dt><b>-p </b><i>FILE</i><b>, --prologue=</b><i>FILE</i><b></b></dt> 
<dd>Specify a file containing prologue text.  </dd> 
<dt><b>-t </b><i>TITLE</i><b>, --title=</b><i>TITLE</i><b></b></dt> 
<dd>Use <i>TITLE</i> as the page heading for each page in the documentation. This will normally be the name of the library being documented. <p>The title should be a plain string (no markup please!).</p>  </dd> 
<dt><b>-k </b><i>NAME</i><b>, --package=</b><i>NAME</i><b></b></dt> 
<dd>Specify the package name (optional).  </dd> 
<dt><b>-n</b>, <b>--no-implicit-prelude</b></dt> 
<dd>do not assume Prelude is imported  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable extra debugging output.  </dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display help.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose status reporting.  </dd> 
<dt><b>--use-contents=</b>URL</dt> 
<dd>Use a separately-generated HTML contents page.  </dd> 
<dt><b>--gen-contents</b></dt> 
<dd>Generate an HTML contents from specified interfaces.  </dd> 
<dt><b>--use-index=</b>URL</dt> 
<dd>Use a separately-generated HTML index.  </dd> 
<dt><b>--gen-index</b></dt> 
<dd>Generate an HTML index from specified interfaces.  </dd> 
<dt><b>--ignore-all-exports</b></dt> 
<dd>Behave as if all modules have the ignore-exports atribute  </dd> 
<dt><b>--hide=</b><i>MODULE</i></dt> 
<dd>Behave as if <i>MODULE</i> has the hide attribute.  </dd> 
<dt><b>--use-package=</b><i>PACKAGE</i></dt> 
<dd>The modules being processed depend on <i>PACKAGE</i>.  </dd>
</dl> <h2>FILES</h2>
<p><i>/usr/bin/haddock</i> <br/> <i>/usr/share/haddock-2.6.1/html/plus.gif</i> <br/> <i>/usr/share/haddock-2.6.1/html/minus.gif</i> <br/> <i>/usr/share/haddock-2.6.1/html/haskell_icon.gif</i> <br/> <i>/usr/share/haddock-2.6.1/html/haddock.js</i> <br/> <i>/usr/share/haddock-2.6.1/html/haddock.css</i> <br/> <i>/usr/share/haddock-2.6.1/html/haddock-DEBUG.css</i></p>
 <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/haddock/</i>, <br/> the Haddock homepage <a href="http://haskell.org/haddock/">(http://haskell.org/haddock/)</a></p>
 <h2>COPYRIGHT</h2>
<p>Haddock version 2.6.1</p>
<p>Copyright 2006-2010 Simon Marlow &lt;simonmar@microsoft.com&gt;, Dawid Waern &lt;david.waern@gmail.com&gt;. All rights reserved.</p>

 <h2>AUTHOR</h2>
<p>This manual page was written by Michael Weber &lt;michaelw@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
