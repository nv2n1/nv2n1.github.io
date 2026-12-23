---

title: "gsftopk(1)"
name: "gsftopk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsftopk/"
description: "gsftopk – render a ghostscript font in TeX pk form"
---

<p>gsftopk – render a ghostscript font in TeX pk form</p> <h2>SYNOPSIS</h2>
<pre><code>gsftopk [-i path] [-q] [-t] [--debug=n]
    [--dosnames] [--interpreter=path] [--mapline=line]
    [--mapfile=file] [--quiet] [--test] [--help] [--version] font
    dpi</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>Name of the font to be created.</dd> 
<dt><i>dpi</i></dt> 
<dd>Desired resolution of the font to be created, in dots per inch. This may be a real number.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>gsftopk</b> is a program which calls up the ghostscript program <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to render a given font at a given resolution. It packs the resulting characters into the <b>pk</b> file format and writes them to a file whose name is formed from the font name and the resolution (rounded to the nearest integer). The font may be in any format acceptable to Ghostscript, including .<i>pfa</i>, .<i>pfb</i>, .<i>gsf</i>, and .<i>ttf</i> files.</p>
<p>This program should normally be called by a script, such as <b>mktexpk</b>, to create fonts on demand.</p>
<p><b>gsftopk</b> obtains the character widths from the .<i>tfm</i> file, which must exist in the standard search path. It also must be able to find the font in a map file (such as <b>psfonts.map</b>), formatted as in <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)), unless the <b>--mapline</b> option is used. The set of map files is given by the <b>--mapfile</b> option, or in the files <b>config.ps</b>, <b>$HOME/.dvipsrc</b>, and <b>config.gsftopk</b> (as would be used by <b>dvips -Pgsftopk</b>).</p>
<p>The following <b>pk</b> &quot;specials&quot; are added at the end of the output file, to provide an internal check on the contents of the file: &quot;<b>jobname=</b><i>font</i>&quot;, &quot;<b>mag=1</b>&quot;, &quot;<b>mode=modeless</b>&quot;, and &quot;<b>pixels_per_inch=</b><i>dpi</i>&quot;. This is in accordance with the TeX Directory Standard (TDS).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug=<i>n</i></b></dt> 
<dd>Set the <b>Kpathsea</b> debug flags according to the integer <i>n</i>.</dd> 
<dt><b>--dosnames</b></dt> 
<dd>Use a name of the form <i>font</i><b>.pk</b> instead of <i>font</i><b>.</b><i>dpi</i><b>pk.</b></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a brief help synopsis and exit.</dd> 
<dt><b>-i <i>path</i>, --interpreter=<i>path</i></b></dt> 
<dd>Use <i>path</i> as the Ghostscript interpreter.</dd> 
<dt><b>--mapfile=<i>file</i></b></dt> 
<dd>Use <i>file</i> to look for the map information for <i>font</i>. This should be the full name of the file (in other words, no path searching algorithms are applied).</dd> 
<dt><b>--mapline=<i>line</i></b></dt> 
<dd>Use <i>line</i> instead of looking for an entry in a map file. The first word of <i>line</i> must match <i>font</i>.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Operate quietly; i.e., without writing any messages to the standard output.</dd> 
<dt><b>-t, --test</b></dt> 
<dd>Test run: return zero status if the font can be found in the map file(s), and nonzero status if it cannot. If this option is specified, then the <i>dpi</i> argument is optional (since the font will not be generated).</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DVIPSRC</b></dt> 
<dd>Name of file to read instead of <b>$HOME/.dvipsrc</b>. This should be the full name of the file (in other words, no path searching algorithms are applied).</dd> 
<dt><b>GSFTOPKFONTS</b></dt> 
<dd>See <small><b>TFMFONTS.</b></small></dd> 
<dt><b>GSFTOPKHEADERS</b></dt> 
<dd>See <small><b>TEXPSHEADERS.</b></small></dd> 
<dt><b>PSHEADERS</b></dt> 
<dd>See <small><b>TEXPSHEADERS.</b></small></dd> 
<dt><b>TEXCONFIG</b></dt> 
<dd>Colon-separated list of paths to search for map files. An extra colon in the list will include the compiled-in default paths at that point. A double slash will enable recursive subdirectory searching at that point in the path.</dd> 
<dt><b>TFMFONTS</b></dt> 
<dd>Colon-separated list of paths to search for the .<i>tfm</i> file associated with the font. Double slashes and extra colons behave as with <small><b>TEXCONFIG.</b></small> This information may also be supplied by using the environment variables <small><b>TFMFONTS</b></small> or <small><b>GSFTOPKFONTS.</b></small> These environment variables are checked in the order <small><b>GSFTOPKFONTS,</b></small> <small><b>TFMFONTS,</b></small> <small><b>TFMFONTS;</b></small> the first one (if any) having a value is used.</dd> 
<dt><b>TEXPSHEADERS</b></dt> 
<dd>Colon-separated list of paths to search for the Ghostscript driver file <b>render.ps</b> and for any PostScript header or font files (.<i>enc</i>, .<i>pfa</i>, .<i>pfb</i>, .<i>gsf</i>, or .<i>ttf</i> files). Double slashes and extra colons behave as with <small><b>TEXCONFIG.</b></small> This information may also be supplied by using the environment variables <small><b>PSHEADERS</b></small> or <small><b>GSFTOPKHEADERS.</b></small> These environment variables are checked in the order <small><b>GSFTOPKHEADERS,</b></small> <small><b>TEXPSHEADERS,</b></small> <small><b>PSHEADERS;</b></small> the first one (if any) having a value is used.</dd> 
<dt><b>TFMFONTS</b></dt> 
<dd>See <small><b>TFMFONTS.</b></small></dd>
</dl> <h2>CONFIGURATION</h2>
<p>In order to determine the set of map files to be used and the path for finding PostScript files, <b>gsftopk</b> reads, in order, the files <b>config.ps</b>, <b>.dvipsrc</b>, and <b>config.gsftopk</b>. The files <b>config.ps</b> and <b>config.gsftopk</b> are searched for using the environment variable <small><b>TEXCONFIG,</b></small> the <b>Kpathsea</b> configuration file, or the compiled-in default paths. The file <b>.dvipsrc</b> is searched for in the user's home directory.</p>
<p>These files are in the same format as for <b>dvips</b> (as well as being in the same locations). The entries used by <b>gsftopk</b> are as follows.</p>
<dl> 
<dt>H <i>path</i></dt> 
<dd>Indicates that the Ghostscript driver file <b>render.ps</b> and the PostScript header and font files are to be searched for using <i>path</i>.</dd> 
<dt>p <i>file</i></dt> 
<dd>Indicates that the list of map files is to be erased and replaced by <i>file</i>.</dd> 
<dt>p +<i>file</i></dt> 
<dd>Indicates that <i>file</i> is to be added to the list of map files.</dd>
</dl>
<p>All other entries are ignored.</p>
<p>This is similar to the handling of these options when running <b>dvips -Pgsftopk</b>. For more details, see the <b>Kpathsea</b> manual.</p> <h2>BUGS</h2>
<p><b>gsftopk</b> sometimes has trouble with fonts with very complicated characters (such as the Seal of the University of California). This is because <b>gsftopk</b> uses the <b>charpath</b> operator to determine the bounding box of each character. If the character is too complicated, then old versions of Ghostscript fail, causing <b>gsftopk</b> to terminate with an error message</p>
<div><b>Call to gs stopped by signal 10</b></div>
<p>(The number may vary from system to system; it corresponds to a bus error or a segmentation fault.) The best way to fix this bug is to install a current version of ghostscript. As an alternative, <b>gsftopk</b> can be instructed to use the bounding box provided with the font (if one exists) instead of finding a bounding box for each character. To do this, include the string</p>
<div><b>/usefontbbox true def</b></div>
<p>in the font map file; <i>e.g.</i>,</p>
<div><b>ucseal &quot;/usefontbbox true def&quot;</b></div>
<p>This will not affect use of the font by <b>dvips</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-gftopk/">gftopk</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-xdvi/">xdvi</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Paul Vojta. This program was inspired by Karl Berry's <b>gsrenderfont</b>.</p> <h2>MODIFICATIONS</h2>
<p>Modified by Yves Arrouye to use Karl Berry's <b>Kpathsea</b> library.</p>
