---
title: "edtx2dtx(1)"
name: "edtx2dtx"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edtx2dtx/"
description: "edtx2dtx – Convert .edtx into .dtx"
---

<p>edtx2dtx – Convert .edtx into .dtx</p> <h2>SYNOPSIS</h2>
<pre><code>edtx2dtx filename.edtx &gt; filename.dtx</code></pre><h2>DESCRIPTION</h2>
<p>This utility wraps code chunks by a (commented and properly indented) \begin{macrocode} and \end{macrocode} pair. A code chunk is any sequence of lines not introduced by a single (possibly indented) comment character (%); i.e. both non-commented lines and lines introduced by multiple comment characters count as code, and documentation lines may be indented.</p>
<p>The part of the file which should be processed should be marked by a \begin{macrocode} and \end{macrocode} pair. In other words, everything preceding \begin{macrocode} is considered a header and not changed, and everything following \end{macrocode} is considered a trailer and not changed. In fact, any number of \begin{macrocode} — \end{macrocode} pairs is allowed. (The system allows for the driver to remain as is, and also makes it easy to paste a .dtx file into an .edtx, as using this utility on a .dtx does not change the file.)</p>
<p>The utility furthermore replaces the first occurrence of &lt;filename&gt;.edtx in the header, followed by an optional parenthesized note, with &lt;filename&gt;.dtx, plus the note on how the file was generated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --comment</b></dt> 
<dd>The input comment character; the default is %. (Any input comment characters in the header and the trailer will be replaced by the output comment character, which is always %.)</dd>
</dl>
<p><b>-b, --begin-macrocode</b> <i>regex</i></p>

<dl> 
<dt><b>-e, --end-macrocode</b> <i>regex</i></dt> 
<dd>Use these options to change the default <i>input</i> \begin{macrocode} and \end{macrocode} markers. (The <i>output</i> markers are always \begin{macrocode} and \end{macrocode}.) The markers should be given as regular expressions matching the entire line. The input markers are not kept in the file, i.e. they are replaced by the output markers.</dd>
</dl>
<p><b>-B, --Begin-macrocode</b> <i>regex</i></p>

<dl> 
<dt><b>-E, --End-macrocode</b> <i>regex</i></dt> 
<dd>As -b and -e, but the input markers are kept in the output.</dd> 
<dt><b>-s, --strip-empty</b></dt> 
<dd>If this option is given, empty lines are not included in the output.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show the version number and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If input.edtx is just like a dtx file, just without \begin{macrocode} and \end{macrocode} around every chunk of code:</p>
<dl> 
 
<dd> <pre>edtx2dtx input.edtx &gt; output.dtx
    </pre> </dd>
</dl>
<p>Memoize uses the invocation below to produce a .dtx from documented Python code of memoize-extract.py. The value of -c adapts the edtx2dtx to Python comments. -B marks everything preceding the version number statement as a header, and keeps the version number statement in the output. Similarly, -E says that the processing should stop when encountering Emacs’ local variables (which are kept, unchanged, in the output).</p>
<dl> 
 
<dd> <pre>edtx2dtx -s -c '#' -B '^__version__' -E '^# Local Variables:' $&lt; \
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>easydoctex.el</p>
