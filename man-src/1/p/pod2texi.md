---

title: "pod2texi(1)"
name: "pod2texi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2texi/"
description: "pod2texi – convert Pod to Texinfo"
---

<p>pod2texi – convert Pod to Texinfo</p> <h2>SYNOPSIS</h2>
<pre><code>  pod2texi [OPTION]... POD...</code></pre><h2>DESCRIPTION</h2>
<p>Translate Pod file(s) to Texinfo. There are two basic modes of operation. First, by default, each Pod is translated to a standalone Texinfo manual.</p>
<p>Second, if &quot;--base-level&quot; is set higher than 0, each Pod is translated to a file suitable for @include, and one more file with a main menu and all the @include is generated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--appendix-sections</b></dt> 
<dd>Use appendix sectioning commands (@appendix, ...) instead of the default numbered sectioning Texinfo @-commands (@chapter, @section, ...).</dd> 
<dt><b>--base-level</b>=<i>NUM|NAME</i></dt> 
<dd>Sets the level of the &quot;head1&quot; commands. It may be an integer or a Texinfo sectioning command (without the &quot;@&quot;): 1 corresponds to the @chapter/@unnumbered level, 2 to the @section level, and so on. The default is 0, meaning that &quot;head1&quot; commands are still output as chapters, but the output is arranged as a standalone manual. <p>If the level is not 0, the Pod file is rendered as a fragment of a Texinfo manual suitable for @include. In this case, each Pod file has an additional sectioning command covering the entire file, one level above the &quot;--base-level&quot; value. Therefore, to make each Pod file a chapter in a large manual, you should use &quot;section&quot; as the base level.</p> <p>For an example of making Texinfo out of the Perl documentation itself, see &quot;contrib/perldoc-all&quot; in the Texinfo source distribution.</p> </dd> 
<dt><b>--debug</b>=<i>NUM</i></dt> 
<dd>Set debugging level to <i>NUM</i>.</dd> 
<dt><b>--generate-setfilename</b></dt> 
<dd>Generate a @setfilename line for standalone manuals. Can be negated with &quot;--no-generate-setfilename&quot;. Ignored if &quot;--base-level&quot; is not 0.</dd> 
<dt><b>--headings-as-sections</b></dt> 
<dd>Use headings commands (@heading, ...) instead of the default numbered sectioning Texinfo @-commands (@chapter, @section, ...). The sectioning command covering the entire file output for each Pod file if <b>--base-level</b> is not 0 is a numbered command.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help and exit.</dd> 
<dt><b>--menus</b></dt> 
<dd>Output node menus. If there is a main manual, its Top node menu is always output, since a master menu is generated. Other nodes menus are not output in the default case.</dd> 
<dt><b>--outdir</b>=<i>NAME</i></dt> 
<dd>If there is a main manual with include files (each corresponding to an input Pod file), then the generated Texinfo files are put in directory <i>NAME</i>. Default is based on &quot;--subdir&quot;.</dd> 
<dt><b>--output</b>=<i>NAME</i></dt> 
<dd>Name for the first manual, or the main manual if there is a main manual. Default is to write to standard output.</dd> 
<dt><b>--no-section-nodes</b></dt> 
<dd>Use anchors for sections instead of nodes.</dd> 
<dt><b>--no-fill-section-gaps</b></dt> 
<dd>Do not fill sectioning gaps with empty @unnumbered files. Ordinarily, it's good to keep the sectioning hierarchy intact.</dd> 
<dt><b>--preamble</b>=<i>STR</i></dt> 
<dd>Insert <i>STR</i> as top boilerplate before menu and includes. If <i>STR</i> is set to &quot;-&quot;, read the top boilerplate from the standard input. The default top boilerplate is a minimal beginning for a Texinfo document.</dd> 
<dt><b>--setfilename</b>=<i>STR</i></dt> 
<dd>Use <i>STR</i> in top boilerplate before menu and includes for @setfilename for the main manual, if &quot;--base-level&quot; is not set to 0. Ignored if &quot;--base-level&quot; is 0. No @setfilename is output in the default case for the main manual.</dd> 
<dt><b>--subdir</b>=<i>NAME</i></dt> 
<dd>If there is a main manual with include files (each corresponding to an input Pod file), then those include files are included from <i>NAME</i>. <p>If &quot;--outdir&quot; is set, <i>NAME</i> should in general be set to the relative directory between the main manual and &quot;--outdir&quot; argument.</p> </dd> 
<dt><b>--unnumbered-sections</b></dt> 
<dd>Use unnumbered sectioning commands (@unnumbered, ...) instead of the default numbered sectioning Texinfo @-commands (@chapter, @section, ...).</dd> 
<dt><b>--top</b>=<i>TOP</i></dt> 
<dd>Name of the @top element for the main manual. May contain Texinfo code.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pod::Simple::Texinfo. perlpod. The Texinfo manual. Texinfo home page: &lt;https://www.gnu.org/software/texinfo/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2012-2026 Free Software Foundation, Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>There is NO WARRANTY, to the extent permitted by law.</p> <h2>AUTHOR</h2>
<p>Patrice Dumas &lt;bug-texinfo@gnu.org&gt;.</p>
