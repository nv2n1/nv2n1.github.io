---

title: "t1disasm(1)"
name: "t1disasm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1disasm/"
description: "t1disasm – disassemble PostScript Type 1 font"
---

<p>t1disasm – disassemble PostScript Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1disasm [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1disasm</b> disassembles Adobe Type 1 font programs in either PFA (hexadecimal) or PFB (binary) formats into human-readable form. If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p>
<p><b>t1disasm</b> performs eexec and charstring decryption as specified in the ``black book'', <i>Adobe Type 1 Font Format.</i> Additionally, the charstring binary tokens are expanded into human-readable text form, using the names given in the black book and later documents describing Type 2 opcodes.</p> <h2>EXAMPLES</h2>
<pre>% t1disasm Utopia-Regular.pfb Utopia-Regular.raw
% t1disasm Utopia-Regular.pfa Utopia-Regular.raw</pre>
<p>In <b>Subrs</b> entries in Utopia-Regular.raw will look like</p> <pre><b>dup 5 {</b>
<b>        8 111 vstem</b>
<b>        -12 128 hstem</b>
<b>        707 -20 hstem</b>
<b>        return</b>
<b>        } |</b>
</pre><p>and the <b>CharStrings</b> entries like</p><pre><b>/exclam {</b>
<b>        58 242 hsbw</b>
<b>        6 callsubr</b>
<b>        5 4 callsubr</b>
<b>        63 707 rmoveto</b>
<b>        -54 0 -5 -22 4 -45 rrcurveto</b>
<b>        40 -431 rlineto</b>
<b>        29 hlineto</b>
<b>        42 431 rlineto</b>
<b>        4 45 -5 22 -55 0 rrcurveto</b>
<b>        closepath</b>
<b>        6 4 callsubr</b>
<b>        -719 vmoveto</b>
<b>        243 callsubr</b>
<b>        endchar</b>
<b>        } |-</b>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1), <b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1), <b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1unmac/">t1unmac</a></b>(1), <b><a href="/docs/linux/man/1-t1mac/">t1mac</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i> is available free from Adobe as a PDF file: http://partners.adobe.com/asn/developer/PDFS/TN/T1_SPEC.PDF</p>
<p><i>The Type 2 Charstring Format,</i> also available from Adobe as a PDF file, describes the newer Type 2 operators, which are also used in some multiple-master Type 1 fonts like Adobe Jenson and Kepler: http://partners.adobe.com/asn/developer/PDFS/TN/5177.Type2.pdf</p> <h2>AUTHORS</h2>
<p>Lee Hetherington (ilh@lcs.mit.edu) <br/> Eddie Kohler (ekohler@gmail.com)</p>
