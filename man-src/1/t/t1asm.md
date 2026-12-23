---

title: "t1asm(1)"
name: "t1asm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1asm/"
description: "t1asm – assemble PostScript Type 1 font"
---

<p>t1asm – assemble PostScript Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1asm [-a|-b] [-l length]
    [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>t1asm</b> assembles Adobe Type 1 font programs into either PFA (hexadecimal) or PFB (binary) formats from a human-readable form. If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p>
<p><b>t1asm</b> tokenizes the charstring data and performs eexec and charstring encryption as specified in the ``black book,'' <i>Adobe Type 1 Font Format.</i></p>
<p>The input must have a line of the form</p> <pre><b>/-|{string currentfile exch readstring pop}executeonly def</b>
</pre><p>which defines the command, in this case `-|', that is to start charstring data. It is an error not to define such a command. Another common name for this command is `RD'.</p><p>After the start of the <b>Subrs</b> array in the input, all open braces `{' not in a comment begin a charstring. Such a charstring is terminated by the next non-comment close brace `}'. Within such a charstring, only comments, integers, and valid charstring commands are allowed. Valid charstring command names can be found in <i>Adobe Type 1 Font Format</i> and other documents describing the newer Type 2 opcodes. The format within a charstring is unimportant as long as integers and commands are separated by at least a one whitespace (space, tab, newline) character. Note that within charstrings, comments are discarded because they cannot be encoded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--pfa</b>, <b>-a</b></dt> 
<dd>Output in PFA (ASCII) format.</dd> 
<dt><b>--pfb</b>, <b>-b</b></dt> 
<dd>Output in PFB (binary) format. This is the default.</dd> 
<dt><b>--block-length=</b><i>num, </i><b>-l</b><i> num</i></dt> 
<dd>PFB only: Set the maximum output block length to <i>num.</i> The default length is as large as memory allows.</dd> 
<dt><b>--line-length=</b><i>num, </i><b>-l</b><i> num</i></dt> 
<dd>PFA only: Set the maximum length of encrypted lines in the output to <i>num.</i> (These are the lines consisting wholly of hexadecimal digits.) The default is 64.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>% t1asm Utopia-Regular.raw &gt; Utopia-Regular.pfb
% t1asm -a Utopia-Regular.raw &gt; Utopia-Regular.pfa</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1), <b><a href="/docs/linux/man/1-t1ascii/">t1ascii</a></b>(1), <b><a href="/docs/linux/man/1-t1binary/">t1binary</a></b>(1), <b><a href="/docs/linux/man/1-t1unmac/">t1unmac</a></b>(1), <b><a href="/docs/linux/man/1-t1mac/">t1mac</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i> is available free from Adobe as a PDF file. http://partners.adobe.com/asn/developer/PDFS/TN/T1_SPEC.PDF</p>
<p><i>The Type 2 Charstring Format,</i> also available from Adobe as a PDF file, describes the newer Type 2 operators, which are also used in some multiple-master Type 1 fonts like Adobe Jenson and Kepler. http://partners.adobe.com/asn/developer/PDFS/TN/5177.Type2.pdf</p> <h2>AUTHORS</h2>
<p>Lee Hetherington (ilh@lcs.mit.edu) <br/> Eddie Kohler (ekohler@gmail.com)</p>
