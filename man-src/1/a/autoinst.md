---

title: "autoinst(1)"
name: "autoinst"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoinst/"
description: "autoinst – wrapper around the LCDF TypeTools, for installing and using OpenType fonts in LaTeX."
---

<p>autoinst – wrapper around the LCDF TypeTools, for installing and using OpenType fonts in LaTeX.</p> <h2>SYNOPSIS</h2>
<p>autoinst -help</p><pre><code>autoinst [options] font(s)</code></pre><h2>DESCRIPTION</h2>
<p>Eddie Kohler's <i>LCDF TypeTools</i> are superb tools for installing OpenType fonts in LaTeX, but they can be hard to use: they need many, often long, command lines and don't generate the <i>fd</i> and <i>sty</i> files LaTeX needs. <b>autoinst</b> simplifies the use of the <i>TypeTools</i> for font installation by generating and executing all commands for <i>otftotfm</i>, and by creating and installing all necessary <i>fd</i> and <i>sty</i> files.</p>
<p>Given a family of font files (in <i>otf</i> or <i>ttf</i> format), <b>autoinst</b> will create several LaTeX font families:</p> <dl> 
<dt>-</dt> 
<dd>Four text families (with lining and oldstyle digits, each in both tabular and proportional variants), all with the following shapes:</dd>
</dl> <dl> 
<dt><i>n</i></dt> 
<dd>Roman (i.e., upright) text</dd> 
<dt><i>it</i>, <i>sl</i></dt> 
<dd>Italic and slanted (sometimes called oblique) text</dd> 
<dt><i>sc</i></dt> 
<dd>Small caps</dd> 
<dt><i>scit</i>, <i>scsl</i></dt> 
<dd>Italic and slanted small caps</dd> 
<dt><i>sw</i></dt> 
<dd>Swash</dd> 
<dt><i>nw</i></dt> 
<dd>&quot;Upright swash&quot;</dd>
</dl>  
<ul> <li>For each T1-encoded text family: a family of TS1-encoded symbol fonts, in roman, italic and slanted shapes.</li> <li>Families with superiors, inferiors, numerators and denominators, in roman, italic and slanted shapes.</li> <li>Families with &quot;Titling&quot; characters; these <i>&quot;... replace the default glyphs</i> <i>with corresponding forms designed specifically for titling.</i> <i>These may be all-capital and/or larger on the body,</i> <i>and adjusted for viewing at larger sizes&quot;</i> (according to the OpenType Specification).</li> <li>An ornament family; also in roman, italic and slanted shapes.</li>
</ul> 
<p>Of course, if your fonts don't contain italics, oldstyle digits, small caps etc., the corresponding shapes and families are not created. In addition, the creation of most families and shapes can be controlled by the user (see &quot;COMMAND-LINE OPTIONS&quot; below).</p>
<p>These families use the <i>FontPro</i> project's naming scheme: <i>&lt;FontFamily&gt;-&lt;Suffix&gt;</i>, where <i>&lt;Suffix&gt;</i> is:</p>
<dl> 
<dt><i>LF</i></dt> 
<dd>proportional (i.e., figures have varying widths) lining figures</dd> 
<dt><i>TLF</i></dt> 
<dd>tabular (i.e., all figures have the same width) lining figures</dd> 
<dt><i>OsF</i></dt> 
<dd>proportional oldstyle figures</dd> 
<dt><i>TOsF</i></dt> 
<dd>tabular oldstyle figures</dd> 
<dt><i>Sup</i></dt> 
<dd>superior characters (note that most fonts have only an incomplete set of superior characters: digits, some punctuation and the letters <i>abdeilmnorst</i>; normal forms are used for other characters)</dd> 
<dt><i>Inf</i></dt> 
<dd>inferior characters; usually only digits and some punctuation, normal forms for other characters</dd> 
<dt><i>Titl</i></dt> 
<dd>Titling characters; see above</dd> 
<dt><i>Orn</i></dt> 
<dd>ornaments</dd> 
<dt><i>Numr</i>, <i>Dnom</i></dt> 
<dd>numerators and denominators</dd>
</dl>
<p>The individual fonts are named <i>&lt;FontName&gt;-&lt;suffix&gt;-&lt;shape&gt;-&lt;enc&gt;</i>, where <i>&lt;suffix&gt;</i> is the same as above (but in lowercase), <i>&lt;shape&gt;</i> is either empty, &quot;sc&quot; or &quot;swash&quot;, and <i>&lt;enc&gt;</i> is the encoding (also in lowercase). A typical name in this scheme would be <i>FiraSans-Light-osf-sc-ly1</i>.</p> <h3>Using the fonts in your LaTeX documents</h3>
<p><b>autoinst</b> generates a style file for using the fonts in LaTeX documents, named <i>&lt;FontFamily&gt;.sty</i>. This style file also loads the <i>fontenc</i> and <i>textcomp</i> packages, if necessary. To use the fonts, add the command &quot;\usepackage{<i>&lt;FontFamily&gt;</i>}&quot; to the preamble of your document.</p>
<p>This style file has a few options:</p>
<dl> 
<dt>&quot;mainfont&quot;</dt> 
<dd>Redefine &quot;\familydefault&quot; to make this font the main font for the document. This is a no-op if the font is installed as a serif font; but if the font is installed as a sanserif or typewriter font, this option saves you from having to redefine &quot;\familydefault&quot; yourself.</dd> 
<dt>&quot;lining&quot;, &quot;oldstyle&quot;, &quot;tabular&quot;, &quot;proportional&quot;</dt> 
<dd>Choose which figure style to use. The defaults are &quot;oldstyle&quot; and &quot;proportional&quot; (if available).</dd> 
<dt>&quot;scale=<i>&lt;factor&gt;</i>&quot;, &quot;scale=MatchLowercase&quot;</dt> 
<dd>Scale the font by <i>&lt;factor&gt;</i>; as an example, &quot;\usepackage[scale=1.05]{<i>&lt;FontFamily&gt;</i>}&quot; will increase the font's size by 5%. The special value &quot;MatchLowercase&quot; may be used to scale the font so that its x-height matches that of the current main font (which is usually Computer Modern Roman, unless you have loaded another font package before this one). The word &quot;scale&quot; may also be spelled as &quot;scaled&quot;.</dd> 
<dt>&quot;medium&quot;, &quot;book&quot;, &quot;text&quot;, &quot;normal&quot;, &quot;regular&quot;</dt> 
<dd>Select the weight that LaTeX will use as the &quot;regular&quot; weight.</dd> 
<dt>&quot;heavy&quot;, &quot;black&quot;, &quot;extrabold&quot;, &quot;demibold&quot;, &quot;semibold&quot;, &quot;bold&quot;</dt> 
<dd>Select the weight that LaTeX will use as the &quot;bold&quot; weight.</dd>
</dl>
<p>The default here is not to change LaTeX's default, i.e. use the &quot;m&quot; and &quot;b&quot; weights.</p>
<p>The style file will also try to load the <i>figureversions</i> package (on CTAN), which gives easy access to various font shapes and styles. Using the machinery set up by <i>figureversions</i>, the generated style file defines a number of commands (which take the text to be typeset as argument) and declarations (which don't take arguments, but affect all text up to the end of the current group) to access titling, superior and inferior characters:</p>

<pre>    DECLARATION     COMMAND         SHORT FORM OF COMMAND
    \tlshape        \texttitling    \texttl
    \supfigures     \textsuperior   \textsup, \textsu
    \inffigures     \textinferior   \textinf, \textin
</pre>
<p>Finally, the style file redefines Latex's &quot;\textsuperscript&quot; and &quot;\textsubscript&quot; commands to use the fonts' superior and inferior figures, and modifies Latex's footnote mechanism to use &quot;\textsuperscript&quot; instead of reduced-size numerals from the regular text font. The old versions of these commands are still available as &quot;\textsuperscript*&quot; and &quot;\textsubscript*&quot;.</p>
<p>There are no commands for accessing the numerator and denominator fonts; these can be selected using <i>figureversions</i>' standard commands, e.g., &quot;\fontfigurestyle{numerator}\selectfont&quot;.</p>
<p>Once again: all these commands are only generated for existing shapes and number styles; no commands are generated for shapes and styles that are missing from your fonts. Note that all these commands are built on top of <i>figureversions</i>; if that package cannot be found, you're limited to using lower-level commands from standard NFSS (&quot;\fontfamily&quot;, &quot;\fontseries&quot;, &quot;\fontshape&quot; etc.).</p>
<p>By default, <b>autoinst</b> generates text fonts with OT1, LY1 and T1 encodings, and the generated style files use T1 as the default text encoding. Other encodings can be chosen using the <i>-encoding</i> option (see &quot;COMMAND-LINE OPTIONS&quot; below).</p> <h3>Maths</h3>
<p>This is an experimental feature; <b>USE AT YOUR OWN RISK!</b> Test the results thoroughly before using them in real documents, and be warned that future versions of <b>autoinst</b> may introduce incompatible changes.</p>
<p>The <i>-math</i> option tells <b>autoinst</b> to generate basic math fonts. When enabled, the generated style file defines a few extra options to access these math fonts:</p>
<dl> 
<dt>&quot;math&quot;</dt> 
<dd>Use these fonts for the maths in your document.</dd> 
<dt>&quot;mathlining&quot;, &quot;matholdstyle&quot;, &quot;mathtabular&quot;, &quot;mathproportional&quot;</dt> 
<dd>Choose which figure style and alignment to use in maths. The defaults are &quot;mathlining&quot; and &quot;mathtabular&quot;.</dd> 
<dt>&quot;mathcal&quot;</dt> 
<dd>Use the swash characters from these fonts as the &quot;\mathcal&quot; alphabet. (This option will only exist if your fonts actually contain both swash characters and a &quot;swsh&quot; feature to access them).</dd> 
<dt>&quot;nomathgreek&quot;</dt> 
<dd>Don't redeclare greek letters in math.</dd> 
<dt>&quot;math-style=<i>&lt;style&gt;</i>&quot;</dt> 
<dd>Choose the &quot;math style&quot; to use. With &quot;math-style=ISO&quot;, all latin and greek letters in math are italic; with &quot;math-style=TeX&quot; (the default), uppercase greek is upright; with &quot;math-style=french&quot;, all greek as well as uppercase latin is upright; and with &quot;math-style=upright&quot; all letters are upright.</dd> 
<dt>&quot;scriptscale=<i>&lt;scale&gt;</i>&quot;</dt> 
<dd>By default, Latex loads fonts for the &quot;script&quot; and &quot;scriptscript&quot; styles at 70% and 50% of the text font size. For many text fonts, this is too small and hurts readability. This option scales the &quot;script&quot; style by a factor of <i>scale</i> and the &quot;scriptscript&quot; style by the square of that. The default value is 1.1, which loads the &quot;script&quot; and &quot;scriptscript&quot; styles at a more readable 77% and 60.5%, respectively. To use Latex's defaults, use &quot;scriptscale=1.0&quot;.</dd>
</dl>
<p>The style file also defines commands &quot;\up...&quot; and &quot;\it...&quot; to access upright and italic greek characters regardless of the chosen math style: &quot;\upGamma&quot;, &quot;\upalpha&quot;, &quot;\itDelta&quot;, &quot;\itbeta&quot; etc.</p>
<p>Note that this &quot;math&quot; option only affects digits, latin and greek letters, plus a few basic punctuation characters; all other mathematical symbols, operators, delimiters etc. are left as they were before. If you don't want to use TeX's default versions of those symbols, load another math package (such as <i>mathdesign</i> or <i>newtxmath</i>) before loading the <b>autoinst</b>-generated style file.</p>
<p>Finally, note that <b>autoinst</b> doesn't check if your fonts actually contains all of the required characters; it just assumes that they do and sets up the style file accordingly. Even if your fonts do contain greek, characters such as &quot;\varepsilon&quot; may be missing. You may also find that some glyphs <i>are</i> present in your fonts, but don't work well in equations or don't match other symbols; edit the generated style file to remove the declarations of these offending characters. Once again: test the results before using them! If the characters themselves are fine but spaced too tightly, you may try increasing the side bearings in math fonts with the <i>-mathspacing</i> option (see below), e.g. &quot;-mathspacing=50&quot;.</p> <h3>NFSS codes</h3>
<p>LaTeX's New Font Selection System (NFSS) identifies fonts by a combination of family, series (the concatenation of weight and width), shape and size. <b>autoinst</b> parses the font's metadata to determine these parameters. When this fails (usually because the font family contains uncommon weights, widths or shapes), <b>autoinst</b> ends up with multiple fonts having the same values for these font parameters; such fonts cannot be used in NFSS, since there's no way distinguish them. When <b>autoinst</b> detects such a situation, it will print an error message and abort. If that happens, either rerun <b>autoinst</b> on a smaller set of fonts, or add the missing widths, weights and shapes to the tables @WIDTH, @WEIGHT and %SHAPE in the source code. Please also send a bug report (see AUTHOR below).</p>
<p>The mapping of shapes to NFSS codes is done using the following table:</p>

<pre>    SHAPE                               CODE
    --------------------------------    ----
    Roman, Upright                      n
    Italic                              it
    Oblique, Slant(ed), Incline(d)      sl
</pre>
<p>(<i>Exception:</i> Adobe Silentium Pro contains two Roman shapes; we map the first of these to &quot;n&quot;, for the second one we (ab)use the &quot;it&quot; code as this family doesn't contain an Italic shape.)</p>
<p>For weights and widths, <b>autoinst</b> tries to the standard NFSS codes (ul, el, l, sl, m, sb, b, eb and ub for weights; uc, ec, c, sc, m, sx, x, ex and ux for widths) as much as possible. Of course, not all 81 combinations of these NFSS weights and widths will map to existing fonts; and conversely it may not be possible to assign every existing font a unique code in a sane way (especially for the weights, some font families offer more variants than NFSS's codes can handle; e.g., Fira Sans contains fifteen different weights!). Therefore every font is also assigned a &quot;series&quot; name that is the concatenation of its weight and width, after expanding any abbreviations and converting to lowercase. A font of &quot;Cond&quot; width and &quot;Ultra&quot; weight will then be known as &quot;ultrablackcondensed&quot;.</p>
<p>The exact mapping between fonts and NFSS codes can be found in the log file and in the generated <i>fd</i> files (you may want to run <b>autoinst</b> with the <i>-dryrun</i> option to check the chosen mapping beforehand). The <i>-nfssweight</i> and <i>-nfsswidth</i> command-line options can be used to finetune the mapping between NFSS codes and fonts.</p>
<p>To access specific weights or widths, one can always use the &quot;\fontseries&quot; command with the full series name (i.e., &quot;\fontseries{demibold}\selectfont&quot;).</p>
<p><b>autoinst</b> will print a message for each weight and width that could not be mapped to a standard NFSS code.</p> <h3>Ornaments</h3>
<p><b>autoinst</b> provides a best-effort interface to access ornament characters. The OpenType specification offers two ways for fonts to implement ornaments: one way is to map them to the lowercase ASCII letters, the other is to define them as alternates for the &quot;bullet&quot; character. Ornaments of the first type can be used from Latex without problem, but ornaments implemented in the second way cannot easily be used from Latex (at least not generically; it may be done by creating font-specific encoding files).</p>
<p>Unfortunately, there is no way to tell which of these alternatives a font uses; <b>autoinst</b> just assumes that the font maps ornaments to lowercase ASCII and creates an OT1-encoded font that hopefully contains the ornaments, plus a &quot;\textornament&quot; command to access them. That command takes one argument: the slot number of the ornament. E.g., to access the ornament at the position of &quot;a&quot; (hexadecimal 0x61), use &quot;\textornament{&quot;61}&quot;.</p>
<p>To see which ornaments a font contains (and at which positions), run LaTeX on the file <i>nfssfont.tex</i> (which is included in any standard LaTeX installation), supply the name of the ornament font (i.e., &quot;Garamontio-Regular-orn-u&quot;) and give the command &quot;\table\bye&quot;; this will create a table of all glyphs in that font. If this table shows no ornaments, your font unfortunately handles ornaments in a non-Latex-compatible (or at least non-<b>autoinst</b>-compatible) way.</p>
<p>As a final caveat, note that even when your font does handle ornaments in a Latex-compatible way, it may very well map them to other characters (such as digits or punctuation) instead of lowercase ASCII.</p> <h2>WARNINGS AND CAVEATS</h2> <h3>OpenType fonts and licensing issues</h3>
<p>Since <i>pdfTeX</i> cannot subset otf-flavoured OpenType fonts, <i>otftotfm</i> will convert such fonts to Type1 (pfb) format. However, many fonts (at least those licensed under the SIL Open Font License) do not allow redistributing such converted versions under their original name.</p>
<p>In order to try to meet such licensing requirements, <b>autoinst</b> provides a <i>-t1suffix</i> command-line option that appends a suffix to the names (both the filename and the internal fontname) of all generated Type1 fonts; see &quot;COMMAND-LINE OPTIONS&quot; below.</p>
<p>Please note that I am not a lawyer and do not guarantee that this suffix is sufficient to meet the license's requirements. When in doubt, consult a real lawyer!</p> <h3>Sorry, LIGTABLE too long for me to handle</h3>
<p>The LIGTABLE in TeX's <i>tfm</i> files, which contains a font's ligatures and kerning pairs, is limited to about 32,500 entries (2^15 - 256). If the number of ligatures plus kerns in a font is higher than that limit, <i>pltotf</i> and <i>vptovf</i> will complain loudly and ignore the excess entries. This happens at least with Adobe's Source Serif 4 and Minion 3 font families. Even when <i>pltotf</i> and <i>vptovf</i> don't warn about the LIGTABLE's size, you may still find that <i>pdftex</i> crashes with a &quot;Bad metric (TFM) file&quot; error. The best way to handle this situation is to use <b>autoinst</b>'s &quot;-extra&quot; option to raise <i>otftotfm</i>'s value for the &quot;--min-kern&quot; parameter, which causes it to ignore small kerning pairs: &quot;-extra='--min-kern=6.0'&quot;. Finding a working value for the &quot;--min-kern&quot; parameter may require some trial and error.</p> <h3>A note for MiKTeX users</h3>
<p>Automatically installing the fonts into a suitable TEXMF tree (as <b>autoinst</b> tries to do by default) only works for TeX-installations that use the <i>kpathsea</i> library; with TeX distributions that implement their own directory searching, such as MiKTeX, <b>autoinst</b> will complain that it cannot find the <i>kpsewhich</i> program and move all generated files into a subdirectory &quot;autoinst_output/&quot; of the current directory. If you use such a TeX distribution, you should either move these files to their correct destinations by hand, or use the <i>-target</i> option (see &quot;COMMAND-LINE OPTIONS&quot; below) to manually specify a TEXMF tree.</p>
<p>Also, some OpenType fonts contain so many kerning pairs that the resulting <i>pl</i> and <i>vpl</i> files are too big for MiKTeX's <i>pltotf</i> and <i>vptovf</i>; the versions that come with W32TeX (<i>http://www.w32tex.org</i>) and TeXLive (<i>http://tug.org/texlive</i>) don't seem to have this problem.</p> <h3>A note for MacTeX users</h3>
<p>By default, <b>autoinst</b> will try to install all generated files into the $TEXMFLOCAL tree; when this directory isn't user-writable, it will use the $TEXMFHOME tree instead. Unfortunately, MacTeX's version of &quot;updmap-sys&quot; doesn't search in $TEXMFHOME, and hence MacTeX will not find the new fonts.</p>
<p>To remedy this, either run <b>autoinst</b> as root (so that it can install everything into $TEXMFLOCAL) or manually run &quot;updmap -user&quot; to tell TeX about the files in $TEXMFHOME. This latter option does, however, come with some caveats; see <i>https://tug.org/texlive/scripts-sys-user.html</i>.</p> <h2>COMMAND-LINE OPTIONS</h2>
<p><b>autoinst</b> tries hard to do The Right Thing (TM) by default, so you usually won't need these options; but most aspects of its operation can be fine-tuned if you want to.</p>
<p>You may use either one or two dashes before options, and option names may be shortened to a unique prefix (e.g., <b>-encoding</b> may be abbreviated to <b>-enc</b> or even <b>-en</b>, but <b>-e</b> is ambiguous (it may mean either <b>-encoding</b> or <b>-extra</b>)).</p> <h3>General options</h3>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a (relatively) short help text and exit.</dd> 
<dt><b>-dryrun</b></dt> 
<dd>Don't generate output; just parse input fonts and write the results to the log file.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Add more details to the log file.</dd> 
<dt><b>-version</b></dt> 
<dd>Print <b>autoinst</b>'s version number and exit.</dd>
</dl> <h3>Font creation options</h3>
<dl> 
<dt><b>-encoding</b>=<i>encoding[,encoding]</i></dt> 
<dd>Generate the specified encoding(s) for the text fonts. Multiple encodings may be specified as a comma-separated list (without spaces!); the default choice of encodings is &quot;OT1,LY1,T1&quot;. <p>For each encoding argument, <b>autoinst</b> will first check if it is the filename of an encoding file, and if found it will use that; otherwise the argument is assumed to be the name of one of the built-in encodings. If the argument is a filename, <b>autoinst</b> will define the font with an NFSS encoding equal to the filename (minus a &quot;.enc&quot; extension), except when the filename starts with &quot;U_&quot;; in that case the NFSS encoding will be &quot;U&quot; and the part after &quot;U_&quot; will be used as the &quot;enc&quot; part of the name of the generated font.</p> <p>Currently <b>autoinst</b> comes with built-in support for the OT1, T1/TS1, LY1, T2A/B/C, T3/TS3, T4, T5, LGR, CS, L7X and QX encodings. (The corresponding files are called <i>fontools_ot1.enc</i> etc., to avoid name clashes with other packages; the <i>fontools_</i> prefix may be omitted.)</p> </dd> 
<dt><b>-ts1</b>/<b>-nots1</b></dt> 
<dd>Control the creation of TS1-encoded fonts. The default is <b>-ts1</b> if the text encodings (see <i>-encoding</i> above) include T1, <b>-nots1</b> otherwise.</dd> 
<dt><b>-lining</b>/<b>-nolining</b></dt> 
<dd>Control the creation of fonts with lining figures. The default is <b>-lining</b>.</dd> 
<dt><b>-oldstyle</b>/<b>-nooldstyle</b></dt> 
<dd>Control the creation of fonts with oldstyle figures. The default is <b>-oldstyle</b>.</dd> 
<dt><b>-proportional</b>/<b>-noproportional</b></dt> 
<dd>Control the creation of fonts with proportional figures. The default is <b>-proportional</b>.</dd> 
<dt><b>-tabular</b>/<b>-notabular</b></dt> 
<dd>Control the creation of fonts with tabular figures. The default is <b>-tabular</b>.</dd> 
<dt><b>-smallcaps</b>/<b>-nosmallcaps</b></dt> 
<dd>Control the creation of small caps fonts. The default is <b>-smallcaps</b>.</dd> 
<dt><b>-swash</b>/<b>-noswash</b></dt> 
<dd>Control the creation of swash fonts. The default is <b>-swash</b>.</dd> 
<dt><b>-titling</b>/<b>-notitling</b></dt> 
<dd>Control the creation of titling families. The default is <b>-titling</b>.</dd> 
<dt><b>-superiors</b>/<b>-nosuperiors</b></dt> 
<dd>Control the creation of fonts with superior characters. The default is <b>-superiors</b>.</dd> 
<dt><b>-inferiors</b> [ = <b>none</b> | <b>auto</b> | <b>subs</b> | <b>sinf</b> | <b>dnom</b> ]</dt> 
 
<dt><b>-noinferiors</b></dt> 
<dd>The OpenType standard defines several kinds of digits that might be used as inferiors or subscripts: &quot;Subscripts&quot; (OpenType feature &quot;subs&quot;), &quot;Scientific Inferiors&quot; (&quot;sinf&quot;), and &quot;Denominators&quot; (&quot;dnom&quot;). This option allows the user to determine which of these styles <b>autoinst</b> should use for the inferior characters. Alternatively, the value &quot;auto&quot; tells <b>autoinst</b> to use the first value in &quot;sinf&quot;, &quot;subs&quot; or &quot;dnom&quot; that is supported by the font. Saying just <b>-inferiors</b> is equivalent to <b>-inferiors=auto</b>; otherwise the default is <b>-noinferiors</b>. <p><i>If you specify a style of inferiors that isn't present in the font,</i> <i></i><b><i>autoinst</i></b><i> will fall back to its default behaviour of not creating fonts</i> <i>with inferiors at all; it won't try to substitute one of the other styles.</i></p> </dd> 
<dt><b>-fractions</b>/<b>-nofractions</b></dt> 
<dd>Control the creation of fonts with numerators and denominators. The default is <b>-nofractions</b>.</dd> 
<dt><b>-ligatures</b>/<b>-noligatures</b></dt> 
<dd>Some fonts contain glyphs for the standard f-ligatures (ff, fi, fl, ffi, ffl), but don't provide a &quot;liga&quot; feature to access these. This option tells <b>autoinst</b> to add extra &quot;LIGKERN&quot; rules to the generated fonts to enable the use of these ligatures. The default is <b>-ligatures</b>, except for typewriter fonts. <p>Specify <b>-noligatures</b> to disable generation of ligatures even for fonts that do contain a &quot;liga&quot; feature.</p> </dd> 
<dt><b>-ornaments</b>/<b>-noornaments</b></dt> 
<dd>Control the creation of ornament fonts. The default is <b>-ornaments</b>.</dd> 
<dt><b>-serif</b>/<b>-sanserif</b>/<b>-typewriter</b></dt> 
<dd>Install the font as a serif, sanserif or typewriter font, respectively. This changes how you access the font in LaTeX: with &quot;\rmfamily&quot;/&quot;\textrm&quot;, &quot;\sffamily&quot;/&quot;\textsf&quot; or &quot;\ttfamily&quot;/&quot;\texttt&quot;. <p>Installing the font as a typewriter font will cause two further changes: it will - by default - turn off the use of f-ligatures (though this can be overridden with the <i>-ligatures</i> option), and it will disable hyphenation for this font. This latter effect cannot be re-enabled in <b>autoinst</b>; if you want typewriter text to be hyphenated, use the <i>hyphenat</i> package.</p> <p>If none of these options is specified, <b>autoinst</b> tries to guess: if the font's filename contains the string &quot;mono&quot; or if the field &quot;isFixedPitch&quot; in the font's &quot;post&quot; table is True, it will select <b>-typewriter</b>; else if the filename contains &quot;sans&quot; it will select <b>-sanserif</b>; otherwise it will opt for <b>-serif</b>.</p> </dd> 
<dt><b>-math</b></dt> 
<dd>Tells <b>autoinst</b> to create basic math fonts (see above).</dd> 
<dt><b>-mathspacing</b>=<i>amount</i></dt> 
<dd>Letterspace each character in the math fonts by <i>amount</i> units, where 1000 units equal one em. In my opinion, many text fonts benefit from letterspacing by 50 to 100 units when used in maths; some fonts need even more. Use your own judgement!</dd>
</dl> <h3>Output options</h3>
<dl> 
<dt><b>-t1suffix</b> [ = <i>SUFFIX</i> ]</dt> 
<dd>Tell <b>autoinst</b> to modify the fontnames of all generated Type1-fonts, by adding <i>SUFFIX</i> to the family name. If you use this option without specifying a <i>SUFFIX</i> value, <b>autoinst</b> will use the value &quot;PS&quot;. The default behaviour when this option is not given is to not modify fontnames at all. <p>See also &quot;OpenType fonts and licensing issues&quot; in &quot;WARNINGS AND CAVEATS&quot; above.</p> </dd> 
<dt><b>-target</b>=<i>DIRECTORY</i></dt> 
<dd>Install all generated files into the TEXMF tree at <i>DIRECTORY</i>. <p>By default, <b>autoinst</b> searches the $TEXMFLOCAL and $TEXMFHOME trees and installs all files into the first user-writable TEXMF tree it finds. If <b>autoinst</b> cannot find such a user-writable directory (which shouldn't happen, since $TEXMFHOME is supposed to be user-writable) it will print a warning message and put all files into the subdirectory &quot;autoinst_output/&quot; of the current directory. It's then up to the user to move the generated files to a better location and update all relevant databases (usually by calling <i>texhash</i> and <i>updmap</i>).</p> </dd> 
<dt><b>-vendor</b>=<i>VENDOR</i></dt> 
 
<dt><b>-typeface</b>=<i>TYPEFACE</i></dt> 
<dd>These options are equivalent to <i>otftotfm</i>'s <i> --vendor</i> and <i> --typeface</i> options: they change the &quot;vendor&quot; and &quot;typeface&quot; parts of the names of the subdirectories in the TEXMF tree where generated files will be stored. The default values are &quot;lcdftools&quot; and the font's FontFamily name. These options change <i>only</i> directory names, not the names of any generated files.</dd> 
<dt><b>-logfile</b>=<i>filename</i></dt> 
<dd>Write log data to <i>filename</i> instead of the default <i>&lt;fontfamily&gt;.log</i>. If the file already exists, <b>autoinst</b> appends to it; it doesn't overwrite an existing file.</dd>
</dl> <h3>Specialist options</h3>
<dl> 
<dt><b>-defaultlining</b>/<b>-defaultoldstyle</b></dt> 
 
<dt><b>-defaulttabular</b>/<b>-defaultproportional</b></dt> 
<dd>Tell <b>autoinst</b> which figure style is the current font family's default (i.e., which figures you get when you don't specify any OpenType features). <p><i>Don't use these options unless you are certain you need them!</i> They are only needed for fonts that don't provide OpenType features for their default figure style; and even in that case, <b>autoinst</b>'s default values (<b>-defaultlining</b> and <b>-defaulttabular</b>) are usually correct.</p> </dd> 
<dt><b>-nfssweight</b>=&quot;<i>code</i>=<i>weight</i>&quot;</dt> 
 
<dt><b>-nfsswidth</b>=&quot;<i>code</i>=<i>width</i>&quot;</dt> 
<dd>Map the NFSS code <i>code</i> to the given weight or width, overriding the built-in tables. Each of these options may be given multiple times, to override more than one NFSS code. Example: to map the &quot;ul&quot; code to the &quot;Thin&quot; weight, use &quot;-nfssweight=&quot;ul=thin&quot;&quot;. To inhibit the use of the &quot;ul&quot; code completely, use &quot;-nfssweight=&quot;ul=&quot;&quot;.</dd> 
<dt><b>-opticalsizes</b>=&quot;<i>pattern</i>=<i>min</i>-<i>max</i> [, <i>pattern</i>=<i>min</i>-<i>max</i> ...]&quot;</dt> 
<dd>Manually set or override the fonts' optical size information. If a font's filename matches <i>pattern</i>, its optical size information will be set to the range <i>min</i>-<i>max</i> (both given in points). The lower bound <i>min</i> is included in the range, the upper bound <i>max</i> isn't. Empty values for <i>min</i> and <i>max</i> are interpreted as zero and infinity, respectively. Multiple optical size range specifications must be separated by commas. <p>Example:</p>  <pre>   autoinst \
       -opticalsizes=&quot;9pt=0-25,72pt=25-100,144pt=100-&quot; \
       Fraunces9pt-Regular.otf \
       Fraunces72pt-Regular.otf \
       Fraunces144pt-Regular.otf
    </pre> <p>The <i>pattern</i> can be any string that is valid in filenames and LaTeX fontnames. A default size range can be specified with an empty pattern:</p>  <pre>    -opticalsize=&quot;Capt=-8.4,=8.4-13,Subh=13-19.9,Disp=19.9-&quot;
    </pre> <p>Patterns are tested in descending order of pattern length and the first match wins, though <b>autoinst</b> will warn if it finds multiple matching patterns (except for the empty pattern).</p> <p>If a font's filename does not contain any of the given patterns, the optical size data in the font's &quot;OS/2&quot; table (if any) will be used.</p> <p><b>autoinst</b> will adjust size ranges so that there are no gaps; e.g. a set of ranges 5-7, 9-14 and 18-72 will be adjusted to 0-7, 7-14 and 14-infinity. Empty or overlapping ranges are an error.</p> <p>In some font families, the optical size name is part of the family name; e.g., Fraunces in fact consists of three separate families &quot;Fraunces 9pt&quot;, &quot;Fraunces 72pt&quot; and &quot;Fraunces 144pt&quot;. When given the <i>-opticalsizes</i> option, <b>autoinst</b> will try to remove the optical size names (i.e., <i>pattern</i>) from the family name, so that all fonts will be installed as a single LaTeX family. Note that Literata (and maybe other fonts as well) has filenames like &quot;Literata_24pt-Regular.ttf&quot; but family names like &quot;Literata 24pt&quot;; in this case the <i>pattern</i> &quot;24pt&quot; will be removed from the family name, but the <i>pattern</i> &quot;_24pt&quot; will not, since the underscore doesn't match.</p> <p>If the transition size between two fonts with design sizes <i>S</i> and <i>L</i> is unknown, sqrt(<i>S</i> * <i>L</i>) might be a good starting value.</p> </dd> 
<dt><b>-extra</b>=<i>extra options</i></dt> 
<dd>Pass <i>extra options</i> to the commands for <i>otftotfm</i>. To prevent <i>extra options</i> from accidentily being interpreted as options to <b>autoinst</b>, they should be properly quoted.</dd> 
<dt><b>-manual</b></dt> 
<dd>Manual mode; for users who want to post-process the generated files and commands. By default, <b>autoinst</b> immediately executes all <i>otftotfm</i> commands it generates; in manual mode, these are instead written to a file <i>autoinst.bat</i>. Furthermore it tells <i>otftotfm</i> to generate human readable (and editable) <i>pl/vpl</i> files instead of the default <i>tfm/vf</i> ones, and to place all generated files in a subdirectory &quot;./autoinst_output/&quot; of the current directory, rather than install them into your TeX installation. <p>When using this option, you need to execute the following manual steps after <b>autoinst</b> has finished:</p> </dd>
</dl> <dl> 
<dt>- run <i>pltotf</i> and <i>vptovf</i> on the generated <i>pl</i> and <i>vf</i> files, to convert them to <i>tfm/vf</i> format;</dt> 
 
<dt>- move all generated files to a proper TEXMF tree, and, if necessary, update the filename database;</dt> 
 
<dt>- tell TeX about the new <i>map</i> file (usually by running &quot;updmap&quot; or similar).</dt> 

</dl> <p>Note that some options (<i>-target</i>, <i>-vendor</i> and <i>-typeface</i>) are meaningless, and hence ignored, in manual mode.</p>
<p>Also note that fontname modification doesn't happen in manual mode.</p> <dl> 
<dt><b>-nofigurekern</b></dt> 
<dd>Some fonts provide kerning pairs for tabular figures. This is very probably not what you want (e.g., numbers in tables won't line up exactly). This option adds extra <i> --ligkern</i> options to the commands for <i>otftotfm</i> to suppress such kerns. Note that this option leads to very long commands (it adds one hundred <i> --ligkern</i> options), which may cause problems on some systems; hence it is not active by default.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Eddie Kohler's <b>TypeTools</b> and <b>T1Utils</b> (<i>http://www.lcdf.org/type</i>).</p>
<p><b>Perl</b> can be obtained from <i>http://www.perl.org</i>; it is included in most Linux distributions. For Windows, try ActivePerl (<i>http://www.activestate.com</i>) or Strawberry Perl (<i>http://strawberryperl.com</i>).</p>
<p><b>LuaTeX</b> (<i>http://www.luatex.org</i>) and <b>XeTeX</b> (<i>http://www.tug.org/xetex</i>) are Unicode-aware TeX engines that can use OpenType fonts directly, without any (La)TeX-specific support files.</p>
<p>The <b>FontPro</b> project (<i>https://github.com/sebschub/FontPro</i>) offers very complete LaTeX support (even for typesetting maths) for Adobe's Minion Pro, Myriad Pro and Cronos Pro font families.</p> <h2>AUTHOR</h2>
<p>Marc Penninga (<i>marcpenninga@gmail.com</i>)</p>
<p>When sending a bug report, please give as much relevant information as possible; this usually includes (but may not be limited to) the log file (please add the <i>-verbose</i> command-line option, for extra info). If you see any error messages, please include these <i>verbatim</i>; don't paraphase.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2026 Marc Penninga.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version. A copy of the text of the GNU General Public License is included in the <i>fontools</i> distribution; see the file <i>GPLv2.txt</i>.</p> <h2>DISCLAIMER</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>VERSION</h2>
<p>This document describes <b>autoinst</b> version 20260706.</p> <h2>RECENT CHANGES</h2>
<p>(See the source for the full story, all the way back to 2005.)</p>
<dl> 
<dt><i>2026-07-06</i></dt> 
<dd>Yea another bugfix: the &quot;Facit&quot; family was split into &quot;Fac&quot; and &quot;Facit&quot;.</dd> 
<dt><i>2026-05-29</i></dt> 
<dd>Small bugfix.</dd> 
<dt><i>2026-04-22</i></dt> 
<dd>Several additions and bugfixes (reports and patches by Chris Spiel):</dd>
</dl> <dl> 
<dt>- Added the &quot;-opticalsizes&quot; option</dt> 
 
<dt>- Log all weights and widths that could not be mapped to standard NFSS &quot;series&quot; codes</dt> 
 
<dt>- Bugfix: fontnames starting with &quot;ITC&quot; would be parsed as &quot;italic&quot;</dt> 

</dl> 
<dl> 
<dt><i>2026-04-01</i></dt> 
<dd>Added the &quot;extlight&quot; weight to the font info parsing (reported by Chris Spiel).</dd> 
<dt><i>2026-02-10</i></dt> 
<dd>Generated style files now use the <i>figureversions</i> package to access superior and inferior figures and fractions, instead of the (deprecated) <i>fontaxes</i> package. Added the <i>scriptscale</i> option to the generated style file. When creating math fonts, we use the font's &quot;mgrk&quot; feature, if present. Fixed a few obscure bugs.</dd>
</dl>
