---

title: "makejvf(1)"
name: "makejvf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makejvf/"
description: "makejvf – Make Japanese VF file from Japanese TeX TFM file"
---

<p>makejvf – Make Japanese VF file from Japanese TeX TFM file</p> <h2>SYNOPSIS</h2>
<pre><code>makejvf [&lt;options&gt;] &lt;TeX TFM
    file&gt; &lt;PS font TFM&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>makejvf</b> is a tool to generate Japanese VF file from Japanese TeX TFM (JFM) file for use with dvips.</p>
<dl> 
<dt>When processing Japanese texts, pTeX refers to JFM (min10.tfm, jis.tfm etc.), which includes definitions of some different character widths and metric glue/kerns. For most punctuations and quotation marks, the character widths are truncated to less than 1 zw (zenkaku-width; the width of ordinary Kanji characters), and metric glue/kerns are inserted as a substitute.</dt> 
 
<dt>On the other hand, in Japanese PS fonts, all punctuations and quotation marks have the same character widths as ordinary Kanji characters. For this reason, when dvips processes the resulting DVI, these characters have to be shifted to the left by the amount of glue/kerns inserted.</dt> 
 
<dt>To achieve this, Virtual fonts (VF) and PS TFM files are required; When VF contains the commands of shifting characters, PS font TFM can have the exact character widths of PS fonts.</dt> 
 
