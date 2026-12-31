---

title: "xkbprint(1)"
name: "xkbprint"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbprint/"
description: "xkbprint – print an XKB keyboard description"
---

<p>xkbprint – print an XKB keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>xkbprint [options] source [ output_file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xkbprint</i> command generates a printable or encapsulated PostScript description of the XKB keyboard description specified by <i>source</i>. The <i>source</i> can be any compiled keymap (.xkm) file that includes a geometry description or an X display specification. If an <i>output_file</i> is specified, xkbprint writes to it. If no output file is specified, xkbprint creates replaces the extension of the source file with <i>.ps</i> or <i>.eps</i> depending on the requested format. If the source is a non-local X display (e.g.:0), xkbprint appends the appropriate prefix to the display specification, replacing the colon with a dash. For a local display, xkprint uses server-<i>n</i> where <i>n</i> is the number of the display.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>Prints a usage message.</dd> 
<dt><b>-color</b></dt> 
<dd>Print using the colors specified in the geometry file; by default, xkbprint prints a black-and-white image of the keyboard.</dd> 
<dt><b>-dflts</b></dt> 
<dd>Attempt to compute default names for any missing components, such as keys.</dd> 
<dt><b>-diffs</b></dt> 
<dd>Show symbols only where they are explicitly bound.</dd> 
<dt><b>-eps</b></dt> 
<dd>Generate an encapsulated PostScript file.</dd> 
<dt><b>-fit</b></dt> 
<dd>Fit the keyboard image on the page (default).</dd> 
<dt><b>-full</b></dt> 
<dd>Print the keyboard at full size.</dd> 
<dt><b>-grid <i>res</i></b></dt> 
<dd>Print a grid with <i>res</i> mm resolution over the keyboard.</dd> 
<dt><b>-if <i>fontName</i></b></dt> 
<dd>Specifies an internal PostScript type 1 font to dump to the specified output file or to <i>fontName</i>.pfa, if no output file is specified. No keyboard description is printed if an internal font is dumped.</dd> 
<dt><b>-label <i>type</i></b></dt> 
<dd>Specifies the labels to be printed on keys; valid types are: <i>none</i>, <i>name</i>, <i>code</i>, and <i>symbols</i>.</dd> 
<dt><b>-lc <i>&lt;locale&gt;</i></b></dt> 
<dd>Specifies a locale in which KeySyms should be resolved.</dd> 
<dt><b>-level1</b></dt> 
<dd>Generate level 1 PostScript.</dd> 
<dt><b>-level2</b></dt> 
<dd>Generate level 2 PostScript.</dd> 
<dt><b>-lg <i>group</i></b></dt> 
<dd>Print symbols in keyboard groups starting from <i>group</i>.</dd> 
<dt><b>-ll <i>level</i></b></dt> 
<dd>Print symbols starting from shift level <i>level</i>.</dd> 
<dt><b>-mono</b></dt> 
<dd>Generate black-and-white image of keyboard (default).</dd> 
<dt><b>-n <i>num</i></b></dt> 
<dd>Print <i>num</i> copies.</dd> 
<dt><b>-nkg <i>num</i></b></dt> 
<dd>Print the symbols in <i>num</i> keyboard groups.</dd> 
<dt><b>-npk <i>num</i></b></dt> 
<dd>Number of keyboard images to print on each page; for EPS files, this specifies the total number of keyboard images to print.</dd> 
<dt><b>-o <i>file</i></b></dt> 
<dd>Write output to <i>file</i>.</dd> 
<dt><b>-R<i>directory</i></b></dt> 
<dd>Use <i>directory</i> as the root directory; all path names are interpreted relative to <i>directory</i>.</dd> 
<dt><b>-pict <i>which</i></b></dt> 
<dd>Controls use of pictographs instead of keysym names where available. <i>which</i> can be any of <i>all</i>, <i>none</i>, or <i>common</i> (default).</dd> 
<dt><b>-synch</b></dt> 
<dd>Forces synchronization for X requests.</dd> 
<dt><b>-version</b></dt> 
<dd>Print out the program version and exit.</dd> 
<dt><b>-w <i>level</i></b></dt> 
<dd>Sets warning level (0 for no warning, 10 for all warnings).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-xkbcomp/">xkbcomp</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Erik Fortune, Silicon Graphics</p>
