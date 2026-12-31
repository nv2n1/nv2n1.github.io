---

title: "sty2dtx(1)"
name: "sty2dtx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sty2dtx/"
description: "sty2dtx – Converts a LaTeX .sty file to a documented .dtx file"
---

<p>sty2dtx -- Converts a LaTeX .sty file to a documented .dtx file</p> <h2>VERSION</h2>
<p>Version: v2.4 - 2022/10/18</p> <h2>LINKS</h2>
<p>CTAN: https://ctan.org/pkg/sty2dtx</p>
<p>Repository: https://github.com/MartinScharrer/sty2dtx</p>
<p>Issues: https://github.com/MartinScharrer/sty2dtx/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2022 Martin Scharrer &lt;martin.scharrer@web.de&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>DESCRIPTION</h2>
<p>Converts a .sty file (LaTeX package) to .dtx format (documented LaTeX source), by surrounding macro definitions with 'macro' and 'macrocode' environments. The macro name is automatically inserted as an argument to the 'macro' environemnt. Code lines outside macro definitions are wrapped only in 'macrocode' environments. Empty lines are removed. The script is not thought to be fool proof and 100% accurate but rather as a good start to convert undocumented style files to .dtx files.</p> <h3>Basic Usage</h3>
<pre>     perl sty2dtx.pl infile [infile ...] outfile
</pre>
<p>or</p>

<pre>     perl sty2dtx.pl &lt; file.sty &gt; file.dtx
</pre> <h3>Supported Definitions</h3>
<p>The following macro definitions are detected when they are at the start of a line (can be prefixed by \global, \long, \protected and/or \outer):</p>

<pre>    \def   \edef   \gdef   \xdef
    \newcommand{\name}     \newcommand*{\name}
    \newcommand\name       \newcommand*\name
    \renewcommand{\name}   \renewcommand*{\name}
    \renewcommand\name     \renewcommand*\name
    \providecommand{\name} \providecommand*{\name}
    \providecommand\name   \providecommand*\name
    \@namedef{\name}       \@namedef\name
</pre>
<p>The following environment definitions are detected when they are at the start of a line:</p>

<pre>    \newenvironment{name}  \renewenvironemnt{name}  \provideenvironment{name}
</pre>
<p>The macro and environment definition must either end at the same line or with a '&quot;}&quot;' on its own on a line.</p> <h2>USAGE</h2>
<pre>  sty2dtx [&lt;options&gt;] [--&lt;VAR&gt;=&lt;VALUE&gt; ...] [--] [&lt;infile(s)&gt;] [&lt;outfile&gt;]
</pre> <h3>Files</h3>
<ul> <li>can be '&quot;-&quot;' for STDIN or STDOUT, which is the default if no files are given</li> <li>multiple input files are merged to one output file</li>
</ul> <h3>Variables</h3>
<p>Variables can be defined using</p>

<pre>  --&lt;VAR&gt;=&lt;VALUE&gt;
</pre>
<p>or</p>

<pre>  --&lt;VAR&gt; &lt;VALUE&gt;
</pre>
<p>and will be used for substitutions in the template file.</p>
<p><i>Common variables:</i></p>

<pre>      author, email, maintainer, year (for copyright),
      version, date, description (of package/class),
      type (either 'package' default or 'class'),
      filebase (automatically set from output or input file name),
</pre> <h3>Options</h3>
<dl> 
<dt><b>-h</b>           Print this help text</dt> 
 
<dt><b>-H</b>           Print extended help</dt> 
 
<dt><b>-V</b>           Print version and copyright</dt> 
 
<dt><b>-v</b>           Be verbose</dt> 
 
<dt><b>-o</b> <i>output</i>    Use given file as output</dt> 
 
<dt><b>-O</b>           Overwrite already existing output file(s)</dt> 
 
<dt><b>-B</b>           Use basename of single input file for output file</dt> 
 
<dt><b>-I</b>           Also create .ins (install) file</dt> 
 
<dt><b>-c</b>           Only use code section (like v1.0)</dt> 
 
<dt><b>-r</b>           Remove existing 'macro', 'macrocode', etc. environments.</dt> 
 
<dt><b>-R</b>           Do not remove existing 'macro', 'macrocode', etc. environments.</dt> 
 
<dt><b>-i</b> <i>ins-file</i>  Create .ins file with given name</dt> 
 
<dt><b>-t</b> <i>template</i>  Use this file as template instead of the default one</dt> 
 
<dt><b>-T</b> <i>template</i>  Use this file as template for the .ins file</dt> 
 
<dt><b>-e</b> <i>file</i>      Export default .dtx template to file and exit</dt> 
 
<dt><b>-E</b> <i>file</i>      Export default .ins template to file and exit</dt> 
 
<dt><b>-D</b>           Use current date as file date</dt> 
 
<dt><b>-F</b> <i>file</i>      Read more options and variables from file.</dt> 
 
<dt><b>-N</b>           Do not read default config file; must be the first option</dt> 

</dl> <h3>Config files</h3>
<p>A default config file either named 'sty2dtx.cfg' or '.sty2dtx.cfg' is searched in the current directory, the users home directory and the directory of this script, in this order. The first one found is loaded. If none is found the 'texmf' tree is searched for a 'sty2dtx.cfg' config file. As with -F files the config file should contain one option or variable per line. Lines starting with '&quot;%&quot;' or '&quot;#&quot;' are ignored.</p> <h2>Examples</h2>
<p>Produce 'file.dtx' from 'file.sty':</p>

<pre>    sty2dtx.pl &lt; file.sty &gt; file.dtx
</pre>
<p>or</p>

<pre>    sty2dtx.pl file.sty file.dtx
</pre>
<p>or</p>

<pre>    sty2dtx.pl -B file.sty
</pre>
<p>Produce 'file.dtx' and 'file.ins' from 'file.sty':</p>

<pre>    sty2dtx.pl -I file.sty file.dtx
</pre>
<p>or</p>

<pre>    sty2dtx.pl file.sty -i file.sty file.dtx
</pre>
<p>or</p>

<pre>    sty2dtx.pl -IB file.sty
</pre>
<p>Set custom variable values:</p>

<pre>    sty2dtx.pl --author Me --email me@there.com mypkg.sty mypkg.dtx
</pre>
<p>Produce DTX file for a class:</p>

<pre>    sty2dtx.pl --type class mycls.sty mycls.dtx
</pre> <h2>AUTHOR</h2>
<p>Martin Scharrer</p>
<p>E-mail: martin.scharrer@web.de</p>
<p>WWW: &lt;http://www.scharrer-online.de&gt;</p>
