---

title: "otftotfm(1)"
name: "otftotfm"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otftotfm/"
description: "otftotfm – create TeX font metrics from OpenType fonts"
---

<p>otftotfm – create TeX font metrics from OpenType fonts</p> <h2>SYNOPSIS</h2>
<pre><code>otftotfm [-a] [options] fontfile [texname]</code></pre><h2>DESCRIPTION</h2>
<p><b>Otftotfm</b> creates the font metric and encoding files required to use an OpenType font with TeX. You supply an OpenType &quot;.otf&quot; or &quot;.ttf&quot; font file, a base &quot;.enc&quot; encoding, and a TeX name &quot;<i>texname</i>&quot; for the resulting font, and say which OpenType features should be turned on. Then <b>otftotfm</b> generates and installs the corresponding TeX-related metric files (&quot;.tfm&quot; TeX font metrics, &quot;.vf&quot; virtual fonts, and &quot;.enc&quot; encoding files). It works on both PostScript-flavored and TrueType-flavored OpenType fonts, although TrueType-flavor support will only work easily with pdftex.</p>
<p>The easiest way to use <b>otftotfm</b> is with the <b>-a</b> option; see Automatic Mode below. Without <b>-a</b>, <b>otftotfm</b> writes all its output files to the current directory.</p>
<p>After running &quot;<b>otftotfm</b> <i>fontfile</i> <i>texname</i>&quot; and installing the results (manually or with <b>-a</b>), you can use the OpenType font in plain TeX with a command like this:</p>

<pre>    \font\myfont=<i>texname</i> at 10pt
    {\myfont This text uses the OpenType font.}</pre>
