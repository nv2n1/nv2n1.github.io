---

title: "mftrace(1)"
name: "mftrace"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mftrace/"
description: "mftrace – convert METAFONT format fonts into Type1 outline fonts"
---

<p>mftrace – convert METAFONT format fonts into Type1 outline fonts</p> <h2>SYNOPSIS</h2>
<pre><code>mftrace [options] fontname</code></pre><h2>DESCRIPTION</h2>
<p><b>mftrace</b> is a program that can convert a METAFONT font into a Type1 font. It is simply called with the name of the font (without a `.mf' suffix) and produces a Type1 font file called either <i>fontname</i>.pfa or <i>fontname</i>.pfb depending on the command line options. With the help of <b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1) it can produce other font formats too.</p>
<p>For tracing the bitmap, <b>mftrace</b> either uses <b><a href="/docs/linux/man/1-potrace/">potrace</a></b>(1) or <b><a href="/docs/linux/man/1-autotrace/">autotrace</a></b>(1) (the former preferred) if available; this can be overridden with the <b>--autotrace</b> and <b>--potrace</b> command line options.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep all output in directory `mftrace.dir'.</dd> 
<dt><b>--magnification=</b><i>MAG</i></dt> 
<dd>The magnification to use for the PFA file. The default is 1000. The larger the magnification, the more precise the PFA file will be. However, if the magnification is too large METAFONT can crash with overflow errors.</dd>
<dd>Sadly, many MF fonts contain resolution checks</dd><dd>if dots_per_inch * design_size &gt; 1500:</dd>
<dd>This check is susceptible to overflow errors. Such code should be reported as a bug, and changed to</dd><dd>if dots_per_inch &gt; (1500 / design_size):</dd></dl> <dl> 
<dt><b>--formats=</b><i>FMT1</i><b>,</b><i>FMT2</i><b>,</b><i>...</i></dt> 
<dd>Specify which formats to generate (default is pfa). Choices are: `afm', `pfa', `pfb', `ttf', `svg'. Note that <b>fontforge</b> must be installed to generate any format except `pfa' or `pfb'. For generating `afm' you need either <b>fontforge</b> or <b>ghostscript</b>.</dd> 
<dt><b>--simplify</b></dt> 
<dd>This passes the created Type1 font to <b>fontforge</b> to simplify and autohint it.</dd> 
<dt><b>--gffile=</b><i>FILE</i></dt> 
<dd>Use generic font file <i>FILE</i> instead of running Metafont. (GF is the default output format of Metafont.)</dd> 
<dt><b>-I</b> <b><i>DIR</i></b>, <b>--include=</b><i>DIR</i></dt> 
<dd>Add <i>DIR</i> to the current path for searching files.</dd> 
<dt><b>--glyphs=</b><i>LIST</i></dt> 
<dd>Process only these glyphs. <i>LIST</i> is a comma separated list of decimal numbers or ranges, for example `1-10,50,55,90-100'.</dd> 
<dt><b>--tfmfile=</b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> for the TFM file. (The default is to use <i>fontname</i>.tfm).</dd> 
<dt><b>-e</b> <b><i>ENC</i></b>, <b>--encoding=<i>ENC</i></b></dt> 
<dd>Use encoding file <i>ENC</i>. Encoding files used by <b>mftrace</b> are basically in the GhostScript/dvips format, but you may use a special <b>.notavail</b> glyph name in order to tell mftrace not to process a specific glyph. If this option is not specified, <b>mftrace</b> tries to determine the encoding file automatically, from the encoding specified in the TFM file, the default being `tex256.enc'.</dd> 
<dt><b>--keep-trying</b></dt> 
<dd>Try to continue if external programs called by mftrace fail. If METAFONT crashes with overflow errors, but nevertheless outputs a GF file, try to process its output as is (useful for some buggy fonts, see above). If <b>potrace</b> or <b>autotrace</b> fail to trace a specific character, first try it with a less smoothed curve, and if that fails, skip the character. By default, <b>mftrace</b> leaves a file `trace-bug-<i>font</i>-<i>char</i>.pbm' and stops the process with a request to file a bugreport.</dd> 
<dt><b>--dos-kpath</b></dt> 
<dd>Try to use MikTeX's version of <b>kpsewhich</b>.</dd> 
<dt><b>--potrace</b></dt> 
<dd>Use <b>potrace</b> for tracing bitmaps. The default is to use <b>potrace</b> if it is found, otherwise to use <b>autotrace</b>.</dd> 
<dt><b>--autotrace</b></dt> 
<dd>Use <b>autotrace</b> for tracing bitmaps.</dd> 
<dt><b>--no-afm</b></dt> 
<dd>Don't read the AFM file to find font information.</dd> 
<dt><b>--noround</b></dt> 
<dd>Do not round coordinates of control points to integer values (use with <b>--grid</b>). Disabled by default.</dd> 
<dt><b>--grid=</b><i>GRID</i></dt> 
<dd>Set reciprocal grid size in em units multiplied by ratio magnification/1000. For example, `<b>--grid 10 --magnification 1000</b>' rounds coordinates of control points to 1/10th of the em unit. Useful simultaneously with the <b>--noround</b> option. Default <i>GRID</i> value is 1, i.e., round to integer. This option is only used with <b>potrace</b>.</dd> 
<dt><b>-D,--define=</b><i>SYMBOL=VALUE</i></dt> 
<dd>Set the font info <i>SYMBOL</i> to the given <i>VALUE</i>. For example, <b>-DFamilyName=Foo</b> sets the font family name to <i>Foo</i>. <b>mftrace</b> tries to fill in sensible default values for the `FontName', `FamilyName', `FullName' and `Weight' fields.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-w, --warranty</b></dt> 
<dd>Show warranty and copyright.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>You may redistribute copies of mftrace under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page is copyright © 2005,2006,2007 Julian Gilbey and is distributed under the GNU General Public License too.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b><a href="/docs/linux/man/1-autotrace/">autotrace</a></b>(1), <b><a href="/docs/linux/man/1-potrace/">potrace</a></b>(1), <b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>mftrace</b> was written by Han-Wen Nienhuys &lt;hanwen@xs4all.nl&gt;. This manual page was originally written by Julian Gilbey &lt;jdg@debian.org&gt; and has been revised by Werner Lemberg &lt;wl@gnu.org&gt;.</p>
