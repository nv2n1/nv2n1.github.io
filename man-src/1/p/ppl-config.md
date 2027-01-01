---

title: "ppl-config(1)"
name: "ppl-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppl-config/"
description: "ppl-config – obtain information about an installation of the Parma Polyhedra Library"
---

<p>ppl-config – obtain information about an installation of the Parma Polyhedra Library</p> <h2>SYNOPSIS</h2>
<pre><code>ppl-config [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Displays information, in various formats, about an installation of the Parma Polyhedra Library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>prints this help text to stdout</dd> 
<dt><b>-FFMT</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>sets the output format to FMT (one of `plain', `makefile', `sh' or `csh')</dd> 
<dt><b>-IINT</b>, <b>--interface</b>=<i>INT</i></dt> 
<dd>selects a library interface (one of `C++', `C', `Ciao-Prolog', `GNU-Prolog', `SICStus-Prolog', `SWI-Prolog', `XSB-Prolog', `YAP-Prolog', `OCaml' or `Java')</dd> 
<dt><b>-A</b>, <b>--application</b></dt> 
<dd>selects output for building an application</dd> 
<dt><b>-L</b>, <b>--library</b></dt> 
<dd>selects output for building a library</dd> 
<dt><b>-p[PFX]</b>, <b>--prefix</b>[=<i>PFX</i>]</dt> 
<dd>prints or sets library prefix information</dd> 
<dt><b>-e[PFX]</b>, <b>--exec-prefix</b>[=<i>PFX</i>]</dt> 
<dd>prints or sets library exec-prefix information</dd> 
<dt><b>-O</b>, <b>--configure-options</b></dt> 
<dd>prints configuration options</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>prints version information</dd> 
<dt><b>-M</b>, <b>--version-major</b></dt> 
<dd>prints version major number</dd> 
<dt><b>-N</b>, <b>--version-minor</b></dt> 
<dd>prints version minor number</dd> 
<dt><b>-R</b>, <b>--version-revision</b></dt> 
<dd>prints version revision number</dd> 
<dt><b>-B</b>, <b>--version-beta</b></dt> 
<dd>prints version beta number</dd> 
<dt><b>-E</b>, <b>--banner</b></dt> 
<dd>prints library banner</dd> 
<dt><b>-n</b>, <b>--coefficients</b></dt> 
<dd>prints type of library coefficients</dd> 
<dt><b>-i</b>, <b>--includedir</b></dt> 
<dd>prints include files directory</dd> 
<dt><b>-b</b>, <b>--bindir</b></dt> 
<dd>prints binary executables directory</dd> 
<dt><b>-l</b>, <b>--libdir</b></dt> 
<dd>prints library files directory</dd> 
<dt><b>-P</b>, <b>--cppflags</b></dt> 
<dd>prints preprocessor flags</dd> 
<dt><b>-C</b>, <b>--cflags</b></dt> 
<dd>prints C compiler flags</dd> 
<dt><b>-X</b>, <b>--cxxflags</b></dt> 
<dd>prints C++ compiler flags</dd> 
<dt><b>-D</b>, <b>--ldflags</b></dt> 
<dd>prints linker flags</dd> 
<dt><b>-g</b>, <b>--license</b></dt> 
<dd>prints synthetic licensing information</dd> 
<dt><b>-c</b>, <b>--copying</b></dt> 
<dd>prints detailed licensing information</dd> 
<dt><b>-u</b>, <b>--bugs</b></dt> 
<dd>prints bug reporting information</dd> 
<dt><b>-r</b>, <b>--credits</b></dt> 
<dd>prints credits</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The latest version of the Parma Polyhedra Library and all the documentation is available at <b>http://bugseng.com/products/ppl/</b>.</p>
 <h2>AUTHOR</h2>
<p>See the file <b>CREDITS</b> in the source distribution or use the command <b>ppl-config --credits</b> for a list of contributors.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;ppl-devel@cs.unipr.it&gt;.</p> <h2>COPYRIGHT AND NO WARRANTY</h2>
<p>Copyright (C) 2001-2010 Roberto Bagnara &lt;bagnara@cs.unipr.it&gt; Copyright (C) 2010-2016 BUGSENG srl (http://bugseng.com) <br/> This is free software; see the file <b>COPYING</b> in the source distribution or use the command <b>ppl-config --copying</b> to obtain the copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;ppl-devel@cs.unipr.it&gt;.</p> <h2>SEE ALSO</h2>
<p><b>libppl(3)</b></p>
<p><b>libppl_c(3)</b></p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library C Language Interface User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library Java Language Interface User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library OCaml Language Interface User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
<p>Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library Prolog Language Interface User's Manual (version 1.2)</i>, available (in several formats) at <b>http://bugseng.com/products/ppl/</b> .</p>