<p>LaTeX users will generally make a &quot;.fd&quot; input file so that commands like &quot;\renewcommand{\rmdefault}{TeXName}&quot; work correctly. See the EXAMPLE section for more; check the DIAGNOSTICS and FREQUENTLY ASKED QUESTIONS sections if you have trouble.</p> <h3>OpenType Features</h3>
<p>OpenType fonts support optional <i>features</i> that change their appearance. Use the <b>-f</b> option to turn on selected features. For example, &quot;<b>-f</b>smcp&quot; replaces lower-case letters with the corresponding small capitals, in fonts that support this.</p>
<p>You'll generally provide at least the &quot;<b>-f</b>kern&quot; and &quot;<b>-f</b>liga&quot; options, which activate pair kerns and f-ligatures. Other interesting features include &quot;<b>-f</b>cpsp&quot;, for capital spacing; &quot;<b>-f</b>dlig&quot;, for optional ligatures; &quot;<b>-f</b>lnum&quot;, &quot;<b>-f</b>onum&quot;, &quot;<b>-f</b>pnum&quot;, and &quot;<b>-f</b>tnum&quot;, to control digit glyphs; &quot;<b>-f</b>smcp&quot;, for small capitals; &quot;<b>-f</b>swsh&quot;, for swash variants; and &quot;<b>-f</b>cswh&quot;, for contextual swash. See the FEATURE DIRECTORY section below for more. The <b><a href="/docs/linux/man/1-otfinfo/">otfinfo</a></b>(1) program will report which features a font supports; run &quot;<b>otfinfo</b> <b>-f</b> <i>fontfile</i>&quot;.</p>
<p>Feature options can also apply a feature to a subset of characters in the font. For example, &quot;<b>--lf</b> smcp&quot; <i>only</i> replaces letters with small capitals, whereas &quot;<b>-f</b>smcp&quot; might additionally replace digits and punctuation marks with small-capital versions.</p> <h3>Automatic Mode</h3>
<p>Automatic mode, triggered by the <b>-a</b>/<b>--automatic</b> option, installs font metrics and encoding files where TeX can find them, and additionally installs a Type 1 font and mapping for <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). This requires a TeX installation that follows the TeX Directory Structure standard (http://www.tug.org/tds/), such as most Unix TeX installations.</p>
<p>Automatic mode should run seamlessly out of the box. <b>Otftotfm</b> will install metrics files, encodings, map files, and Type 1 fonts into <i>$HOME/.texmf-var</i> or any other writable TEXMF directory, and run <b><a href="/docs/linux/man/1-updmap/">updmap</a></b>(1) to update the global lists of installed fonts. (On older teTeX installations, you may first need to copy the system's <i>updmap.cfg</i> file to <i>$HOME/texmf/web2c</i> and run <b><a href="/docs/linux/man/1-mktexlsr/">mktexlsr</a></b>(1). On newer TeXLive installations, you may need to set the TEXMFVAR environment variable.) You can then run &quot;<b>otftotfm</b> <b>-a</b> <i>fontfile</i> <i>texname</i>&quot; and immediately refer to the font in TeX using the <i>texname</i> you supplied. Again, you will have to write &quot;.fd&quot; files and/or typescripts to make the font conveniently accessible from LaTeX or ConTeXt. See the DIAGNOSTICS section if you have problems with these instructions.</p>
<p>In automatic mode, <b>otftotfm</b> searches your $TEXMFVAR or $TEXMF path for a writable directory, then installs files under that directory tree as follows:</p>
<table> <tr> <td><b>File type</b></td> <td><b>Directory</b></td> <td><b>Filename</b></td> </tr> <tr> <td>TFM</td> <td>TEXMF/fonts/tfm/<i>vendor</i>/<i>typeface</i>/</td> <td><i>texname</i>[--base].tfm</td> </tr> <tr> <td>VF</td> <td>TEXMF/fonts/vf/<i>vendor</i>/<i>typeface</i>/</td> <td><i>texname</i>.vf</td> </tr> <tr> <td>PL</td> <td>TEXMF/fonts/pl/<i>vendor</i>/<i>typeface</i>/</td> <td><i>texname</i>[--base].pl</td> </tr> <tr> <td>VPL</td> <td>TEXMF/fonts/vpl/<i>vendor</i>/<i>typeface</i>/</td> <td><i>texname</i>.vpl</td> </tr> <tr> <td>encoding</td> <td>TEXMF/fonts/enc/dvips/<i>vendor</i>/</td> <td>a_<i>signature</i>.enc</td> </tr> <tr> <td></td> <td>or TEXMF/dvips/<i>vendor</i>/</td> </tr> <tr> <td>font map</td> <td>TEXMF/fonts/map/dvips/<i>vendor</i>/</td> <td><i>vendor</i>.map</td> </tr> <tr> <td></td> <td>or TEXMF/dvips/<i>vendor</i>/</td> </tr>
</table>
<p>&quot;TEXMF&quot; stands for the writable TEXMF directory. <i>Texname</i> is the font name supplied as <b>otftotfm</b>'s second argument. The <i>vendor</i> and <i>typeface</i> strings are required by TDS; they default to &quot;lcdftools&quot; and the font's family name, respectively, but see the <b>--vendor</b> and <b>--typeface</b> options. <i>Signature</i> is an opaque 6-character encoding signature.</p>
<p><b>Otftotfm</b> also installs a font file suitable for printing. PostScript-flavored OpenType fonts are translated to Type 1 format and installed as PFB fonts. TrueType-flavored fonts are normally installed as is, since pdftex and pdflatex can read TrueType directly; but if you provide the <b>--type42</b> option, <b>otftotfm</b> will translate TrueType fonts to Type 42 format, which dvips understands. <b>Otftotfm</b> does not overwrite existing font files.</p>
<p>The installation paths are as follows, where <i>PSname</i> is the font's PostScript name.</p>
<table> <tr> <td>PFB</td> <td>TEXMF/fonts/type1/<i>vendor</i>/<i>typeface</i>/</td> <td><i>PSname</i>.pfb</td> </tr> <tr> <td>TrueType</td> <td>TEXMF/fonts/truetype/<i>vendor</i>/<i>typeface</i>/</td> <td><i>fontfile</i></td> </tr> <tr> <td>Type 42</td> <td>TEXMF/fonts/type42/<i>vendor</i>/<i>typeface</i>/</td> <td><i>PSname</i>.t42</td> </tr>
</table>
<p>You can override these directories with environment variables and options as follows. Options take precedence over environment variables.</p>
<table> <tr> <td><b>File type</b></td> <td><b>Environment variable</b></td> <td><b>Option</b></td> </tr> <tr> <td>TFM</td> <td>TFMDESTDIR</td> <td>--tfm-directory</td> </tr> <tr> <td>VF</td> <td>VFDESTDIR</td> <td>--vf-directory</td> </tr> <tr> <td>PL</td> <td>PLDESTDIR</td> <td>--pl-directory</td> </tr> <tr> <td>VPL</td> <td>VPLDESTDIR</td> <td>--vpl-directory</td> </tr> <tr> <td>encoding</td> <td>ENCODINGDESTDIR</td> <td>--encoding-directory</td> </tr> <tr> <td>PFB</td> <td>T1DESTDIR</td> <td>--type1-directory</td> </tr> <tr> <td>TrueType</td> <td>TRUETYPEDESTDIR</td> <td>--truetype-directory</td> </tr> <tr> <td>Type 42</td> <td>T42DESTDIR</td> <td>--type42-directory</td> </tr> <tr> <td>font map</td> <td>-</td> <td>--map-file</td> </tr>
</table>
<p><b>Otftotfm</b> will update the <i>TEXMF/ls-R</i> file when installing files under TEXMF. It will also run the <b><a href="/docs/linux/man/1-updmap/">updmap</a></b>(1) program after changing a map file, unless the <b>--no-updmap</b> option was supplied. However, if an executable file called <i>TEXMF/dvips/updmap</i> exists, this file is executed (from the <i>TEXMF/dvips</i> directory) rather than the global <b>updmap</b>. This is so you can write a fast, customized version of <b>updmap</b> if desired.</p> <h2>EXAMPLE</h2>
<p>This section uses MinionPro to show one way to install OpenType fonts for LaTeX. We begin with six fonts: &quot;MinionPro-Regular.otf&quot;, &quot;MinionPro-It.otf&quot;, &quot;MinionPro-Semibold.otf&quot;, &quot;MinionPro-SemiboldIt.otf&quot;, &quot;MinionPro-Bold.otf&quot;, and &quot;MinionPro-BoldIt.otf&quot;.</p>
<p>Our first task is to decide how to encode the fonts. The &quot;encoding scheme&quot; is used by TeX to decide how to typeset accents and symbols like &quot;$&quot;. The &quot;LY1&quot; encoding scheme has reasonable accent support and is a good choice for many OpenType fonts. LY1 corresponds to the &quot;texnansx.enc&quot; encoding file, so we will supply <b>otftotfm</b> with the &quot;<b>-e</b> texnansx&quot; option.</p> <p>Expert note: Strictly speaking, LY1 corresponds to the &quot;texnansi.enc&quot; encoding file. Since the &quot;texnansx.enc&quot; version omits duplicate characters, it has more room for font-specific glyphs and is generally a better choice; but if you plan to type characters like &quot;ae&quot; directly into your editor, rather than using TeX commands like \ae, you should use &quot;texnansi.enc&quot;.</p> <p>Next, we decide on a naming scheme for the font metric files. Let's use the OpenType font names as a base. (There's generally no need to follow the six-character &quot;Karl Berry&quot; naming scheme.) Just in case we come back later and add a different encoding scheme, we'll prepend &quot;LY1--&quot; to each name.</p>
<p>We're now ready to run <b>otftotfm</b> for the first set of fonts. Note the &quot;<b>-f</b>kern <b>-f</b>liga&quot; options, which access pair kerns and the default &quot;f&quot; ligatures.</p>

<pre>    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Regular.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-Regular
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-It.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-It
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Semibold.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-Semibold
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-SemiboldIt.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-SemiboldIt
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Bold.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-Bold
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-BoldIt.otf \
            <b>-f</b>kern <b>-f</b>liga LY1--MinionPro-BoldIt</pre>
<p>The small-caps fonts are generated with an additional &quot;<b>-f</b>smcp&quot; option. We append &quot;--fsmcp&quot; to the font metric names as well, differentiating them from the regular fonts. Although MinionPro's italic fonts support small-caps, the LaTeX font selection scheme can't access them easily, so we've left them off.</p>

<pre>    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Regular.otf \
            <b>-f</b>kern <b>-f</b>liga <b>-f</b>smcp LY1--MinionPro-Regular--fsmcp
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Semibold.otf \
            <b>-f</b>kern <b>-f</b>liga <b>-f</b>smcp LY1--MinionPro-Semibold--fsmcp
    <b>otftotfm</b> <b>-a</b> <b>-e</b> texnansx MinionPro-Bold.otf \
            <b>-f</b>kern <b>-f</b>liga <b>-f</b>smcp LY1--MinionPro-Bold--fsmcp</pre>
<p>To get old-style numerals, just add the &quot;<b>-f</b>onum&quot; option to each invocation -- and, to reduce confusion, append &quot;--fonum&quot; to the font metric names.</p>
<p>At this point, all our font metric files are installed, and it's finally time to create the &quot;.fd&quot; file. (The &quot;.fd&quot; format is documented in <i>The LaTeX Companion</i>.) Let's call the LaTeX font family &quot;MinionPro&quot;. Then the &quot;.fd&quot; file is &quot;LY1MinionPro.fd&quot;, and it contains:</p>

<pre>    \DeclareFontFamily{LY1}{MinionPro}{}
    \DeclareFontShape{LY1}{MinionPro}{m}{n}%
            { &lt;-&gt; LY1--MinionPro-Regular }{}
    \DeclareFontShape{LY1}{MinionPro}{m}{it}{ &lt;-&gt; LY1--MinionPro-It }{}
    \DeclareFontShape{LY1}{MinionPro}{m}{sc}%
            { &lt;-&gt; LY1--MinionPro-Regular--fsmcp }{}
    \DeclareFontShape{LY1}{MinionPro}{sb}{n}%
            { &lt;-&gt; LY1--MinionPro-Semibold }{}
    \DeclareFontShape{LY1}{MinionPro}{sb}{it}%
            { &lt;-&gt; LY1--MinionPro-SemiboldIt }{}
    \DeclareFontShape{LY1}{MinionPro}{sb}{sc}%
            { &lt;-&gt; LY1--MinionPro-Semibold--fsmcp }{}
    \DeclareFontShape{LY1}{MinionPro}{b}{n}{ &lt;-&gt; LY1--MinionPro-Bold }{}
    \DeclareFontShape{LY1}{MinionPro}{b}{it}%
            { &lt;-&gt; LY1--MinionPro-BoldIt }{}
    \DeclareFontShape{LY1}{MinionPro}{b}{sc}%
            { &lt;-&gt; LY1--MinionPro-Bold--fsmcp }{}
    \DeclareFontShape{LY1}{MinionPro}{bx}{n}%
            { &lt;-&gt; ssub * MinionPro/b/n }{}
    \DeclareFontShape{LY1}{MinionPro}{bx}{it}%
            { &lt;-&gt; ssub * MinionPro/b/it }{}
    \DeclareFontShape{LY1}{MinionPro}{bx}{sc}%
            { &lt;-&gt; ssub * MinionPro/b/sc }{}</pre>
<p>We're now ready to use MinionPro in LaTeX, with lines like this in the document preamble:</p>

<pre>    \usepackage[LY1]{fontenc}
    \renewcommand{\rmdefault}{MinionPro}
    \renewcommand{\bfdefault}{b}</pre>
<p>Of course, we're free at any time to add more MinionPro variants with <b>otftotfm</b>; they'll become accessible to LaTeX as soon as we edit the &quot;MinionPro.fd&quot; file.</p> <h2>OPTIONS</h2>
<p>With long options, you need type only as many characters as will make the option unique.</p> <h3>Font Feature and Transformation Options</h3>
<dl> 
<dt><b>-s</b><i> script[.<i>lang</i>], </i><b>--script=</b><i>script[.<i>lang</i>]</i></dt> 
<dd>Apply features suitable to the script system <i>script</i> and language system <i>lang</i>. Scripts and language systems are two-to-four-letter names assigned by Microsoft and Adobe. Examples include &quot;latn&quot; (Latin script), &quot;grek&quot; (Greek script), and &quot;yi.YIC&quot; (Yi script with classic characters). If <i>lang</i> is not specified, <b>otftotfm</b> will use the default language system for that script. You can give this option multiple times. Run &quot;<b>otfinfo</b> -s <i>font</i>&quot; to see the list of scripts and languages a font supports. Defaults to &quot;latn&quot;.  </dd> 
<dt><b>-f</b><i> feature, </i><b>--feature=</b><i>feature</i></dt> 
<dd>Activate the feature named <i>feature</i>. Features are four-letter names assigned by Microsoft and Adobe; they are meant to correspond to font behaviors, such as kerning or small-capitals. Examples include &quot;liga&quot; (default ligatures), &quot;dlig&quot; (discretionary ligatures), &quot;kern&quot; (kerning), and &quot;c2sc&quot; (replacing capitals with small capitals). Give this option multiple times to apply multiple features. Run &quot;<b>otfinfo</b> -f [--script option] <i>font</i>&quot; to see the list of features a font supports for a specified script. Defaults to any features required by the selected scripts.  </dd> 
<dt><b>--lf</b><i> feature, </i><b>--letter-feature=</b><i>feature</i></dt> 
<dd>Activate the feature named <i>feature</i>, but only for letters. For instance, the &quot;-f smcp&quot; option will apply the small-caps feature to all characters in the encoding; this may result in changes to punctuation and numbers as well as letters. The &quot;--lf smcp&quot; option will apply the small-caps feature only to letters, meaning characters with the &quot;Letter&quot; Unicode property.  </dd> 
<dt><b>--subs-filter</b><i> pattern</i></dt> 
 
<dt><b>--include-subs</b><i> pattern</i></dt> 
 
<dt><b>--exclude-subs</b><i> pattern</i></dt> 
 
<dt><b>--clear-subs</b></dt> 
<dd>Limit the characters that <b>otftotfm</b> will substitute. Substitution is allowed on an input character if it matches at least one of the <b>--include</b> patterns, and none of the <b>--exclude</b> patterns. Each pattern applies to all following features, except that the <b>--clear</b> option clears any accumulated patterns. The <b>--subs-filter</b><i> pattern</i> option acts like <b>--clear-subs</b> followed by <b>--include-subs</b><i> pattern. </i> For pattern syntax, see GLYPH PATTERNS, below. <p>In the command line below, the '&lt;Number&gt;' pattern will force the &quot;onum&quot; feature to substitute only numbers (and not, for example, punctuation). The &quot;salt&quot; feature can still substitute any character.</p> <pre>    <b>otftotfm</b> <b>-f</b>salt <b>--include-subs</b>=&quot;&lt;Number&gt;&quot; <b>-f</b>onum ...</pre>  </dd> 
<dt><b>-E</b><i> fac, </i><b>--extend=</b><i>fac</i></dt> 
<dd>Widen, or extend, the font by a factor of <i>fac</i>. Like <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1)'s <b>-e</b> option.  </dd> 
<dt><b>-S</b><i> amt, </i><b>--slant=</b><i>amt</i></dt> 
<dd>Oblique, or slant, the font by <i>amt</i>. Like <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1)'s <b>-s</b> option.  </dd> 
<dt><b>-L</b><i> amt, </i><b>--letterspacing=</b><i>amt</i></dt> 
<dd>Letterspace each character by <i>amt</i> units, where 1000 units equals one em. The width of each character increases by <i>amt</i>, with half the space distributed to each sidebearing. Boundary-character kerns are added to maintain alignment at the ends of lines.  </dd> 
<dt><b>--math-spacing</b>[=<i>skewchar</i>]</dt> 
<dd>Ignore the font's claimed character widths, deriving horizontal metrics from bounding boxes instead. This results in similar spacing as the Computer Modern Math Italic font, with increased sidebearings for letters like f and j. <p>If you provide <i>skewchar</i>, a number between 0 and 255 or a single character, then <b>otftotfm</b> adds heuristically-derived kerns to the font that may improve accent positions in math mode. To get the benefits, you must tell TeX about the <i>skewchar</i> with a command like &quot;\skewchar\font=<i>skewchar</i>&quot;.</p>  </dd> 
<dt><b>-k </b><i>N, </i><b>--min-kern=</b><i>N</i></dt> 
<dd>Only output kerning pairs whose absolute value is <i>N</i> or larger. Larger minimum kerns make kerning less precise, but shrink the output TFM file. The default minimum kern is 2.0, or 0.002 em.  </dd> 
<dt><b>--space-factor=</b><i>fac</i></dt> 
<dd>Scale the width of the inter-word space by a factor of <i>fac</i>.  </dd> 
<dt><b>--design-size=</b><i>size</i></dt> 
<dd>Set the output font's design size to <i>size</i>, a value in TeX points. This value is mostly just documentation, since LaTeX essentially ignores fonts' design sizes, but plain TeX may occasionally use the design size to decide how large a font should be. (Loading a font in TeX &quot;at&quot; a particular size effectively ignores the design size; loading a font plain or &quot;scaled&quot; by a given factor uses the design size.) The default is taken from the input font's optical size feature, or 10pt if it has no such feature.  </dd> 
<dt><b>--fixed-width</b></dt> 
<dd>Set the font to fixed-width (its space character will have no stretch or shrink). Normally you won't need this option; the font will tell <b>otftotfm</b> whether it is fixed width. The opposite of <b>--fixed-width</b> is <b>--proportional-width</b>.  </dd> 
<dt><b>--italic-angle=</b><i>angle</i></dt> 
<dd>Set the output font's default italic angle to <i>angle</i>, a number of degrees. This value is used by TeX to position accents. Normally you won't need this option; the font will tell <b>otftotfm</b> its italic angle.  </dd> 
<dt><b>--x-height=</b><i>val</i></dt> 
<dd>Set the output font's x-height to <i>val</i>. This value is used by TeX to position accents. Normally you won't need this option. <i>Val</i> may be a number expressed in font units; ‘x’, which uses the height of the font's lowercase x; or ‘font’, which uses the font's declared x-height metric.</dd>
</dl> <h3>Encoding Options</h3>
<dl> 
<dt><b>-e</b><i> encoding, </i><b>--encoding=</b><i>encoding</i></dt> 
<dd>Select the output metrics's base <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) encoding. <b>Otftotfm</b> will search for <i>encoding</i>[.enc] the same way that <b>dvips</b> would, so you may not need to give a full pathname. Say <b>-e -</b> to start with the font's default encoding. See ENCODINGS, below, for more information.  </dd> 
<dt><b>--boundary-char=</b><i>char</i></dt> 
<dd>Set the font's boundary character to <i>char</i>, which should either be a single non-digit character, or a number between -1 and 255. The default is taken from the encoding.  </dd> 
<dt><b>--altselector-char=</b><i>char</i></dt> 
<dd>Set the font's alternate selector character to <i>char</i>, which should either be a single non-digit character, or a number between -1 and 255. Alternate selectors let TeX authors explicitly choose between versions of a character. For instance, the '--altselector-char=&quot;*&quot;' option turns the &quot;*&quot; character into a special switch that cycles between alternates. For instance, the TeX input &quot;A&quot; would produce the normal version of the &quot;A&quot; Unicode character, &quot;A*&quot; would produce the first alternate, &quot;A**&quot; would produce the second alternate, and so forth. Furthermore, &quot;s*t&quot; will activate any discretionary &quot;s_t&quot; ligature in the font. <p>The <b>--altselector-char</b> mechanism uses the features specified by <b>--altselector-feature</b> options.</p> <p>The alternate-selector character may also be specified in the encoding; see ENCODINGS, below. See Sivan Toledo's article cited in the SEE ALSO section for more information.</p>  </dd> 
<dt><b>--altselector-feature=</b><i>feature</i></dt> 
<dd>Activate the feature named <i>feature</i> for the <b>--altselector-char</b> mechanism. Give this option multiple times to activate multiple features. This option activates features only for use with <b>--altselector-char</b>; use the <b>--feature</b> option to activate features globally. Defaults to the <i>salt</i> and <i>dlig</i> features.  </dd> 
<dt><b>--alternates-filter=</b><i>pattern</i></dt> 
 
