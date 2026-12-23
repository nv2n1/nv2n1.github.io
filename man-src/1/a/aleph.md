---

title: "aleph(1)"
name: "aleph"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aleph/"
description: "aleph – extended TeX with Unicode and bidirectional typesetting support"
---

<p>aleph – extended TeX with Unicode and bidirectional typesetting support</p> <h2>SYNOPSIS</h2>
<pre><code>aleph [options] [&amp;format] [
    file [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>Run the Aleph typesetter on <i>file</i>, usually creating <i>file.dvi</i>. If the file argument has no extension, &quot;.tex&quot; will be appended to it. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>Aleph is no longer being actively developed; see LuaTeX for current activity with Unicode and TeX. Aleph is still maintained and distributed for the sake of supporting existing documents.</p>
<p>Aleph is essentially the extended TeX engine Omega, plus the <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1) extensions. Omega was developed starting in the 1990s to support Unicode and bidirectional typesetting. To support this, it implements &quot;Omega translation process&quot; files (<i>.otp</i>), which are compiled into &quot;Omega compiled process&quot; files (<i>.ocp</i>).</p>
<p>Omega, and hence Aleph, also has its own extended font formats, analogous to TeX's: Omega metric files (<i>.ofm</i>) and Omega virtual fonts (<i>.ovf</i>), along with their corresponding human-readable &quot;property list&quot; forms (<i>.opl</i> and <i>.ovp</i>).</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). The -enc, -mltex, -translate-file, and -8bit options are not present in Aleph. There are no Aleph-specific options.</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>$TEXMFMAIN/tex/plain/config/aleph.ini</i></dt> 
<dd>The driver file that builds the Aleph format file, <i>aleph.fmt</i>, in TeX Live.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1). <br/> <b><a href="/docs/linux/man/1-ofm2opl/">ofm2opl</a></b>(1), <b><a href="/docs/linux/man/1-opl2ofm/">opl2ofm</a></b>(1), <b><a href="/docs/linux/man/1-ovf2ovp/">ovf2ovp</a></b>(1), <b><a href="/docs/linux/man/1-ovp2ovf/">ovp2ovf</a></b>(1). <br/> <b><a href="/docs/linux/man/1-otangle/">otangle</a></b>(1), <b><a href="/docs/linux/man/1-odvicopy/">odvicopy</a></b>(1), <b><a href="/docs/linux/man/1-odvitype/">odvitype</a></b>(1).</p>
<p>Aleph package page on CTAN: https://ctan.org/pkg/aleph <br/> Omega package page on CTAN: https://ctan.org/pkg/omega</p>
<p>Clearly, this manual page is a bare minimum. Unfortunately, there is no comprehensive documentation on either Omega or Aleph.</p>
<p>The Web2c (https://tug.org/web2c) and Kpathsea (https://tug.org/kpathsea) manuals have brief mentions of the programs and file formats.</p>
<p>Perhaps most usefully, a number of articles were published in TUGboat on their development and usage, mostly by John Plaice and Yannis Haralambous: https://tug.org/TUGboat.</p>
<p>Other than that, use the source.</p> <h2>AUTHORS</h2>
<p>TeX was created by Donald E. Knuth. The primary authors of the Aleph enhancements are John Plaice and Yannis Haralambous, as they are the authors of Omega. The e-TeX extensions were primarily written by Peter Breitenlohner, and added to Aleph by Giuseppe Bilotta.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
