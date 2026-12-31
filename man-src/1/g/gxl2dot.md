---

title: "gxl2dot(1)"
name: "gxl2dot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gxl2dot/"
description: "gxl2gv,gv2gxl – GXL-GV converters"
---

<p>gxl2gv,gv2gxl – GXL-GV converters</p> <h2>SYNOPSIS</h2>
<pre><code>gxl2gv [ -gd? ] [ -ooutfile ] [ files ]
gv2gxl [ -gd? ] [ -ooutfile ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gxl2gv</b> converts between graphs represented in GXL and in the GV language. Unless a conversion type is specified using a flag, <b>gxl2gv</b> will deduce the type of conversion from the suffix of the input file, a &quot;.gv&quot; suffix causing a conversion from GV to GXL, and a &quot;.gxl&quot; suffix causing a conversion from GXL to GV. If no suffix is available, e.g. when the input is from a pipe, and no flags are used then <b>gxl2gv</b> assumes the type of the input file from its executable name so that <b>gxl2gv</b> converts from GXL to GV, and <b>gv2gxl</b> converts from GV to GXL.</p>
<p>GXL supports a much richer graph model than GV. <b>gxl2gv</b> will attempt to map GXL constructs into the analogous GV construct when this is possible. If not, the GXL information is stored as an attribute. The intention is that applying <b>gxl2gv|gv2gxl</b> is semantically equivalent to the identity operator.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-g</b></dt> 
<dd>The command name and input file extensions are ignored, the input is taken as a GV file and a GXL file is generated.</dd> 
<dt><b>-d</b></dt> 
<dd>The command name and input file extensions are ignored, the input is taken as a GXL file and a GV file is generated.</dd> 
<dt><b>-?</b></dt> 
<dd>Prints usage information and exits.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>If specified, the output will be written into the file <i>outfile</i>. Otherwise, output is written to standard out.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in GXL or GV. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>RETURN CODES</h2>
<p>Both <b>gxl2gv</b> and <b>gv2gxl</b> return <b>0</b> if there were no problems during conversion; and non-zero if any error occurred.</p> <h2>BUGS</h2>
<p><b>gxl2gv</b> will only convert in one direction even if given multiple files with varying suffixes.</p>
<p>The conversion can only handle one graph per GXL file.</p>
<p>There are some GXL constructs which <b>gxl2gv</b> cannot handle.</p> <h2>AUTHORS</h2>
<p>Krishnam Pericherla &lt;kp@research.att.com&gt; <br/> Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dot/">dot</a>(1), <a href="/docs/linux/man/1-neato/">neato</a>(1), <a href="/docs/linux/man/1-twopi/">twopi</a>(1)</p>