<dt><b>--include-alternates=</b><i>pattern</i></dt> 
 
<dt><b>--exclude-alternates=</b><i>pattern</i></dt> 
 
<dt><b>--clear-alternates</b></dt> 
<dd>Limit the alternate characters that <b>otftotfm</b> will select. An alternate is used if it matches at least one of the <b>--include</b> patterns, and none of the <b>--exclude</b> patterns. Each pattern applies to all following features, except that the <b>--clear</b> option clears any accumulated patterns. The <b>--alternates-filter</b><i> pattern</i> option acts like <b>--clear-alternates</b> followed by <b>--include-alternates</b><i> pattern. </i> For pattern syntax, see GLYPH PATTERNS, below. <p>OpenType fonts can have many alternates per character, most of which aren't interesting. For example, the character &quot;a&quot; in WarnockPro-Regular has five alternates, &quot;ordfeminine&quot;, &quot;Asmall&quot;, &quot;asuperior&quot;, &quot;a.end&quot;, and &quot;orn.013&quot;. The <b>--altselector-char</b> option lets you cycle through these alternates, but it's better to leave out the ones you don't want, to avoid overfull encodings. Thus, if you were only interested in &quot;.end&quot; variants, you might supply an '--include-alternates=&quot;*.end&quot;' option.</p> <p>In the command line below, the '*.end' pattern will apply to &quot;aalt&quot; alternates, but not to &quot;salt&quot; alternates.</p> <pre>    <b>otftotfm</b> <b>-f</b>salt <b>--include-alternates</b>=&quot;*.end&quot; <b>-f</b>aalt ...</pre>  </dd> 
<dt><b>--ligkern=</b><i>command</i></dt> 
<dd>Add a LIGKERN <i>command</i> to the encoding. For example, '<b>--ligkern</b> &quot;T {L} h&quot;' suppresses any T_h ligature in the font. You can supply multiple <b>--ligkern</b> options. See ENCODINGS, below.  </dd> 
<dt><b>--position=</b><i>command</i></dt> 
<dd>Add a POSITION <i>command</i> to the encoding. For example, '<b>--position</b> &quot;T 10 0 20&quot;' adds ten units of space to either side of the &quot;T&quot; character. You can supply multiple <b>--position</b> options. See ENCODINGS, below.  </dd> 
<dt><b>--unicoding=</b><i>command</i></dt> 
<dd>Add a UNICODING <i>command</i> to the encoding. For example, '<b>--unicoding</b> &quot;pi1 =: uni03D6&quot;' tells <b>otftotfm</b> to encode &quot;/pi1&quot; as U+03D6 GREEK PI SYMBOL. You can supply multiple <b>--unicoding</b> options. See ENCODINGS, below.  </dd> 
<dt><b>--no-encoding-commands</b></dt> 
<dd>Ignore any LIGKERN and/or UNICODING commands in the encoding file.  </dd> 
<dt><b>--no-default-ligkern</b></dt> 
<dd>Don't include <b>otftotfm</b>'s default LIGKERN commands.  </dd> 
<dt><b>--coding-scheme=</b><i>scheme</i></dt> 
<dd>Add a CODINGSCHEME to the encoding. See ENCODINGS, below.  </dd> 
<dt><b>--warn-missing</b></dt> 
<dd>Warn about encoded characters not supported by the font. See the WARNMISSING command in ENCODINGS, below.  </dd> 
<dt><b>--literal-encoding=</b><i>encoding</i></dt> 
<dd>Select the <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) encoding used for the font. No glyph substitutions will be permitted, so the output encoding will equal the input encoding (and <b>otftotfm</b> will not generate an output encoding).  </dd> 
<dt><b>--base-encodings=</b><i>file</i></dt> 
<dd><b>Experts only.</b> Allow the output font to refer to existing &quot;base&quot; fonts. This can greatly reduce the number of base fonts generated by <b>otftotfm</b>. Each line in the <i>file</i> argument contains a TeX font name (as for <b>--name</b>) and a corresponding literal encoding file (as for <b>--literal-encoding</b>); for example: <pre>    WarnoProReg--eka eka
    WarnoProReg--exp1 exp1</pre> The named fonts must have been created by prior runs of <b>otftotfm</b> on the same input OpenType font, with the same <b>--extend</b> and <b>--slant</b> options as the current run. The current output font will refer to glyphs from the named base fonts when possible. If the base fonts cover all glyphs required by the output font, <b>otftotfm</b> won't generate any new base fonts at all. The <i>file</i> can also refer to dotless-J fonts using the following syntax: <pre>    WarnoProReg--lcdfj - dotlessj</pre> </dd>
