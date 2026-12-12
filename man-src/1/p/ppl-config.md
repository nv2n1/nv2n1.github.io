---

title: "ppl-config(1)"
name: "ppl-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppl-config/"
description: "ppl-config – obtain information about an installation of the Parma Polyhedra Library"
---

<p> ppl-config &#8211; obtain information about an installation of the Parma Polyhedra Library</p>
<h2>SYNOPSIS</h2>
<p> <code>ppl-config</code> [<i>OPTION</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> Displays information, in various formats, about an installation of the Parma Polyhedra Library.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> prints this help text to stdout</dd>
<dt><code>-FFMT</code>, <code>--format</code>=<i>FMT</i></dt>
<dd> sets the output format to FMT (one of `plain&#8217;, `makefile&#8217;, `sh&#8217; or `csh&#8217;)</dd>
<dt><code>-IINT</code>, <code>--interface</code>=<i>INT</i></dt>
<dd> selects a library interface (one of `C++&#8217;, `C&#8217;, `Ciao-Prolog&#8217;, `GNU-Prolog&#8217;, `SICStus-Prolog&#8217;, `SWI-Prolog&#8217;, `XSB-Prolog&#8217;, `YAP-Prolog&#8217;, `OCaml&#8217; or `Java&#8217;)</dd>
<dt><code>-A</code>, <code>--application</code></dt>
<dd> selects output for building an application</dd>
<dt><code>-L</code>, <code>--library</code></dt>
<dd> selects output for building a library</dd>
<dt><code>-p[PFX]</code>, <code>--prefix</code>[=<i>PFX</i>]</dt>
<dd> prints or sets library prefix information</dd>
<dt><code>-e[PFX]</code>, <code>--exec-prefix</code>[=<i>PFX</i>]</dt>
<dd> prints or sets library exec-prefix information</dd>
<dt><code>-O</code>, <code>--configure-options</code></dt>
<dd> prints configuration options</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> prints version information</dd>
<dt><code>-M</code>, <code>--version-major</code></dt>
<dd> prints version major number</dd>
<dt><code>-N</code>, <code>--version-minor</code></dt>
<dd> prints version minor number</dd>
<dt><code>-R</code>, <code>--version-revision</code></dt>
<dd> prints version revision number</dd>
<dt><code>-B</code>, <code>--version-beta</code></dt>
<dd> prints version beta number</dd>
<dt><code>-E</code>, <code>--banner</code></dt>
<dd> prints library banner</dd>
<dt><code>-n</code>, <code>--coefficients</code></dt>
<dd> prints type of library coefficients</dd>
<dt><code>-i</code>, <code>--includedir</code></dt>
<dd> prints include files directory</dd>
<dt><code>-b</code>, <code>--bindir</code></dt>
<dd> prints binary executables directory</dd>
<dt><code>-l</code>, <code>--libdir</code></dt>
<dd> prints library files directory</dd>
<dt><code>-P</code>, <code>--cppflags</code></dt>
<dd> prints preprocessor flags</dd>
<dt><code>-C</code>, <code>--cflags</code></dt>
<dd> prints C compiler flags</dd>
<dt><code>-X</code>, <code>--cxxflags</code></dt>
<dd> prints C++ compiler flags</dd>
<dt><code>-D</code>, <code>--ldflags</code></dt>
<dd> prints linker flags</dd>
<dt><code>-g</code>, <code>--license</code></dt>
<dd> prints synthetic licensing information</dd>
<dt><code>-c</code>, <code>--copying</code></dt>
<dd> prints detailed licensing information</dd>
<dt><code>-u</code>, <code>--bugs</code></dt>
<dd> prints bug reporting information</dd>
<dt><code>-r</code>, <code>--credits</code></dt>
<dd> prints credits</dd></dl>
<h2>AVAILABILITY</h2>
<p> The latest version of the Parma Polyhedra Library and all the documentation is available at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code>. </p>
<h2>AUTHOR</h2>
<p> See the file <code>CREDITS</code> in the source distribution or use the command <code>ppl-config --credits</code> for a list of contributors. </p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;ppl-devel [at] cs.unipr.it&gt;.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;ppl-devel [at] cs.unipr.it&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright (C) 2001-2010 Roberto Bagnara &lt;bagnara [at] cs.unipr.it&gt; Copyright (C) 2010-2011 BUGSENG srl (<a rel="nofollow" href="http://bugseng.com)">http://bugseng.com)</a><br/>
 This is free software; see the file <code>COPYING</code> in the source distribution or use the command <code>ppl-config --copying</code> to obtain the copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>SEE ALSO</h2>
<p> <code>libppl(3)</code> </p>
<p> <code>libppl_c(3)</code> </p>
<p> Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library User&#8217;s Manual (version 0.11.2),</i> available (in several formats) at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code> . </p>
<p> Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library C Language Interface User&#8217;s Manual (version 0.11.2),</i> available (in several formats) at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code> . </p>
<p> Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library Java Language Interface User&#8217;s Manual (version 0.11.2),</i> available (in several formats) at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code> . </p>
<p> Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library OCaml Language Interface User&#8217;s Manual (version 0.11.2),</i> available (in several formats) at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code> . </p>
<p> Roberto Bagnara, Patricia M. Hill, and Enea Zaffanella. <i>The Parma Polyhedra Library Prolog Language Interface User&#8217;s Manual (version 0.11.2),</i> available (in several formats) at <code><a rel="nofollow" href="http://www.cs.unipr.it/ppl/">http://www.cs.unipr.it/ppl/</a></code> . </p>
