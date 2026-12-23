---

title: "ttf2pk(1)"
name: "ttf2pk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2pk/"
description: "ttf2pk – convert a TrueType font into TeX's PK format"
---

<p>ttf2pk – convert a TrueType font into TeX's PK format</p> <h2>SYNOPSIS</h2>
<pre><code>ttf2pk [-q] [-n] font-name resolution
  
  ttf2pk -t [-q] font-name
  
  ttf2pk --version | --help</code></pre><h2>DESCRIPTION</h2>
<p>This program converts a TrueType font into a PK file; the created font can then be used with TeX or LaTeX.</p>
<p>CJKV (Chinese/Japanese/Korean/old Vietnamese) subfonts as created by <b>ttf2tfm</b> are also supported.</p>
<p><b>ttf2pk</b> always assumes 10 points (10pt) as the design size for the written TeX font.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>This optional switch makes <b>ttf2pk</b> quiet. It suppresses any informational output except warning and error messages.</dd> 
<dt><b>-n</b></dt> 
<dd>Use only `.pk' as the extension instead of `.&lt;<i>resolution</i>&gt;pk'.</dd> 
<dt><b>-t</b></dt> 
<dd>Test for the existence of <i>font-name</i>. Returns 0 on success and prints out the corresponding line of a map file (default: ttfonts.map), provided the <b>-q</b> switch isn't set.</dd> 
<dt><i>font-name</i></dt> 
<dd>The TeX name of the font. <b>ttf2pk</b> looks this name up in a map file (see below) for further information how to process the font.</dd> 
<dt><i>resolution</i></dt> 
<dd>The resolution, given in dots per inch. Currently the horizontal resolution is equal to the vertical resolution. The design size is always assumed to be 10 points (10pt).</dd> 
<dt><b>--version</b></dt> 
<dd>Shows the current version of <b>ttf2pk</b> and the used file search library (e.g. <b>kpathsea</b>).</dd> 
<dt><b>--help</b></dt> 
<dd>Shows usage information.</dd>
</dl>
<p>Environment variables for file searching are described in the manual page of <b>ttf2tfm</b>.</p> <h2>THE CONFIGURATION FILE</h2>
<p><b>ttf2pk</b> uses a small configuration file called ttf2pk.cfg; in each line it contains a keyword with its value, separated by whitespace. Comment lines can start with any of the following characters: `*', `#', `;', and `%'. Leading whitespace is ignored.</p>
<p>Currently, only one keyword, `map', is recognized in this file; it takes a map file name as a parameter. If no extension is given to the map file name, .map is appended. No whitespace is allowed in the map file name. The `map' keyword can be given more than once to specify multiple map files; if the map file name is prepended by a plus sign, it is added to the list of map files to be used. Example:</p>
<p> <br/> map foo <br/> map +bar</p>
<p>This makes <b>ttf2pk</b> to first read foo.map, then bar.map.</p>
<p>If the configuration file is not found, <b>ttf2pk</b> tries to use ttfonts.map instead.</p> <h2>MAP FILES</h2>
<p>Parameters specified to <b>ttf2tfm</b> are preserved for <b>ttf2pk</b> in map files—<b>ttf2tfm</b> writes out to standard output, as the last line, a proper entry for a map file.</p>
<p>As an example, a call to</p>
<p> <br/> ttf2tfm arial -p T1.enc -s 0.25 -P 1 -E 0 arials</p>
<p>will produce the following line:</p>
<p> <br/> arials arial Slant=0.25 Pid=1 Eid=0 Encoding=T1.enc</p>
<p>See <b><a href="/docs/linux/man/1-ttf2tfm/">ttf2tfm</a></b>(1) and <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1) of the <b>dvips</b> package for a detailed description of encoding files.</p>
<p>Here a table listing the various <b>ttf2tfm</b> parameters and the corresponding entries in a map file:</p>
<p> <br/> -s	Slant <br/> -e	Extend <br/> -p	Encoding <br/> -f	Fontindex <br/> -P	Pid <br/> -E	Eid <br/> -n	PS=Yes <br/> -N	PS=Only <br/> -R	Replacement <br/> -x	Rotate=Yes <br/> -y	Y-Offset</p>
<p>Single replacement glyph names given to <b>ttf2tfm</b> with `<b>-r</b><i> old-glyphname new-glyphname</i>' are directly specified with `<i>old-glyphname</i>=<i>new-glyphname</i>'. They will be ignored if in subfont mode or if no encoding file is given.</p>
<p>One additional parameter in a map file is unique to <b>ttf2pk</b>: `Hinting', which can take the values `On' or `Off'. Some fonts (e.g., the CJK part of cyberbit.ttf) are rendered incorrectly if hinting is activated. Default is `On' (you can also use `Yes', `No', `1', and `0').</p>
<p>For a description of subfonts (i.e., entries of the form `<i>&lt;namestem&gt;</i>@<i>&lt;sfd-filename&gt;</i>@') please refer to <b><a href="/docs/linux/man/1-ttf2tfm/">ttf2tfm</a></b>(1).</p>
<p>The format of a map file is simple. Each line defines a font; first comes the TeX font name, then its TrueType font file name, followed by the parameters in any order. Case is significant (even for parameter names); the parameters are separated from its values by an equal sign, with whitespace possibly surrounding it. <b>ttf2pk</b> reads in all map files line by line in the order given in the configuration file, continuing until the TeX font specified on the command line is found, otherwise the programs exits with error code 2. Thus you can use any character invalid in a TeX font name to start a comment line.</p>
<p>You can use `\' as the final character of a line to indicate that the input is continued on the next line. The backslash and the following newline character will be removed.</p>
<p><b>ttf2pk</b> will abort if it can't find or read the TeX font metrics file of the given TeX font name.</p> <h2>RETURN VALUE</h2>
<p>If the call was successful, 0 will be returned. In case of error, the return value is 1. Finally, if the font can't be found in the map files, 2 is returned. This simplifies the inclusion of <b>ttf2pk</b> into scripts like <b>mktexpk</b> for automatic font generation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ttf2tfm/">ttf2tfm</a></b>(1), <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1)</p> <h2>AVAILABILITY</h2>
<p><b>ttf2pk</b> is part of the FreeType 1 package, a high quality TrueType rendering library.</p> <h2>AUTHORS</h2>
<p>Werner LEMBERG &lt;wl@gnu.org&gt; <br/> Frédéric LOYER &lt;loyer@ensta.fr&gt;</p>