</dl> <h3>Automatic Mode Options</h3>
<dl> 
<dt><b>-a</b><i>, </i><b>--automatic</b></dt> 
<dd>Select automatic mode.  </dd> 
<dt><b>-v</b><i> vendor, </i><b>--vendor=</b><i>vendor</i></dt> 
<dd>Set the font vendor name, which is used to locate files within the TDS. Defaults to &quot;lcdftools&quot;. <p>In automatic mode, TeX and friends will generally find required font files independently of the vendor you select.</p>  </dd> 
<dt><b>--typeface=</b><i>typeface</i></dt> 
<dd>Set the font typeface name, which is used to locate files within the TDS. Defaults to the current font's family name with unsuiable characters removed.  </dd> 
<dt><b>--no-type1</b></dt> 
<dd>Do not use <b><a href="/docs/linux/man/1-cfftot1/">cfftot1</a></b>(1) to create Type 1 fonts corresponding to the OpenType input fonts.  </dd> 
<dt><b>--no-dotlessj</b></dt> 
<dd>Do not use <b><a href="/docs/linux/man/1-t1dotlessj/">t1dotlessj</a></b>(1) to create a special dotless-j font when the input font doesn't have dotless-j.  </dd> 
<dt><b>--no-truetype</b></dt> 
<dd>Do not install TrueType-flavored fonts.  </dd> 
<dt><b>--type42</b></dt> 
<dd>Install TrueType-flavored fonts in translated Type 42 format.  </dd> 
<dt><b>--no-updmap</b></dt> 
<dd>Do not run an <b><a href="/docs/linux/man/1-updmap/">updmap</a></b>(1) program. This can be useful if you're installing a bunch of fonts; it is much faster to run <b>updmap</b> once, at the end, than to run it once per font.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>-n</b><i> texname, </i><b>--name=</b><i>texname</i></dt> 
<dd>Set the TeX name of the output font, which is used in font map files and, in automatic mode, to generate the output filename. The default is derived from the OpenType font's name and the features you selected.  </dd> 
<dt><b>-p</b><i>, </i><b>--pl</b></dt> 
<dd>Output human-readable PL and VPL metrics, not binary TFM and VF metrics. Note: <b>Otftotfm</b>'s PL and VPL output files are legal, but the <b>fontinst</b> program may not accept them (it has a picky parser). Make sure to supply a <b>--coding-scheme</b>; if that doesn't help, run the TFM output through <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1).  </dd> 
<dt><b>--no-virtual</b></dt> 
<dd>Do not generate virtual fonts (VFs and VPLs). <b>Otftotfm</b> will warn if the selected font features cannot be implemented without virtual fonts.  </dd> 
<dt><b>--no-encoding</b></dt> 
<dd>Do not generate an encoding file.  </dd> 
<dt><b>--output-encoding</b>[=<i>file</i>]</dt> 
<dd>Only generate an encoding file; do not generate any other output. The encoding file is written to <i>file</i>, or to standard output if no <i>file</i> argument is supplied.  </dd> 
<dt><b>--no-map</b></dt> 
<dd>Do not generate a font map line for the font.</dd>
</dl> <h3>File Location Options</h3>
<dl> 
<dt><b>--tfm-directory=</b><i>dir</i></dt> 
 
