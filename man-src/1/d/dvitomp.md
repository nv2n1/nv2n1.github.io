---

title: "dvitomp(1)"
name: "dvitomp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvitomp/"
description: "dvitomp – convert a TeX DVI file to a MetaPost mpx file"
---

<p>dvitomp – convert a TeX DVI file to a MetaPost mpx file</p> <h2>SYNOPSIS</h2>
<p>dvitomp [options] dvifile[.dvi] [mpxfile[.mpx]]</p><p>mpost --dvitomp dvifile[.dvi] [mpxfile[.mpx]]</p><h2>DESCRIPTION</h2>
<p><b>dvitomp</b> translates the given <i>dvifile</i> to a MetaPost <i>mpxfile</i>. The default <i>mpxfile</i> is the basename of <i>dvifile</i> extended with <b>.mpx</b>.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b><b>-kpathsea-debug</b></b><i> bitmask</i></dt> 
<dd>set path searching debugging flags according to <i>bitmask</i>.</dd> 
<dt><b><b>-progname</b></b><i> string</i></dt> 
<dd>set program name to <i>string</i>.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>SEE ALSO</h2>
<p><b>dvitomp</b> is an alias for MetaPost. See <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1).</p>
<p>Package page on CTAN: https://ctan.org/pkg/dvitomp</p>
<p>For questions and discussion, email metapost@tug.org. <br/> For detailed bug reports, email mp-implementors@tug.org.</p>