<dt>The program <b>makejvf</b> can be used for this purpose. It inputs a pTeX JFM file (referred to as &lt;<i>TeX TFM file</i>&gt; in <b>SYNOPSIS</b> above), and outputs a corresponding VF file (with the same basename as &lt;<i>TeX TFM file</i>&gt;) and a JFM file for a PS font JFM file (&lt;<i>PS font TFM</i>&gt; above).</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Condensed (&quot;Cho-tai&quot;) mode.</dd> 
<dt><b>-K</b> &lt;<i>PS-TFM</i>&gt;</dt> 
<dd>Map Kana (more exactly, non-Kanji) characters to another PS font JFM named &lt;<i>PS-TFM</i>&gt;.</dd> 
<dt><b>-b</b> &lt;<i>integer</i>&gt;</dt> 
<dd>Base line shift amount; the <i>integer</i> represents a relative value, using the character height as a base of 1000. When a positive integer is specified, the characters are lowered. When a negative integer is specified, the characters are raised.</dd> 
<dt><b>-m</b></dt> 
<dd>Replace single/double quotation marks (', '') with single/double prime quotation marks (so-called &quot;minute&quot;) in vertical writing. The replacement is realized by manipulating glyphs of prime and double prime (JIS 0x216C and 0x216D; Unicode U+2032 and U+2033), <i>not</i> by putting actual glyphs designed for quotation marks (Unicode U+301D and U+301E/U+301F).</dd> 
<dt><b>-a</b> &lt;<i>AFMfile</i>&gt;</dt> 
<dd>Name of the input AFM file used for Kana-tsume mode. This option is unsupported.</dd> 
<dt><b>-k</b> &lt;<i>integer</i>&gt;</dt> 
<dd>Kana-tsume (narrower spaces between Kana characters) margin amount; the <i>integer</i> represents a relative value, using the character width as a base of 1000. This option should be accompanied with <b>-a</b> option. This option is unsupported.</dd> 
<dt><b>-i</b></dt> 
<dd>Start mapped font ID from No. 0 in output VF (by default, makejvf defaults to No. 1).</dd> 
<dt><b>-e</b></dt> 
<dd>Enhanced mode; the horizontal shift amount is determined from the glue/kern table of input JFM file.</dd> 
<dt>By default, <b>makejvf</b> uses the hard-coded value as the horizontal shift amount, which is (mostly) optimized for Japanese fonts. When enhanced mode (option <b>-e</b>) is enabled, the shift amount is determined from the input pTeX TFM (JFM) file, which is likely to output most suitable VF for the JFM.</dt> 
 
<dt>For most standard Japanese JFM (like jis.tfm and its derivatives), the output VFs from both modes will have no significant difference. For simplified/traditional Chinese JFM (like upschrm-h.tfm and uptchrm-h.tfm), the output VF from enhanced mode will be better. For min10.tfm and its derivatives, enhanced mode should <i>never</i> be enabled, since the characterization in min10.tfm is non-standard.</dt> 
 
<dt><b>-t</b> &lt;<i>CNFfile</i>&gt;</dt> 
<dd>Use &lt;<i>CNFfile</i>&gt; as a configuration file.</dd> 
<dt><b>-O</b></dt> 
<dd>Omit entries in VF for characters with default metric. This option is not allowed to be used with the option <b>-t</b>.</dd> 
<dt><b>-u</b> &lt;<i>Charset</i>&gt;</dt> 
<dd>UCS mode. Available charsets are: gb (GB = Simplified Chinese), cns (CNS = Traditional Chinese), ks (KS = Korean), jis (JIS = Japanese), jisq (JIS quote only), custom (user-defined CHARSET from &lt;CNFfile&gt;; see <b>CONFIGURATION FILE FORMAT</b> section).</dd> 
<dt>Options below are effective only in UCS mode:</dt> 
 
<dt><b>-J</b> &lt;<i>PS-TFM</i>&gt;</dt> 
<dd>Map single/double quote to another JIS-encoded PSfont TFM.</dd> 
<dt><b>-U</b> &lt;<i>PS-TFM</i>&gt;</dt> 
<dd>Map single/double quote to another UCS-encoded PSfont TFM.</dd> 
<dt><b>-3</b></dt> 
<dd>Use set3, that is, enable non-BMP characters support (with UCS mode). By default <b>makejvf</b> does not output &gt;=U+10000, to reduce file size and to avoid problems with old DVI drivers. Recent versions of dvipdfmx and others can handle VF with &gt;=U+10000 (= set3 in DVI language), therefore <b>-3</b> might be helpful.</dd> 
<dt><b>-H</b></dt> 
<dd>Use half-width Katakana.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>If you want to use min10 as Ryumin-Light-H, run</dt> 
<dd>makejvf min10.tfm rml</dd> 
<dt>This generates min10.vf and rml.tfm. Put these files in an appropriate directory under TEXMF tree, and add the following line to psfonts.map.</dt> 
<dd>rml Ryumin-Light-H</dd>
</dl> <h2>CONFIGURATION FILE FORMAT</h2>
<dl> 
<dt>With <b>-t</b> option, you can give <b>makejvf</b> a custom settings for generating VF. The syntax is:</dt> 
<dd> <p> <br/> % comment line <br/> MOVE	&lt;code&gt;	&lt;right&gt;	&lt;down&gt;</p> <p> <br/> REPLACE	&lt;code&gt;	&lt;new code&gt; <br/> CHARSET	&lt;code&gt;,&lt;code&gt;,&lt;code&gt;..&lt;code&gt;,&lt;code&gt;, <br/> +	&lt;code&gt;,&lt;code&gt;..&lt;code&gt;</p>  </dd> 
<dt>Each line should begin with a command, and should be TAB-separated. Line starting with % is a comment, and empty lines are ignored.</dt> 
 
<dt>The <b>MOVE</b> command specifies horizontal/vertical shift amount for the individual character &lt;<i>code</i>&gt;. The <b>REPLACE</b> command replaces the character &lt;<i>code</i>&gt; with &lt;<i>new code</i>&gt;. The <b>CHARSET</b> command sets the custom character set of output VF; the + character continues from the previous line.</dt> 
 
<dt>An example usage can be found in uptex-fonts project. See GitHub repository</dt> 
<dd>&lt;https://github.com/texjporg/uptex-fonts&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>More detailed description of <b>makejvf</b> in Japanese is available at <br/> $TEXMFDIST/doc/fonts/ptex-fonts/README_makejvf</p> <h2>AUTHOR</h2>
<p>This manual page was written by Japanese TeX Development Community &lt;https://texjp.org&gt;. For more information, see GitHub repository &lt;https://github.com/texjporg/ptex-fonts&gt;.</p>
<dl> 
<dt>Many thanks to Atsuhito KOHDA &lt;kohda@debian.org&gt;, for providing another manpage in Debian GNU/Linux system.</dt> 

</dl>