<dt><b>--pl-directory=</b><i>dir</i></dt> 
 
<dt><b>--vf-directory=</b><i>dir</i></dt> 
 
<dt><b>--vpl-directory=</b><i>dir</i></dt> 
 
<dt><b>--encoding-directory=</b><i>dir</i></dt> 
 
<dt><b>--type1-directory=</b><i>dir</i></dt> 
 
<dt><b>--truetype-directory=</b><i>dir</i></dt> 
 
<dt><b>--type42-directory=</b><i>dir</i></dt> 
 
<dt><b>--directory=</b><i>dir</i></dt> 
<dd>Set the directory used for various output types. Each directory may be set by an environment variable, and defaults to a TDS directory in automatic mode, or to &quot;.&quot; otherwise. Environment variable names and default TDS locations are described in the Automatic Mode section above. The <b>--directory</b> option sets the default directory for all output types.  </dd> 
<dt><b>--map-file=</b><i>filename</i></dt> 
<dd>Set file in which <b>otftotfm</b> will write a font map line for the font. The default is the standard output in manual mode, and &quot;TEXMF/fonts/map/dvips/<i>vendor</i>/<i>vendor</i>.map&quot; (or &quot;TEXMF/dvips/<i>vendor</i>/<i>vendor</i>.map&quot; on older installations) in automatic mode.</dd>
</dl> <h3>Miscellaneous Options</h3>
<dl> 
<dt><b>--glyphlist=</b><i>file</i></dt> 
<dd>Use <i>file</i> as a Adobe glyph list, which helps translate glyph names to Unicode code points. Give multiple options to include multiple files. See ENCODINGS, below, for more information.  </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Write progress messages to standard error.  </dd> 
<dt><b>--no-create</b></dt> 
<dd>Do not create or modify any files. Instead, write messages about the program's hypothetical progress to standard error.  </dd> 
<dt><b>--force</b></dt> 
<dd>Generate all files, even if it looks like versions are already installed.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages.  </dd> 
<dt><b>--kpathsea-debug=</b><i>flags</i></dt> 
<dd>Set path searching debugging flags. See the <i>Kpathsea</i> manual for details.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>ENCODINGS</h2>
<p><b>Otftotfm</b> interprets encoding files as Unicode. For example, say an input encoding has &quot;/dotlessi&quot; at position 10. <b>Otftotfm</b> detects that position 10 should contain Unicode character U+0131 LATIN SMALL LETTER DOTLESS I, and uses the font's glyph for that character (possibly modified by any active features). The selected glyph might not be named &quot;dotlessi&quot;; only the Unicode value matters.</p>
<p><b>Otftotfm</b> assigns Unicode values to glyph names using a table published by Adobe (SEE ALSO has a reference), with extensions for TeX. For more fine-grained control, add UNICODING commands to the input encoding file. These commands have the following format:</p>
<pre>    % UNICODING <i>glyph</i> =: <i>choice1</i> [<i>choice2</i> ...] ;</pre><p>This tells <b>otftotfm</b> that the glyph named <i>glyph</i> translates into the first Unicode value in the <i>choice</i> list that has a character in the font. <i>Glyph</i> and the <i>choice</i>s are PostScript glyph names; the initial &quot;%&quot; sign is required; and each UNICODING line can contain multiple commands, separated by spaced semicolons. For example,</p><pre>    % UNICODING pi1 =: uni03D6 ;</pre><p>encodes the character &quot;/pi1&quot; as U+03D6 GREEK PI SYMBOL, and</p><pre>    % UNICODING Delta =: uni0394 uni2206 ;</pre><p>makes U+0394 GREEK CAPITAL LETTER DELTA preferred to U+2206 INCREMENT as an encoding for &quot;/Delta&quot;. You can also supply glyph names:</p><pre>    % UNICODING Delta =: Deltagreek Delta ;</pre><p>A mapping with no Unicode values removes that glyph from the input encoding. For instance, this erases any f-ligature characters from the encoding:</p><pre>    % UNICODING ff =: ; fi =: ; fl =: ; ffi =: ; ffl =: ;</pre><p>The slots are available for <b>otftfm</b>'s own use, for example for other characters required by the font. (If the f-ligatures themselves are required by the font, for instance by a 'liga' feature, then they will be stored into their old slots when possible.) Map a glyph to 'emptyslot' if you don't want <b>otftotfm</b> to use the slot. For example, this will leave the 'ff' slot unused if the font has no 'ff' glyph:</p><pre>    % UNICODING ff =: ff emptyslot ;</pre><p>(Note that most OpenType fonts provide a visible representation for unused encoding slots, namely a box with an X inside.)</p><p>LIGKERN comments in the encoding can add ligatures and inhibit kerns, as in <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1). To add a ligature, say:</p>
<pre>    % LIGKERN <i>glyph1</i> <i>glyph2</i> =: <i>result</i> ;</pre><p>The &quot;=:&quot; operator indicates a normal ligature, where both the input glyphs are removed and replaced by <i>result</i>. To preserve the left-hand glyph, for an effect like &quot;<i>glyph1</i> <i>glyph2</i> =: <i>glyph1</i> <i>result</i>&quot;, use &quot;|=:&quot; instead; to preserve the right-hand glyph, use &quot;=:|&quot;. To remove all kerns between two characters, say:</p><pre>    % LIGKERN <i>glyph1</i> {} <i>glyph2</i> ;</pre><p>A &quot;*&quot; matches any character, so</p><pre>    % LIGKERN a {} * ;</pre><p>removes all kerns with &quot;a&quot; as the left-hand character, and</p><pre>    % LIGKERN * {} * ;</pre><p>removes all kerns.</p><p><b>Otftotfm</b> also supports extended syntax for setting kern values and inhibiting ligatures. To add an <i>n</i>-unit kern between two glyphs, say:</p>
<pre>    % LIGKERNX <i>glyph1</i> {<i>n</i>} <i>glyph2</i> ;</pre><p>where <i>n</i> is an integer. This:</p><pre>    % LIGKERNX <i>glyph1</i> {L} <i>glyph2</i> ;</pre><p>inhibits any ligature between <i>glyph1</i> and <i>glyph2</i>. &quot;{LK}&quot; and &quot;{KL}&quot; inhibit both ligatures and kerns.</p><p>You can set the <b>--boundary-char</b> and <b>--altselector-char</b> from an encoding file with commands like this:</p>
<pre>    % LIGKERN || = <i>boundarychar</i> ;
    % LIGKERNX ^^ = <i>altselectorchar</i> ;</pre><p>As with UNICODING, each LIGKERN or LIGKERNX line can contain multiple commands, separated by spaced semicolons.</p><p><b>Otftotfm</b> has a default set of eight ligatures, namely:</p>
