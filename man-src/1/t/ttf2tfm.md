---

title: "ttf2tfm(1)"
name: "ttf2tfm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2tfm/"
description: "ttf2tfm – build TeX metric files from a TrueType font"
---

<p>ttf2tfm – build TeX metric files from a TrueType font</p> <h2>SYNOPSIS</h2>
<pre><code>ttf2tfm
  
  ttffile[.ttf|.ttc]
    [-c caps-height-factor]
    [-e extension-factor]
    [-E encoding-id] [-f font-index]
    [-l] [-L ligature-file[.sfd]] [-n]
    [-N] [-O] [-p inencfile[.enc]]
    [-P platform-id] [-q]
    [-r old-glyphname new-glyphname]
    [-R replacement-file[.rpl]]
    [-s slant-factor]
    [-t outencfile[.enc]]
    [-T inoutencfile[.enc]] [-u]
    [-v vplfile[.vpl]]
    [-V scvplfile[.vpl]] [-w] [-x]
    [-y vertical-shift-factor]
    [tfmfile[.tfm]]
  
  
  ttf2tfm --version | --help</code></pre><h2>DESCRIPTION</h2>
<p>This program extracts the metric and kerning information of a TrueType font and converts it into metric files usable by TeX (quite similar to <b>afm2tfm</b> which is part of the <b>dvips</b> package; please consult its info files for more details on the various parameters (especially encoding files).</p>
<p>Since a TrueType font often contains more than 256 glyphs, some means are necessary to map a subset of the TrueType glyphs onto a TeX font. To do this, two mapping tables are needed: the first (called `input' or `raw' encoding) maps the TrueType font to a raw TeX font (this mapping table is used by both <b>ttf2tfm</b> and <b>ttf2pk</b>), and the second (called `output' or `virtual' encoding) maps the raw TeX font to another (virtual) TeX font, providing all kerning and ligature information needed by TeX.</p>
<p>This two stage mapping has the advantage that one raw font can be accessed with various LaTeX encodings (e.g. T1 and OT1) via the virtual font mechanism, and just one PK file is necessary.</p>
<p>For CJKV (Chinese/Japanese/Korean/old Vietnamese) fonts, a different mechanism is provided (see <b>SUBFONT DEFINITION FILES</b> below).</p> <h2>PARAMETERS</h2>
<p>Most of the command line switch names are the same as in <b>afm2tfm</b> for convenience. One or more space characters between an option and its value is mandatory; options can't be concatenated. For historical reasons, the first parameter can <i>not</i> be a switch but must be the font name.</p>
<dl> 
<dt><b>-c</b><i> caps-height-factor</i></dt> 
<dd>The height of small caps made with the <b>-V</b> switch. Default value of this real number is 0.8 times the height of uppercase glyphs.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-e</b><i> extension-factor</i></dt> 
<dd>The extension factor to stretch the characters horizontally. Default value of this real number is 1.0; if less than 1.0, you get a condensed font.</dd> 
<dt><b>-E</b><i> encoding-id</i></dt> 
<dd>The TrueType encoding ID. Default value of this non-negative integer is 1.</dd>
<dd>Will be ignored if <b>-N</b> is used.</dd></dl>
<dl> 
<dt><b>-f</b><i> font-index</i></dt> 
<dd>The font index in a TrueType Collection. Default is the first font (index 0). [TrueType collections are usually found in some CJK fonts; e.g. the first font index specifies glyphs and metrics for horizontal writing, and the second font index does the same for vertical writing. TrueType collections usually have the extension `.ttc'.]</dd>
<dd>Will be ignored for ordinary TrueType fonts.</dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>Create ligatures in subfonts between first and second bytes of all the original character codes. Example: Character code 0xABCD maps to character position 123 in subfont 45. Then a ligature in subfont 45 between position 0xAB and 0xCD pointing to character 123 will be produced. The fonts of the Korean HLaTeX package use this feature. Note that this option generates correct ligatures only for TrueType fonts where the input cmap is identical to the output encoding. In case of HLaTeX, TTFs must have platform ID 3 and encoding ID 5.</dd>
<dd>Will be ignored if not in subfont mode.</dd></dl>
<dl> 
<dt><b>-L</b><i> ligature-file</i></dt> 
<dd>Same as <b>-l</b>, but character codes for ligatures are specified in <i>ligature-file</i>. For example, `-L KS-HLaTeX' generates correct ligatures for the Korean HLaTeX package regardless of the platform and encoding ID of the used TrueType font (the file KS-HLaTeX.sfd is part of the ttf2pk package).</dd>
<dd>Ligature files have the same format and extension as SFD files. This option will be ignored if not in subfont mode.</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Use PS names (of glyphs) of the TrueType font. Only glyphs with a valid entry in the selected cmap are used.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-N</b></dt> 
<dd>Use only PS names of the TrueType font. No cmap is used, thus the switches <b>-E</b> and <b>-P</b> have no effect, causing a warning message.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-O</b></dt> 
<dd>Use octal values for all character codes in the VPL file rather than names; this is useful for symbol or CJK fonts where character names such as `A' are meaningless.</dd> 
<dt><b>-p</b><i> inencfile</i></dt> 
<dd>The input encoding file name for the TTF→raw TeX mapping. This parameter has to be specified in a map file (default: ttfonts.map) recorded in ttf2pk.cfg for successive <b>ttf2pk</b> calls.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-P</b><i> platform-id</i></dt> 
<dd>The TrueType platform ID. Default value of this non-negative integer is 3.</dd>
<dd>Will be ignored if <b>-N</b> is used.</dd></dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>Make <b>ttf2tfm</b> quiet. It suppresses any informational output except warning and error messages. For CJK fonts, the output can get quite large if you don't specify this switch.</dd> 
<dt><b>-r</b><i> old-glyphname new-glyphname</i></dt> 
<dd>Replaces <i>old-glyphname</i> with <i>new-glyphname</i>. This switch is useful if you want to give an unnamed glyph (i.e., a glyph which can be represented with `.gXXX' or `.cXXX' only) a name or if you want to rename an already existing glyph name. You can't use the `.gXXX' or `.cXXX' glyph name constructs for <i>new-glyphname</i>; multiple occurrences of <b>-r</b> are possible.</dd>
<dd>If in subfont mode or if no encoding file is specified, this switch is ignored.</dd></dl>
<dl> 
<dt><b>-R</b><i> replacement-file</i></dt> 
<dd>Use this switch if you have many replacement pairs; they can be collected in a file which should have `.rpl' as extension. The syntax used in such replacement files is simple: Each non-empty line must contain a pair `<i>old-glyphname new-glyphname</i>' separated by whitespace (without the quotation marks). A percent sign starts a line comment; you can continue a line on the next line with a backslash as the last character.</dd>
<dd>If in subfont mode or if no encoding file is specified, this switch is ignored.</dd></dl>
<dl> 
<dt><b>-s</b><i> slant-factor</i></dt> 
<dd>The obliqueness factor to slant the font, usually much smaller than 1. Default of this real number is 0.0; if the value is larger than zero, the characters slope to the right, otherwise to the left.</dd> 
<dt><b>-t</b><i> outencfile</i></dt> 
<dd>The output encoding file name for the virtual font(s). Only characters in the raw TeX font are used.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-T</b><i> inoutencfile</i></dt> 
<dd>This is equivalent to `<b>-p</b> <i>inoutencfile</i> <b>-t</b> <i>inoutencfile</i>'.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-u</b></dt> 
<dd>Use only those characters specified in the output encoding, and no others. By default, <b>ttf2tfm</b> tries to include all characters in the virtual font, even those not present in the encoding for the virtual font (it puts them into otherwise-unused positions, rather arbitrarily).</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-v</b><i> vplfile</i></dt> 
<dd>Output a VPL file in addition to the TFM file. If no output encoding file is specified, <b>ttf2tfm</b> uses a default font encoding (cmtt10). <b>Note:</b> Be careful to use different names for the virtual font and the raw font!</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-V</b><i> scvplfile</i></dt> 
<dd>Same as <b>-v</b>, but the virtual font generated is a pseudo small caps font obtained by scaling uppercase letters by 0.8 (resp. the value specified with <b>-c</b>) to typeset lowercase. This font handles accented letters and retains proper kerning.</dd>
<dd>Will be ignored in subfont mode.</dd></dl>
<dl> 
<dt><b>-w</b></dt> 
<dd>Generate PostScript encoding vectors containing glyph indices, primarily used to embed TrueType fonts in pdfTeX. <b>ttf2tfm</b> takes the TFM names and replaces the suffix with .enc; that is, for files foo01.tfm, foo02.tfm, ... it creates foo01.enc, foo02.enc, ... at the same place.</dd>
<dd>Will be ignored if not in subfont mode.</dd></dl>
<dl> 
<dt><b>-x</b></dt> 
<dd>Rotate all glyphs by 90 degrees counter-clockwise. If no <b>-y</b> parameter is given, the rotated glyphs are shifted down vertically by 0.25em.</dd>
<dd>Will be ignored if not in subfont mode.</dd></dl>
<dl> 
<dt><b>-y</b><i> vertical-shift-factor</i></dt> 
<dd>Shift down rotated glyphs by the given amount (the unit is <i>em</i>).</dd>
<dd>Ignored if not in subfont mode or glyphs are not rotated.</dd></dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Shows the current version of <b>ttf2tfm</b> and the used file search library (e.g. <b>kpathsea</b>).</dd> 
<dt><b>--help</b></dt> 
<dd>Shows usage information.</dd>
</dl>
<p>If no TFM file name is given, the name of the TTF file is used, including the full path and replacing the extension with `.tfm'.</p> <h2>CMAPS</h2>
<p>Contrary to Type 1 PostScript fonts (but similar to the new CID PostScript font format), most TrueType fonts have more than one native mapping table, also called `cmap', which maps the (internal) TTF glyph indices to the (external) TTF character codes. Common examples are a mapping table to Unicode encoded character positions, and the standard Macintosh mapping.</p>
<p>To specify a TrueType mapping table, use the options <b>-P</b> and <b>-E</b>. With <b>-P</b> you specify the platform ID; defined values are:</p>

<table> <tr style="border-bottom-style: solid;"> <td><i>platform</i></td> <td><i>platform ID (pid)</i></td> </tr> <tr> <td>Apple Unicode</td> <td>0</td> </tr> <tr> <td>Macintosh</td> <td>1</td> </tr> <tr> <td>ISO </td> <td>2</td> </tr> <tr> <td>Microsoft</td> <td>3</td> </tr>
</table>
<p>The encoding ID depends on the platform. For pid=0, we ignore the <b>-E</b> parameter (setting it to zero) since the mapping table is always Unicode version 2.0. For pid=1, the following table lists the defined values:</p>

<p>platform ID = 1</p>
<table> <tr style="border-bottom-style: solid;"> <td><i>script</i></td> <td><i>encoding ID (eid)</i></td> </tr> <tr> <td>Roman </td> <td>0</td> </tr> <tr> <td>Japanese</td> <td>1</td> </tr> <tr> <td>Chinese </td> <td>2</td> </tr> <tr> <td>Korean </td> <td>3</td> </tr> <tr> <td>Arabic </td> <td>4</td> </tr> <tr> <td>Hebrew </td> <td>5</td> </tr> <tr> <td>Greek </td> <td>6</td> </tr> <tr> <td>Russian </td> <td>7</td> </tr> <tr> <td>Roman Symbol</td> <td>8</td> </tr> <tr> <td>Devanagari</td> <td>9</td> </tr> <tr> <td>Gurmukhi</td> <td>10</td> </tr> <tr> <td>Gujarati</td> <td>11</td> </tr> <tr> <td>Oriya </td> <td>12</td> </tr> <tr> <td>Bengali </td> <td>13</td> </tr> <tr> <td>Tamil </td> <td>14</td> </tr> <tr> <td>Telugu </td> <td>15</td> </tr> <tr> <td>Kannada </td> <td>16</td> </tr> <tr> <td>Malayalam</td> <td>17</td> </tr> <tr> <td>Sinhalese</td> <td>18</td> </tr> <tr> <td>Burmese </td> <td>19</td> </tr> <tr> <td>Khmer </td> <td>20</td> </tr> <tr> <td>Thai </td> <td>21</td> </tr> <tr> <td>Laotian </td> <td>22</td> </tr> <tr> <td>Georgian</td> <td>23</td> </tr> <tr> <td>Armenian</td> <td>24</td> </tr> <tr> <td>Maldivian</td> <td>25</td> </tr> <tr> <td>Tibetan </td> <td>26</td> </tr> <tr> <td>Mongolian</td> <td>27</td> </tr> <tr> <td>Geez </td> <td>28</td> </tr> <tr> <td>Slavic </td> <td>29</td> </tr> <tr> <td>Vietnamese</td> <td>30</td> </tr> <tr> <td>Sindhi </td> <td>31</td> </tr> <tr> <td>Uninterpreted</td> <td>32</td> </tr>
</table>
<p>Here are the ISO encoding IDs:</p>

<p>platform ID = 2</p>
<table> <tr> <td><i>encoding</i></td> <td><i>encoding ID (eid)</i></td> </tr> <tr> <td>ASCII </td> <td>0</td> </tr> <tr> <td>ISO 10646</td> <td>1</td> </tr> <tr> <td>ISO 8859-1</td> <td>2</td> </tr>
</table>
<p>And finally, the Microsoft encoding IDs:</p>

<p>platform ID = 3</p>
<table> <tr> <td><i>encoding</i></td> <td><i>encoding ID (eid)</i></td> </tr> <tr> <td>Symbol </td> <td>0</td> </tr> <tr> <td>Unicode 2.0 </td> <td>1</td> </tr> <tr> <td>Shift JIS </td> <td>2</td> </tr> <tr> <td>GB 2312 (1980) </td> <td>3</td> </tr> <tr> <td>Big 5 </td> <td>4</td> </tr> <tr> <td>KS X 1001 (Wansung)</td> <td>5</td> </tr> <tr> <td>KS X 1001 (Johab)</td> <td>6</td> </tr> <tr> <td>UCS-4 </td> <td>10</td> </tr>
</table>
<p>The program will abort if you specify an invalid platform/encoding ID pair. It will then show the possible pid/eid pairs. Please note that most fonts have at most two or three cmaps, usually corresponding to the pid/eid pairs (1,0), (3,0), or (3,1) in case of Latin based fonts. Valid Microsoft fonts should have a (3,1) mapping table, but some fonts exist (mostly Asian fonts) which have a (3,1) cmap not encoded in Unicode. The reason for this strange behavior is the fact that some old MS Windows versions will reject fonts having a non-(3,1) cmap (since all non-Unicode Microsoft encoding IDs are for Asian MS Windows versions).</p>
<p>The <b>-P</b> and <b>-E</b> options of <b>ttf2tfm</b> must be equally specified for <b>ttf2pk</b>; the corresponding parameters in a map file are `Pid' and `Eid', respectively.</p>
<p>The default pid/eid pair is (3,1).</p>
<p>Similarly, an <b>-f</b> option must be specified as `Fontindex' parameter in a map file.</p>
<p>If you use the <b>-N</b> switch, all cmaps are ignored, using only the PostScript names in the TrueType font. The corresponding option in a map file is `PS=Only'. If you use the <b>-n</b> switch, the default glyph names built into <b>ttf2tfm</b> are replaced with the PS glyph names found in the font. In many cases this is not what you want because the glyph names in the font are often incorrect or non-standard. The corresponding option in a map file is `PS=Yes'.</p>
<p>Single replacement glyph names specified with <b>-r</b> must be given directly as `<i>old-glyphname new-glyphname</i>' in a map file; <b>-R</b> is equivalent to the `Replacement' option.</p> <h2>INPUT AND OUTPUT ENCODINGS</h2>
<p>You must specify the encoding vectors from the TrueType font to the raw TeX font and from the raw TeX font to the virtual TeX font exactly as with <b>afm2tfm</b>, but you have more possibilities to address the character codes. [With `encoding vector' a mapping table with 256 entries in form of a PostScript vector is meant; see the file T1-WGL4.enc of this package for an example.] With <b>afm2tfm</b>, you must access each glyph with its Adobe glyph name, e.g. `/quotedsingle' or `/Acircumflex'. This has been extended with <b>ttf2tfm</b>; now you can (and sometimes must) access the code points and/or glyphs directly, using the following syntax for specifying the character position in decimal, octal, or hexadecimal notation: `/.c<i>&lt;decimal-number&gt;</i>', `/.c0<i>&lt;octal-number&gt;</i>', or `/.c0x<i>&lt;hexadecimal-number&gt;</i>'. Examples: `/.c72', `/.c0646', `/.c0x48'. To access a glyph index directly, use the character `g' instead of `c' in the just introduced notation. Example: `/.g0x32'. [Note: The `.cXXX' notation makes no sense if <b>-N</b> is used.]</p>
<p>For pid/eid pairs (1,0) and (3,1), both <b>ttf2tfm</b> and <b>ttf2pk</b> recognize built-in default Adobe glyph names; the former follows the names given in Appendix E of the book `Inside Macintosh', volume 6, the latter uses the names given in the TrueType Specification (WGL4, a Unicode subset). Note that Adobe names for a given glyph are often not unique and do sometimes differ, e.g., many PS fonts have the glyph `mu', whereas this glyph is called `mu1' in the WGL4 character set to distinguish it from the real Greek letter mu. Be also aware that OpenType (i.e. TrueType 2.0) fonts use an updated WGL4 table; we use the data from the latest published TrueType specification (1.66). You can find those mapping tables in the source code file ttfenc.c.</p>
<p>On the other hand, the switches <b>-n</b> and <b>-N</b> makes <b>ttf2tfm</b> read in and use the PostScript names in the TrueType font itself (stored in the `post' table) instead of the default Adobe glyph names.</p>
<p>Use the <b>-r</b> switch to remap single glyph names and <b>-R</b> to specify a file containing replacement glyph name pairs.</p>
<p>If you don't select an input encoding, the first 256 glyphs of the TrueType font with a valid entry in the selected cmap will be mapped to the TeX raw font (without the <b>-q</b> option, <b>ttf2tfm</b> prints this mapping table to standard output), followed by all glyphs not yet addressed in the selected cmap. However, some code points for the (1,0) pid/eid pair are omitted since they do not represent glyphs useful for TeX: 0x00 (null), 0x08 (backspace), 0x09 (horizontal tabulation), 0x0d (carriage return), and 0x1d (group separator). The `invalid character' with glyph index 0 will be omitted too.</p>
<p>If you select the <b>-N</b> switch, the first 256 glyphs of the TrueType font with a valid PostScript name will be used in case no input encoding is specified. Again, some glyphs are omitted: `.notdef', `.null', and `nonmarkingreturn'.</p>
<p>If you don't select an output encoding, <b>ttf2tfm</b> uses the same mapping table as <b>afm2tfm</b> would use (you can find it in the source code file texenc.c); it corresponds to TeX typewriter text. Unused positions (either caused by empty code points in the mapping table or missing glyphs in the TrueType font) will be filled (rather arbitrarily) with characters present in the input encoding but not specified in the output encoding (without the <b>-q</b> option <b>ttf2tfm</b> prints the final output encoding to standard output). Use the <b>-u</b> option if you want only glyphs in the virtual font which are defined in the output encoding file, and nothing more.</p>
<p>One feature missing in <b>afm2tfm</b> has been added which is needed by LaTeX's T1 encoding: <b>ttf2tfm</b> will construct the glyph `Germandbls' (by simply concatenating two `S' glyphs) even for normal fonts if possible. It appears in the glyph list as the last item, marked with an asterisk. Since this isn't a real glyph it will be available only in the virtual font.</p>
<p>For both input and output encoding, an empty code position is represented by the glyph name `/.notdef'.</p>
<p>In encoding files, you can use `\' as the final character of a line to indicate that the input is continued on the next line. The backslash and the following newline character will be removed.</p> <h2>SUBFONT DEFINITION FILES</h2>
<p>CJKV (Chinese/Japanese/Korean/old Vietnamese) fonts usually contain several thousand glyphs; to use them with TeX it is necessary to split such large fonts into subfonts. Subfont definition files (usually having the extension `.sfd') are a simple means to do this smoothly.</p>
<p>A subfont file name usually consists of a prefix, a subfont infix, and a postfix (which is empty in most cases), e.g.</p>
<p> <br/> ntukai23 → prefix: ntukai, infix: 23, postfix: (empty)</p>
<p>Here the syntax of a line in an SFD file, describing one subfont: <br/>
</p>
<dl> 
<dt><i>&lt;whitespace&gt; &lt;infix&gt; &lt;whitespace&gt; &lt;ranges&gt; &lt;whitespace&gt;</i></dt> 
 
<dt><i>&lt;infix&gt;</i> :=</dt> 
<dd>anything except whitespace. It is best to use only alphanumerical characters.</dd> 
<dt><i>&lt;whitespace&gt;</i> :=</dt> 
<dd>space, formfeed, carriage return, horizontal and vertical tabs -- no newline characters.</dd> 
<dt><i>&lt;ranges&gt;</i> :=</dt> 
<dd><i>&lt;ranges&gt; &lt;whitespace&gt; &lt;codepoint&gt;</i> | <br/> <i>&lt;ranges&gt; &lt;whitespace&gt; &lt;range&gt;</i> | <br/> <i>&lt;ranges&gt; &lt;whitespace&gt; &lt;offset&gt; &lt;whitespace&gt; &lt;range&gt;</i></dd> 
<dt><i>&lt;codepoint&gt;</i> :=</dt> 
<dd><i>&lt;number&gt;</i></dd> 
<dt><i>&lt;range&gt;</i> :=</dt> 
<dd><i>&lt;number&gt;</i> `_'<i> &lt;number&gt;</i></dd> 
<dt><i>&lt;offset&gt;</i> :=</dt> 
<dd><i>&lt;number&gt;</i> `:'</dd> 
<dt><i>&lt;number&gt;</i> :=</dt> 
<dd>hexadecimal (prefix `0x'), decimal, or octal (prefix `0')</dd>
</dl>
<p>A line can be continued on the next line with a backslash ending the line. The ranges must not overlap; offsets have to be in the range 0-255.</p>
<p>Example:</p>
<p> <br/> The line</p>
<p> <br/> 03 10: 0x2349 0x2345_0x2347</p>
<p> <br/> assigns to the code positions 10, 11, 12, and 13 of the subfont having the infix `03' the character codes 0x2349, 0x2345, 0x2346, and 0x2347 respectively.</p>
<p>The SFD files in the distribution are customized for the CJK package for LaTeX.</p>
<p>You have to embed the SFD file name into the TFM font name (at the place where the infix will appear) surrounded by two `@' signs, on the command line resp. a map file; both <b>ttf2tfm</b> and <b>ttf2pk</b> switch then to subfont mode.</p>
<p>It is possible to use more than a single SFD file by separating them with commata and no whitespace; for a given subfont, the first file is scanned for an entry, then the next file, and so on. Later entries override entries found earlier (possibly only partially). For example, the first SFD file sets up range 0x10-0xA0, and the next one modifies entries 0x12 and 0x25. As can be easily seen, this algorithm allows for adding and replacing, but not for removing entries.</p>
<p>Subfont mode disables the options <b>-n</b>, <b>-N</b>, <b>-p</b>, <b>-r</b>, <b>-R</b>, <b>-t</b>, <b>-T</b>, <b>-u</b>, <b>-v</b>, <b>-V</b> and <b>-w</b> for <b>ttf2tfm</b>; similarly, no `Encoding' or `Replacement' parameter is allowed in a map file. Single replacement glyph names are ignored too.</p>
<p><b>ttf2tfm</b> will create all subfont TFM files specified in the SFD files (provided the subfont contains glyphs) in one run.</p>
<p>Example:</p>
<p> <br/> The call</p>
<p> <br/> ttf2tfm ntukai.ttf ntukai@Big5,Big5-supp@</p>
<p> <br/> will use Big5.sfd and Big5-supp.sfd, producing <i>all</i> subfont files ntukai01.tfm, ntukai02.tfm, etc.</p> <h2>RETURN VALUE</h2>
<p>ttf2tfm returns 0 on success and 1 on error; warning and error messages are written to standard error.</p> <h2>SOME NOTES ON FILE SEARCHING</h2>
<p>Both <b>ttf2pk</b> and <b>ttf2tfm</b> use either the <b>kpathsea</b>, <b>emtexdir</b>, or <b>MiKTeX</b> library for searching files (<b>emtexdir</b> will work only on operating systems which have an MS-DOSish background, i.e. MS-DOS, OS/2, Windows; <b>MikTeX</b> is specific to MS Windows).</p>
<p>As a last resort, both programs can be compiled without a search library; the searched files must be then in the current directory or specified with a path. Default extensions will be appended also (with the exception that only `.ttf' is appended and not `.ttc').</p> <h3>kpathsea</h3>
<p>The actual version of kpathsea is displayed on screen if you call either <b>ttf2pk</b> or <b>ttf2tfm</b> with the <b>--version</b> command line switch.</p>
<p>Here is a table of the file type and the corresponding <b>kpathsea</b> variables. TTF2PKINPUTS and TTF2TFMINPUTS are program specific environment variables introduced in <b>kpathsea</b> version 3.2:</p>
 <table> <tr> <td>.ttf and .ttc</td> <td>TTFONTS</td> </tr> <tr> <td>ttf2pk.cfg </td> <td>TTF2PKINPUTS</td> </tr> <tr> <td>.map </td> <td>TTF2PKINPUTS</td> </tr> <tr> <td>.enc </td> <td>TTF2PKINPUTS, TTF2TFMINPUTS</td> </tr> <tr> <td>.rpl </td> <td>TTF2PKINPUTS, TTF2TFMINPUTS</td> </tr> <tr> <td>.tfm </td> <td>TFMFONTS</td> </tr> <tr> <td>.sfd </td> <td>TTF2PKINPUTS, TTF2TFMINPUTS</td> </tr>
</table> 
<p>Please consult the info files of <b>kpathsea</b> for details on these variables.</p>
<p>You should set the TEXMFCNF variable to the directory where your texmf.cnf configuration file resides.</p>
<p>Here is the proper command to find out to which value a <b>kpathsea</b> variable is set (we use TTFONTS as an example). This is especially useful if a variable isn't set in texmf.cnf or in the environment, thus pointing to the default value which is hard-coded into the <b>kpathsea</b> library.</p>

<p>kpsewhich -progname=ttf2tfm -expand-var='$TTFONTS'</p>
<p>We select the program name also since it is possible to specify variables which are searched only for a certain program -- in our example it would be TTFONTS.ttf2tfm.</p>
<p>A similar but not identical method is to say</p>
<p> <br/> kpsewhich -progname=ttf2tfm -show-path='truetype fonts'</p>
<p>[A full list of format types can be obtained by saying `kpsewhich --help' on the command line prompt.] This is exactly how <b>ttf2tfm</b> (and <b>ttf2pk</b>) searches for files; the disadvantage is that all variables are expanded which can cause very long strings.</p> <h3>emtexdir</h3>
<p>Here the list of suffixes and their related environment variables to be set in autoexec.bat (resp. in config.sys for OS/2):</p>
 <table> <tr> <td>.ttf and .ttc</td> <td>TTFONTS</td> </tr> <tr> <td>ttf2pk.cfg</td> <td>TTFCFG</td> </tr> <tr> <td>.map </td> <td>TTFCFG</td> </tr> <tr> <td>.enc </td> <td>TTFCFG</td> </tr> <tr> <td>.rpl </td> <td>TTFCFG</td> </tr> <tr> <td>.tfm </td> <td>TEXTFM</td> </tr> <tr> <td>.sfd </td> <td>TTFCFG</td> </tr>
</table> <p>If one of the variables isn't set, a warning message is emitted. The current directory will always be searched. As usual, one exclamation mark appended to a directory path causes subdirectories one level deep to be searched, two exclamation marks cause all subdirectories to be searched. Example:</p>
<p> <br/> TTFONTS=c:\fonts\truetype!!;d:\myfonts\truetype!</p>
<p>Constructions like `c:\fonts!!\truetype' aren't possible.</p> <h3>MiKTeX</h3>
<p>Both <b>ttf2tfm</b> and <b>ttf2pk</b> have been fully integrated into <b>MiKTeX</b>. Please refer to the documentation of <b>MiKTeX</b> for more details on file searching.</p> <h2>PROBLEMS</h2>
<p>Many <b>vptovf</b> implementations allow only 100 bytes for the TFM header (the limit is 1024 in the TFM file format itself): 8 bytes for checksum and design size, 40 bytes for the family name, 20 bytes for the encoding, and 4 bytes for a face byte. There remain only 28 bytes for some additional information which is used by <b>ttf2tfm</b> for an identification string (which is essentially a copy of the command line), and this limit is always exceeded.</p>
<p>The optimal solution is to increase the value of <i>max_header_bytes</i> in the file vptovf.web (and probably pltotf.web too) to, say, 400 and recompile <b>vptovf</b> (and <b>pltotf</b>). Otherwise you'll get some (harmless) error messages like</p>
<p> <br/> This HEADER index is too big for my present table size</p>
<p>which can be safely ignored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ttf2pk/">ttf2pk</a></b>(1), <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1), <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1), <br/> the info pages for <b>dvips</b> and <b>kpathsea</b></p> <h2>AVAILABILITY</h2>
<p><b>ttf2tfm</b> is part of the FreeType 1 package, a high quality TrueType rendering library.</p> <h2>AUTHORS</h2>
<p>Werner LEMBERG &lt;wl@gnu.org&gt; <br/> Frédéric LOYER &lt;loyer@ensta.fr&gt;</p>
