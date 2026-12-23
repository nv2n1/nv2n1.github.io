---

title: "mkfontscale(1)"
name: "mkfontscale"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkfontscale/"
description: "mkfontscale – create an index of scalable font files for X"
---

<p>mkfontscale – create an index of scalable font files for X</p> <h2>SYNOPSIS</h2>
<pre><code>mkfontscale [ -b ] [ -s ] [ -o
    filename ] [ -x suffix ] [ -a encoding ]
    ... [ -f fuzz ] [ -l ] [ -e directory ] [
    -p prefix ] [ -r prefix ] [ -n
    prefix ] [ -u | -U ] [ -v ] [ -- ] [
    directory ] ...</code></pre><h2>DESCRIPTION</h2>
<p>For each directory argument, <i>mkfontscale</i> reads all of the scalable font files in the directory. For every font file found, an X11 font name (XLFD) is generated, and is written together with the file name to a file <b>fonts.scale</b> in the directory.</p>
<p>The resulting <b>fonts.scale</b> file should be checked and possibly manually edited before being used as input for the <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1) program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>read bitmap fonts. By default, bitmap fonts are ignored.</dd> 
<dt><b>-s</b></dt> 
<dd>ignore scalable fonts. By default, scalable fonts are read. If <b>-b</b> is set, this flag has the side effect of enabling the reading of <b>fonts.scale</b> files.</dd> 
<dt><b>-o</b><i> filename</i></dt> 
<dd>send program output to <i>filename</i>; default is <b>fonts.scale</b> if bitmap fonts are not being read, and <b>fonts.dir</b> if they are. If <i>filename</i> is relative, it is created in the directory being processed. If it is the special value <b>-</b>, output is written to standard output.</dd> 
<dt><b>-x</b><i> suffix</i></dt> 
<dd>exclude all files with the specified <i>suffix</i>.</dd> 
<dt><b>-a</b><i> encoding</i></dt> 
<dd>add <i>encoding</i> to the list of encodings searched for.</dd> 
<dt><b>-f</b><i> fuzz</i></dt> 
<dd>set the fraction of characters that may be missing in large encodings to <i>fuzz</i> percent. Defaults to 2%.</dd> 
<dt><b>-l</b></dt> 
<dd>Write <b>fonts.dir</b> files suitable for implementations that cannot re-encode legacy fonts (BDF and PCF). By default, it is assumed that the implementation can re-encode Unicode-encoded legacy fonts.</dd> 
<dt><b>-e</b></dt> 
<dd>specifies a directory with encoding files. Every such directory is scanned for encoding files, the list of which is then written to an &quot;encodings.dir&quot; file in every font directory.</dd> 
<dt><b>-p</b></dt> 
<dd>Specifies a prefix that is prepended to the encoding file path names when they are written to the &quot;encodings.dir&quot; file. The prefix is prepended literally: if a `/' is required between the prefix and the path names, it must be supplied explicitly as part of the prefix.</dd> 
<dt><b>-r</b></dt> 
<dd>Keep non-absolute encoding directories in their relative form when writing the &quot;encodings.dir&quot; file. The default is to convert relative encoding directories to absolute directories by prepending the current directory. The positioning of this options is significant, as this option only applies to subsequent <b>-e</b> options.</dd> 
<dt><b>-n</b></dt> 
<dd>do not scan for fonts, do not write font directory files. This option is useful when generating encoding directories only.</dd> 
<dt><b>-u, -U</b></dt> 
<dd>disable (<i>-u</i>) or enable (<i>-U</i>) indexing of ISO 10646:1 font encodings (default: enabled).</dd> 
<dt><b>-v</b></dt> 
<dd>print program version and exit.</dd> 
<dt><b>--</b></dt> 
<dd>end of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X(7), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a>(1), <a href="/docs/linux/man/1-ttmkfdir/">ttmkfdir</a>(1), xfs(1), <a href="/docs/linux/man/1-xset/">xset</a>(1)</p> <h2>NOTES</h2>
<p>The format of the <b>fonts.scale</b>, <b>fonts.dir</b> and <b>encodings.dir</b> files is documented in the <a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a>(1) manual page.</p>
<p><b>Mkfontscale</b> will overwrite any <b>fonts.scale</b> file even if it has been hand-edited.</p>
<p><b>mkfontscale -b -s -l</b> is equivalent to <b>mkfontdir</b>.</p> <h2>AUTHOR</h2>
<p>The version of <b>mkfontscale</b> included in this X.Org Foundation release was originally written by Juliusz Chroboczek &lt;jch@freedesktop.org&gt; for the XFree86 project. The functionality of this program was inspired by the <b>ttmkfdir</b> utility by Joerg Pommnitz.</p>