<pre>    space l =: lslash ; space L =: Lslash ;
    question quoteleft =: questiondown ; exclam quoteleft =: exclamdown ;
    hyphen hyphen =: endash ; endash hyphen =: emdash ;
    quoteleft quoteleft =: quotedblleft ;
    quoteright quoteright =: quotedblright</pre><p>LIGKERN commands in the encoding file and <b>--ligkern</b> options can override these defaults, or supply the <b>--no-default-ligkern</b> option to turn them off.</p><p>The POSITION command shifts a glyph within its bounding box. The syntax is</p>
<pre>    % POSITION <i>glyph</i> <i>pdx</i> <i>pdy</i> <i>adx</i> ;</pre><p>This will add <i>pdx</i> units of space to <i>glyph</i>'s left edge; raise it up by <i>pdy</i> units; and add <i>adx</i> units to its width. For example, to add 10 units of space to either side of the &quot;T&quot; glyph, supply</p><pre>    % POSITION T 10 0 20</pre><p>To move the &quot;degree&quot; symbol up by 20 units, supply</p><pre>    % POSITION degree 0 20 0</pre>
<p>The CODINGSCHEME command specifies the coding scheme for fonts using this encoding. This is a string, less than 40 characters long and containing no parentheses, that classifies the encoding for TeX's purposes. Sample coding schemes include &quot;TEX TEXT&quot;, &quot;TEX MATH ITALIC&quot;, and &quot;EXTENDED TEX FONT ENCODING - LATIN&quot;. For example:</p>
<pre>    % CODINGSCHEME EXTENDED TEX FONT ENCODING - LATIN</pre><p>Most tools ignore the coding scheme; fontinst is an exception. <b>Otftotfm</b> uses the encoding's PostScript name for the default coding scheme.</p><p>Finally, the WARNMISSING command makes any glyphs not supported by the input font appear as black boxes. The <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) processor will also print a warning when encountering these glyphs. For example:</p>
<pre>    % WARNMISSING yes</pre>
<p>The <b>--unicoding</b>, <b>--ligkern</b>, <b>--position</b>, <b>--coding-scheme</b>, and <b>--warn-missing</b> options add UNICODING, LIGKERN/LIGKERNX, POSITION, CODINGSCHEME, and WARNMISSING commands to an encoding, and can override commands in the encoding itself. Some common encoding files have commands that are inappropriate for OpenType fonts; for example, &quot;t1.enc&quot; hard-codes f-ligatures, which can cause problems with small-cap fonts. Supply the <b>--no-encoding-commands</b> option to ignore all commands from the encoding file. Commands from options like <b>--ligkern</b> are processed in any case.</p> <h3>New Glyphs</h3>
<p>New glyphs, such as ligatures and contextual substitutions, are added to the encoding in any empty spaces, using their original locations when possible. If the encoding doesn't have enough space for all new glyphs, shorter ligatures composed of unaccented letters get precedence.</p> <h3>Synthetic Glyphs</h3>
<p><b>Otftotfm</b> can synthesize some glyphs using virtual font manipulations, if a required glyph is not available in the input font. Specifically, it will synthesize:</p>

<dl> 
<dt>cwm</dt> 
<dd>TeX's compound word mark (a zero-width &quot;strut&quot; rule with height equal to the font's x-height)</dd> 
<dt>ascendercompwordmark</dt> 
<dd>&quot;cwm&quot; with height equal to the font's ascenders</dd> 
<dt>capitalcompwordmark</dt> 
<dd>&quot;cwm&quot; with height equal to the font's capitals</dd> 
<dt>visualspace</dt> 
<dd>A square cup used to represent spaces</dd> 
<dt>dotlessj</dt> 
<dd>A dotless &quot;j&quot;, synthesized with <b><a href="/docs/linux/man/1-t1dotlessj/">t1dotlessj</a></b>(1)</dd> 
<dt>dblbracketleft</dt> 
<dd>Kerned version of &quot;[[&quot;</dd> 
<dt>dblbracketright</dt> 
<dd>Kerned version of &quot;]]&quot;</dd> 
<dt>bardbl</dt> 
<dd>The parallel symbol &quot;||&quot;</dd> 
<dt>asteriskmath</dt> 
<dd>Vertically-centered &quot;*&quot;</dd> 
<dt>ringfitted</dt> 
<dd>Ring accent centered on the width of &quot;A&quot;</dd> 
<dt>twelveudash</dt> 
<dd>2/3-em-wide dash</dd> 
<dt>threequartersemdash</dt> 
<dd>3/4-em-wide dash</dd> 
<dt>centigrade</dt> 
<dd>&quot;(degrees)C&quot;</dd> 
<dt>interrobang</dt> 
<dd>Combined &quot;?!&quot; symbol</dd> 
<dt>interrobangdown</dt> 
<dd>Inverted interrobang</dd> 
<dt>pertenthousand</dt> 
<dd>Per-ten-thousand sign (% with two extra 0s)</dd> 
<dt>IJ</dt> 
<dd>&quot;IJ&quot; ligature</dd> 
<dt>ij</dt> 
<dd>&quot;ij&quot; ligature</dd> 
<dt>Germandbls</dt> 
<dd>&quot;SS&quot; (a capital sharp-s)</dd> 
<dt>SSsmall</dt> 
<dd>Small-capital version of &quot;SS&quot;</dd> 
<dt>FFsmall</dt> 
<dd>Small-capital version of &quot;FF&quot;</dd> 
<dt>FIsmall</dt> 
<dd>Small-capital version of &quot;FI&quot;</dd> 
<dt>FLsmall</dt> 
<dd>Small-capital version of &quot;FL&quot;</dd> 
<dt>FFIsmall</dt> 
<dd>Small-capital version of &quot;FFI&quot;</dd> 
<dt>FFLsmall</dt> 
<dd>Small-capital version of &quot;FFL&quot;</dd>
</dl> <h2>GLYPH PATTERNS</h2>
<p>The <b>--include-subs</b> and <b>--include-alternates</b> options, and their <b>--exclude</b> and <b>--*-filter</b> variants, accept the following types of pattern.</p>
<ul> <li>Glyph names. Example: &quot;Aacute&quot;. For PostScript-flavored fonts, use <b><a href="/docs/linux/man/1-otfinfo/">otfinfo</a></b>(1)'s <b>-g</b> option to see a font's glyph names, and &quot;<b>cfftot1</b> <i>font</i>.otf | <b>t1testpage</b>&quot; to generate a PostScript file showing each glyph.</li> <li>Glyph name patterns using the shell-style glob-matching rules: &quot;*&quot; matches any number of characters, &quot;?&quot; matches any single character, and &quot;[...]&quot; matches any character in a set. Example: &quot;*.end&quot;.</li> <li>Unicode category properties in angle brackets. Examples: &quot;&lt;Letter&gt;&quot;, &quot;&lt;UppercaseLetter&gt;&quot;, &quot;&lt;Lu&gt;&quot;. The complete list of both short and long names: Letter/L, UppercaseLetter/Lu, LowercaseLetter/Ll, TitlecaseLetter/Lt, ModifierLetter/Lm, OtherLetter/Lo; Number/N, DecimalNumber/Nd, LetterNumber/Nl, OtherNumber/No; Punctuation/P, ConnectorPunctuation/Pc, DashPunctuation/Pd, OpenPunctuation/Ps, ClosePunctuation/Pe, InitialPunctuation/Pi, FinalPunctuation/Pf, OtherPunctuation/Po; Symbol/S, MathSymbol/Sm, CurrencySymbol/Sc, ModifierSymbol/Sk, OtherSymbol/So; Mark/M, SpacingMark/Mc, EnclosingMark/Me, NonspacingMark/Mn; Separator/Z, SpaceSeparator/Zs, LineSeparator/Zl, ParagraphSeparator/Zp; Other/C, Surrogate/Cs, Format/Cf, Control/Cc, PrivateUse/Co, Unassigned/Cn. Category values current as of Unicode 4.0.</li> <li>Unicode ranges. Example: &quot;U+007f-U+008C&quot;.</li>
</ul>
<p>The &quot;!&quot; prefix negates a pattern, and you can separate multiple patterns by spaces.</p> <h2>FEATURE DIRECTORY</h2>
<p>This section lists features common to Western OpenType fonts and describes how <b>otftotfm</b> handles them for common fonts. Please send the author mail if <b>otftotfm</b> does not handle a feature you need, or you believe it handles some feature incorrectly.</p>

