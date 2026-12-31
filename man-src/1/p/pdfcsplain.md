---

title: "pdfcsplain(1)"
name: "pdfcsplain"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfcsplain/"
description: "pdftex, pdfetex – PDF output from TeX"
---

<p>pdftex, pdfetex – PDF output from TeX</p> <h2>SYNOPSIS</h2>
<pre><code>pdftex [options] [&amp;format] [ file [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>Run the pdfTeX typesetter on <i>file</i>[.tex], usually creating <i>file.pdf</i>. If the file argument has no extension, &quot;.tex&quot; will be appended to it. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>pdfTeX is a descendant of TeX that can create pdf files directly as well as dvi files (determined by the value of the \pdfoutput primitive parameter). It includes the <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1) extensions, and adds many more extensions of its own. In dvi mode, pdfTeX can be used as an upward-compatible replacement for the TeX engine.</p>
<p>The typical use of pdfTeX is with pregenerated TeX formats (<i>.fmt</i> files), usually with pdf output enabled. For example, the <b>pdftex</b> command uses the plain TeX format, and the <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) command uses the LaTeX format. As described in <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1), the e-TeX extensions are enabled when building the <i>.fmt</i> file.</p>
<p><b>Image formats supported</b></p>
<p>In pdf mode, pdfTeX can natively handle the <i>pdf</i>, <i>jpg</i>, <i>jbig2</i>, and <i>png</i> graphics formats. It cannot include PostScript or Encapsulated PostScript (eps) graphics files; you can convert them to pdf using, for example, <b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1). The PostScript files output by <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1), which are highly restricted in their use of PostScript, can be handled directly using the <i>supp-pdf.tex</i> macros, or converted to pdf with <b><a href="/docs/linux/man/1-mptopdf/">mptopdf</a></b>(1).</p>
<p><b>Program variants</b></p>
<p>Starting with version 1.40 (around 2007), pdfTeX incorporated the e-TeX extensions, and the <b>pdfetex</b> and <b>etex</b> executables became symlinks to the <b>pdftex</b> binary. The <b>etex</b> executable generates dvi files by default; <b>pdfetex</b> has the same behavior as <b>pdftex</b>.</p>
<p><b>Both engine and driver</b></p>
<p>When generating pdf output, pdfTeX must have all necessary font and device information and thus is acting like a device driver with dvi output, similar to, say, <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). Therefore there are various primitives to specify the device information, such as the height, width, resolution, and so forth. Also, pdfTeX reads glyph information for the fonts used, e.g., from Type 1 or PK bitmap files. pdfTeX also supports TrueType fonts, but it's necessary to define an encoding before using them (see references). OpenType fonts are not supported.</p> <h2>OPTIONS</h2>
<p>For the common TeX command-line options and handling, see <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). The following pdfTeX-specific options are also supported:</p>
<dl> 
<dt><b>-draftmode</b></dt> 
<dd>Enabled \pdfdraftmode, in which pdfTeX doesn't write a pdf and doesn't read any included images, thus speeding up execution.</dd> 
<dt><b>-etex</b></dt> 
<dd>Enable the e-TeX extensions. This option is only effective in combination with <b>-ini</b>. It is typically enabled implicitly, with a leading &quot;*&quot; on the format initialization file, as described in <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1).</dd> 
<dt><b>-output-format</b><i> format</i></dt> 
<dd>Set the output format mode; <i>format</i> must be either ``pdf'' or ``dvi''.</dd> 
<dt><b>-synctex</b><i> number</i></dt> 
<dd>generate SyncTeX data for previewers according to bits of <i>number</i>. See <b><a href="/docs/linux/man/1-synctex/">synctex</a></b>(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). Also, this environment variable is specific to pdfTeX:</p>
<dl> 
<dt><b>TEXMF_DEBUG_PNG_COPY</b></dt> 
<dd>If set to &quot;1&quot;, pdfTeX reports various attributes of each png image, including whether the image is copied. This is useful when a document uses numerous png images, since reencoding (instead of copying) can take considerable time. See the Graphics chapter in the pdfTeX manual for more information.</dd>
</dl>
<p>Also, these environment variables are considered for all engines except original TeX:</p>
<dl> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>If set, its value, taken to be in epoch-seconds, will be used for the timestamps in the PDF output, such as the CreationDate and ModDate keys. This is useful for making reproducible builds.</dd> 
<dt><b>FORCE_SOURCE_DATE</b></dt> 
<dd>If set to the value &quot;1&quot;, the time-related TeX primitives (<i>\year</i>, <i>\month</i>, <i>\day</i>, <i>\time</i>) are also initialized from the value of SOURCE_DATE_EPOCH. This is not recommended if there is any viable alternative. <br/> pdfTeX also has several primitives to support reproducible builds; see the manual.</dd>
</dl> <h2>FILES</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). Also:</p>
<dl> 
<dt><i>$TEXMFMAIN/tex/plain/config/etex.ini</i></dt> 
<dd>The driver file that builds the plain format files for pdfTeX, <i>pdftex.fmt</i> and <i>pdfetex.fmt</i>, in TeX Live.</dd> 
<dt><i>$TEXMFMAIN/tex/plain/config/pdftexmagfix.tex</i></dt> 
<dd>Make \magnification work as expected under pdfTeX. Included in the format files.</dd> 
<dt><i>$TEXMFMAIN/tex/generic/tex-ini-files/pdftexconfig.tex</i></dt> 
<dd>Define shared pdf settings, such as the default pdf version, the pdf height and width, etc.</dd> 
<dt><i>$TEXMF[SYS]CONFIG/tex/generic/tex-ini-files/pdftexconfig.tex</i></dt> 
<dd>The installation-specific version of the above (in TeX Live), since the default paper size is defined by the installation.</dd> 
<dt><i>$TEXMF[SYS]VAR/fonts/map/pdftex/updmap/pdftex.map</i></dt> 
<dd>Mapping of tfm files to Type 1 fonts; generally maintained automatically in TeX Live.</dd>
</dl> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1), <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1), <b><a href="/docs/linux/man/1-mptopdf/">mptopdf</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>Micro-typographic extensions to the TeX typesetting system, by Hàn The Thành (thesis describing the major new typesetting feature in pdfTeX): https://tug.org/TUGboat/tb21-4/ <br/> A closer look at TrueType fonts and pdfTeX, by Hàn The Thành (on using TrueType fonts with TeX): https://tug.org/TUGboat/tb30-1/tb94thanh.pdf <br/> pdfTeX home page: https://www.pdftex.org <br/> Package page on CTAN: https://ctan.org/pkg/pdftex <br/> pdfTeX manual: https://mirror.ctan.org/systems/doc/pdftex/manual/pdftex-a.pdf <br/> Web2c manual: https://tug.org/web2c <br/> Kpathsea manual: https://tug.org/kpathsea <br/> Sources for the TeX-world literate programs, as pdf: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>TeX was created by Donald E. Knuth. The primary author of the pdfTeX enhancements is Hàn The Thành, with major contributions from Petr Sojka, Jiri Zlatuska, and Peter Breitenlohner (e-TeX).</p>
<p>Public discussion list for pdfTeX-specific issues: https://lists.tug.org/pdftex <br/> Public discussion list for TeX Live: https://lists.tug.org/tex-live <br/> Public discussion list for all things TeX (and LaTeX): https://lists.tug.org/texhax</p>
