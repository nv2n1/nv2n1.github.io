---

title: "mft(1)"
name: "mft"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mft/"
description: "mft – translate Metafont or MetaPost code to TeX for prettyprinting"
---

<p>mft – translate Metafont or MetaPost code to TeX for prettyprinting</p> <h2>SYNOPSIS</h2>
<pre><code>mft [options]
    source_file[.mf|.mp]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mft</b> program creates a TeX file from a Metafont or MetaPost program. It takes appropriate care of typographic details like page layout and the use of indentation, italics, boldface, etc., as illustrated in the book <i>Computer Modern Typefaces</i> by Donald Knuth.</p>
<p>Special conventions in Metafont and MetaPost comments allow you to control things that would not otherwise come out right; section 1 of the <b>mft</b> source program and the mft section in the Web2C manual explain these rules.</p>
<p>The <b>mft</b> program uses an optional change file (which works just as the change files to <b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1) and <b><a href="/docs/linux/man/1-weave/">weave</a></b>(1) do) and one or several style files (which are prepended to everything). If no style file is specified, the style file <b>plain.mft</b> for Metafont, or <b>mplain.mft</b> for MetaPost, is used. These files are specified via the options below.</p>
<p>The <i>source_file</i>, as well as any change and style files, are searched for using the MFINPUTS (for Metafont) or MPINPUTS (for MetaPost) and MFTINPUTS environment variables if you have set them, or else the corresponding system defaults.</p>
<p>The output TeX file name is formed by using <b>.tex</b> in place of the extension of <i>source_file</i>.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-change=</b><i>change_file</i><b>[.ch]</b></dt> 
<dd>Apply the change file <i>change_file</i> to <i>mf_file</i>.</dd> 
<dt><b>-metapost</b></dt> 
<dd>Consider <i>source_file</i> to be a MetaPost source file; this is the default if <i>mf_file</i> has the extension <b>.mp</b>.</dd> 
<dt><b>-style=</b><i>style_file</i><b>[.mft]</b></dt> 
<dd>Use the style file <i>style_file</i> instead of <b>plain.mft</b> or <b>mplain.mft</b>; this option can be given more than once.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>FILES</h2>
<dl> 
<dt><i>mftmac.tex, mptmac.tex</i></dt> 
<dd>TeX macros used by the output from <b>mft</b> for Metafont and MetaPost input, respectively.</dd> 
<dt><i>plain.mft</i>, <i>mplain.mft</i></dt> 
<dd>Default style files.</dd> 
<dt><i>cmbase.mft</i></dt> 
<dd>Style file for Computer Modern.</dd> 
<dt><i>e.mft</i></dt> 
<dd>Style file for Knuth's Volume E: Computer Modern Typefaces.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1), <b><a href="/docs/linux/man/1-weave/">weave</a></b>(1). <br/> Donald E. Knuth, <i>Computer Modern Typefaces</i> (Volume E of <i>Computers &amp; Typesetting</i>). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p>
<p>Package page on CTAN: https://ctan.org/pkg/mft <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#mft-invocation <br/> Typeset source code, including the typesetting controls: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote and still maintains the program. He ported it to Unix with the help of Pierre MacKay and the Unix port of <b>weave</b> by Howard Trickey and Pavel Curtis.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