<dl> 
<dt><i>aalt</i>, Access All Alternates</dt> 
<dd>Lets the user choose between all available alternate forms for a character. This includes things like superscript and subscript variants, different styles (swash, for example), and even ornaments. The <b>--altselector-feature=</b>aalt option can help an <b>--altselector-char</b> provide useful access to alternates, but the <i>aalt</i> feature isn't usually useful on its own. Try the <i>salt</i> and <i>calt</i> features instead.</dd> 
<dt><i>c2sc</i>, Small Capitals From Capitals</dt> 
<dd>Replaces capital letters with small capitals: a sort of converse of the more conventional <i>smcp</i> feature, which replaces lower-case letters with small capitals. Supported.</dd> 
<dt><i>calt</i>, Contextual Alternates</dt> 
<dd>Lets the user choose between context-appropriate swash forms for each character. For example, given the word &quot;DREW&quot; in a cursive typeface, the &quot;R E W&quot; might be translated to calmer forms than the initial &quot;D&quot;. There may be more than one choice for a given letter, in which case the user should be able to select among them. TeX can't support complex contextual alternates, or alternate selection, but <b>otftotfm</b> supports some fonts quite well. The input encoding should have lots of empty space for variants, and it should specify a boundary character. See also <i>cswh</i>.</dd> 
<dt><i>case</i>, Case-Sensitive Forms</dt> 
<dd>Shifts punctuation marks up to a position that works well with all-capital-letter sequences. For example, the hyphen character, which generally centers vertically on the x-height, is raised up to center vertically on a capital letter. Also replaces text figures with lining figures, and accent marks with forms more appropriate for capitals. Supported.</dd> 
<dt><i>cpsp</i>, Capital Spacing</dt> 
<dd>Adds a bit of space on either side of each capital letter. Supported. (However, the OpenType tag registry suggests that <i>cpsp</i> be on by default, but applying to all-caps text only; TeX cannot easily implement that contextual intelligence.)</dd> 
<dt><i>cswh</i>, Contextual Swash</dt> 
<dd>Lets the user choose between context-appropriate swash forms for each character. For example, in the words &quot;Ab AC&quot;, the first &quot;A&quot; might be translated to a swash form, while the second might not. There may be more than one choice for a given letter, in which case the user should be able to select among them. <b>Otftotfm</b> supports some fonts quite well. The input encoding should have lots of empty space for swash variants, and it should specify a boundary character. See also <i>calt</i> and <i>swsh</i>.</dd> 
<dt><i>dlig</i>, Discretionary Ligatures</dt> 
<dd>Activates uncommon ligatures, such as &quot;c_t&quot;, &quot;s_p&quot;, and &quot;s_t&quot;. Supported.</dd> 
<dt><i>dnom</i>, Denominators</dt> 
<dd>Replaces digits and some punctuation marks with smaller forms sitting on the baseline, intended for fraction denominators. Supported.</dd> 
<dt><i>fina</i>, Terminal Forms</dt> 
<dd>Substitutes appropriate forms for letters occurring at the ends of words. This feature doesn't select swash variants; it's intended for normal use, and the specification recommends that it be on by default. Partially supported: TeX will only treat spaces as the ends of words, where a correct implementation would probably include punctuation too. See <i>cswh</i> for selecting swash variants active at the ends of words.</dd> 
<dt><i>frac</i>, Fractions</dt> 
<dd>Replaces simple sequences like &quot;1/2&quot; with nice-looking fractions. Supported, but beware: many fonts will translate &quot;11/32&quot; into &quot;1&quot; + &quot;1/3&quot; + &quot;2&quot;.</dd> 
<dt><i>hist</i>, Historical Forms</dt> 
<dd>Replaces characters with historical variants. Usually, this means at least translating regular &quot;s&quot; to long &quot;s&quot;. Supported.</dd> 
<dt><i>kern</i>, Kerning</dt> 
<dd>Adjusts the space between characters (pair kerning). Generally supported, and you should probably turn it on. As a special case, &quot;<b>-f</b>kern&quot; can also read kerning information from the &quot;kern&quot; table in conventional TrueType fonts.</dd> 
<dt><i>liga</i>, Standard Ligatures</dt> 
<dd>Activates common ligatures, such as &quot;f_f&quot;, &quot;f_i&quot;, &quot;f_f_j&quot;, and (in some Adobe fonts) &quot;T_h&quot;. Generally supported, and you should probably turn it on.</dd> 
<dt><i>lnum</i>, Lining Figures</dt> 
<dd>Uses lining figures, the set of digits that are all about as high as capital letters. Supported. Compare <i>onum</i>; see also <i>pnum</i> and <i>tnum.</i></dd> 
<dt><i>numr</i>, Numerators</dt> 
<dd>Replaces digits and some punctuation marks with smaller, raised forms intended for fraction numerators. Supported, but not usually useful.</dd> 
<dt><i>onum</i>, Oldstyle Figures</dt> 
<dd>Uses old-style figures, also known as text figures. This is the set of digits that have ascenders and descenders like lower-case letters. Supported. Compare <i>lnum</i>; see also <i>pnum</i> and <i>tnum</i>.</dd> 
<dt><i>ordn</i>, Ordinals</dt> 
<dd>Designed for Spanish and French. Replaces ordinal numbers, such as &quot;2.o&quot;, with forms where the &quot;o&quot; is raised, and replaces the sequence &quot;No&quot; with an integrated glyph. Supported.</dd> 
<dt><i>ornm</i>, Ornaments</dt> 
<dd>Replaces some alphabetic characters in the font with ornaments, and links the bullet character to a set of all bullet-like ornaments, from which the user can choose. Partially supported: TeX can handle alphabetic substitutions, but not bullet choice.</dd> 
<dt><i>pnum</i>, Proportional Figures</dt> 
<dd>Digits will have different widths. Supported. Compare <i>tnum</i>; see also <i>lnum</i> and <i>onum.</i></dd> 
<dt><i>salt</i>, Stylistic Alternates</dt> 
<dd>Lets the user choose between stylistic alternate forms for a character. The <b>--altselector-char</b> mechanism provides useful access to this feature. If you turn on <i>salt</i> globally, <b>otftotfm</b> takes the first alternate form whenever there's more than one choice. See also <i>aalt</i> and <i>ss01</i>; <i>salt</i> is generally more useful than <i>aalt</i> for TeX, since it refers exclusively to stylistic alternates.</dd> 
<dt><i>sinf</i>, Scientific Inferiors</dt> 
<dd>Replaces digits and some punctuation marks with smaller, lowered forms intended for subscripts. Supported. Compare <i>subs</i>.</dd> 
<dt><i>size</i>, Optical Size</dt> 
<dd>This feature stores information about the range of optical sizes for which the font was intended. There is no point in selecting it with <b>otftotfm</b>, since it should not change the font's appearance in any way.</dd> 
<dt><i>smcp</i>, Small Capitals</dt> 
<dd>Replaces lower-case letters with small capitals. Supported. Compare <i>c2sc</i>.</dd> 
<dt><i>ss01</i>-<i>ss20</i>, Stylistic Sets 1-20</dt> 
<dd>Replaces characters with a uniform set of stylistic alternates. Differs from features like <i>salt</i> in that a Stylistic Set is uniform: an <i>ssXX</i> feature should never involve selection from a set of possible alternate characters. Supported.</dd> 
<dt><i>subs</i>, Subscript</dt> 
<dd>Replaces characters with smaller, lowered forms intended for subscripts. Supported. Compare <i>sinf</i>; some fonts support <i>sinf</i> but not <i>subs</i>.</dd> 
<dt><i>sups</i>, Superscript</dt> 
<dd>Replaces digits, some punctuation marks, and some lower-case letters with smaller, raised forms intended for superscripts. Supported.</dd> 
<dt><i>swsh</i>, Swash</dt> 
<dd>Activates all swash forms for each character. There may be more than one swash form, in which case <b>otftotfm</b> will pick the first one listed. Supported, except that swash variants other than the first are inaccessible. Note that some fonts with swash variants support the <i>cswh</i> feature exclusively.</dd> 
<dt><i>tnum</i>, Tabular Figures</dt> 
<dd>All digits will have the same width, so that tables and the like will align visually. Supported. Compare <i>pnum</i>; see also <i>lnum</i> and <i>onum.</i></dd> 
<dt><i>zero</i>, Slashed Zero</dt> 
<dd>Replaces the zero character with a slashed zero. Supported.</dd>
</dl> <h2>DIAGNOSTICS AND TROUBLESHOOTING</h2>
<dl> 
<dt>no writable directory found in $TEXMF</dt> 
<dd><b>Otftotfm</b> could not find a writable directory in your $TEXMFVAR or $TEXMF path. Did you create a <i>$HOME/.texmf-var</i> or <i>$HOME/texmf</i> directory? If so, run the command &quot;kpsewhich --expand-path='$TEXMF'&quot; to verify that directory is not being found. You may need to set your TEXMF environment variable, to '{!!'&quot;$HOME&quot;'/texmf,!!$TEXMFMAIN}', for instance (note the different kinds of quotes; on my machine, this expands to '{!!/home/kohler/texmf,!!$TEXMFMAIN}').</dd> 
<dt>'<i>char</i>' has no encoding, ignoring kern removal</dt> 
 
<dt>(or ligature removal, lig/kern removal, or ligature)</dt> 
<dd>These messages indicate a slight problem with your encoding file: one of the LIGKERN commands referred to a character not present in the encoding. This might be due to a misspelling in the LIGKERN command or the encoding file, or it might be an oversight. Either fix the encoding file or ignore the warning.</dd> 
<dt>can't map '<i>char</i>' to Unicode</dt> 
<dd>Another encoding file problem: One of the glyph names in an UNICODING block could not be converted to Unicode. This is problematic since UNICODING exists wholly to translate glyph names into Unicode. Fix the encoding file or ignore the warning.</dd> 
<dt>not enough room in encoding, ignoring <i>N</i> glyph(s) ...</dt> 
<dd>There wasn't space in the encoding for all the glyphs referred to by the features you selected. For example, maybe the font had more ligatures than there were empty slots in the encoding. Fix this warning by selecting fewer features, or by using an encoding with more empty slots, such as the 7t.enc encoding distributed with <b>otftotfm</b>.</dd> 
<dt>The '<b>-a</b>' option did not install my font correctly.</dt> 
<dd>Try again with the '<b>--verbose</b>' option, which causes <b>otftotfm</b> to explain its behavior. Note that by default, <b>otftotfm</b> will not re-install files already present in your system's TeX search paths (in the current directory, for instance). Use '<b>--force</b>' to override this behavior.</dd>
</dl> <h2>FREQUENTLY ASKED QUESTIONS</h2>
<dl> 
<dt>How can I get a small-caps &quot;SS&quot; in place of the German sharp-S?</dt> 
<dd>Supply the option '<b>--unicoding</b> &quot;germandbls =: SSsmall&quot;'.</dd> 
<dt>How can I prevent f-ligatures from forming in a small-caps font?</dt> 
<dd>This should happen automatically, but some overzealous encoding files add f-ligatures even when the font doesn't request them. Try the &quot;<b>--no-encoding-commands</b>&quot; option if this is a problem for you.</dd> 
<dt><b>Otftotfm</b> seems to take a long time.</dt> 
<dd>Use the <b>-V</b> option to see what it's doing. Often the culprit is the <b><a href="/docs/linux/man/1-updmap/">updmap</a></b>(1) program; if you're planning to run <b>otftotfm</b> multiple times, give it the <b>--no-updmap</b> option and run <b>updmap</b> manually when you're done.</dd> 
<dt>How can I refer to the different forms of phi?</dt> 
<dd><b>Otftotfm</b> follows TeX practice and widely-distributed TeX encoding vectors, so &quot;/phi&quot; in an input encoding vector should map to a &quot;straight&quot; phi and &quot;/phi1&quot; should map to a &quot;loopy&quot; phi. Note that TeX practice differs from the PostScript standard naming conventions, in which &quot;/phi&quot; is &quot;loopy&quot; and &quot;/phi1&quot; is &quot;straight&quot;; this means that <b>otftotfm</b> may map &quot;/phi&quot; in an input encoding vector to a font's &quot;/phi1&quot; glyph, and vice versa. Perhaps most unambiguously, you can use &quot;/uni03D5&quot; for the &quot;straight&quot; form and &quot;/uni03C6&quot; for the &quot;loopy&quot; form.</dd> 
<dt>How can I get lining figures (that is, normal line-height digits) with small caps ('<b>-f</b>smcp')?</dt> 
<dd>Many fonts use old-style figures by default with small caps. Since the default is not specified, it's wise to explicitly supply '<b>-f</b>lnum' or '<b>-f</b>onum'.</dd>
</dl> <h2>BUGS</h2>
<p>See the documentation for <b>--pl</b> above if you have problems running <b>otftotfm</b>'s output through <b>fontinst</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1), <b><a href="/docs/linux/man/1-afm2tfm/">afm2tfm</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-cfftot1/">cfftot1</a></b>(1), <b><a href="/docs/linux/man/1-otfinfo/">otfinfo</a></b>(1), <b><a href="/docs/linux/man/1-t1dotlessj/">t1dotlessj</a></b>(1), <b><a href="/docs/linux/man/1-t1testpage/">t1testpage</a></b>(1), <b><a href="/docs/linux/man/1-ttftotype42/">ttftotype42</a></b>(1), <b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1), <b><a href="/docs/linux/man/1-updmap/">updmap</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i></p>
<p>Adobe Technical Notes #5176, <i>The Compact Font Format Specification</i>, and #5177, <i>The Type 2 Charstring Format</i></p>
<p><i>OpenType Specification</i>, Version 1.4</p>
<p><i>A Directory Structure for TeX Files</i>, http://www.tug.org/tds/</p>
<p><i>Kpathsea: A library for path searching</i>, http://www.tug.org/kpathsea/</p>
<p>Sivan Toledo, <i>Exploiting Rich Fonts</i>, TUGboat 21(2), 2000, http://www.tug.org/TUGboat/Articles/tb21-2/tb67tole.pdf</p>
<p>Michel Goossens, Frank Mittelbach, and Alexander Samarin, <i>The LaTeX Companion</i> (for information on the .fd file format)</p>
<p>Adobe Systems, &quot;Unicode and Glyph Names&quot;. Refers to the glyphlist.txt file used to translate glyph names to Unicode code points. http://partners.adobe.com/public/developer/opentype/index_glyph.html</p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
<p>Thanks to Karl Berry, Marco Kuhlmann, Adam Lindsay, Bruce D'Arcus, Thomas Esser, Claire Connelly, Nelson H.F. Beebe, and Ryuji Suzuki for suggestions, bug reports, and help. Particular thanks to Achim Blumensath and Michael Zedler for suggestions and patches, some of them extensive.</p>
