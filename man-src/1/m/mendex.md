---

title: "mendex(1)"
name: "mendex"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mendex/"
description: "mendex – Japanese index processor"
---

<p>mendex – Japanese index processor</p> <h2>SYNOPSIS</h2>
<pre><code>mendex [-ilqrcgfEJSU] [-s sty] [-d
    dic] [-o ind] [-t log] [-p no]
    [-I enc] [--help] [--] [ idx0 idx1 idx2
    ...]</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>mendex</i> is a general purpose hierarchical index generator; it accepts one or more input files (<i>.idx</i>; often produced by a text formatter such as LaTeX), sorts the entries, and produces an output file which can be formatted. It is almost compatible with <i>makeindex</i>, and additional feature for handling readings of kanji words is also available. <br/> The formats of the input and output files are specified in a style file. The readings of kanji words can be specified in a dictionary file. <br/> The index can have up to three levels (0, 1, and 2) of subitem nesting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Take input from stdin, even when index files are specified.</dd> 
<dt><b>-l</b></dt> 
<dd>Set ´sort by character order´. By default, ´sort by word order´ is used. Details are described below.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode; send no message to <i>stderr</i>, except error messages and warnings.</dd> 
<dt><b>-r</b></dt> 
<dd>Disable implicit page range formation. By default, three or more successive pages are automatically abbreviated as a range (e.g. 1–5).</dd> 
<dt><b>-c</b></dt> 
<dd>Compress sequence of intermediate blanks (space(s) and/or tab(s)) into a space and ignore leading and trailing blank(s). By default, blanks in the index key are retained.</dd> 
<dt><b>-g</b></dt> 
<dd>Make Japanese index head <i>A</i>-line (<i>A, Ka, Sa, ...</i>; 10 characters) of the <i>gojuon</i> table (Japanese syllabary). By default, all 48 characters in the <i>gojuon</i> table are used.</dd> 
<dt><b>-f</b></dt> 
<dd>Force to output Kanji characters even non-existent in dictionaries.</dd> 
<dt><b>-s</b><i> sty</i></dt> 
<dd>Employ <i>sty</i> as the style file.</dd> 
<dt><b>-d</b><i> dic</i></dt> 
<dd>Employ <i>dic</i> as the dictionary file. The dictionary file is composed of lists of &lt;<i>index_word</i> <i>reading</i>&gt;.</dd> 
<dt><b>-o</b><i> ind</i></dt> 
<dd>Employ <i>ind</i> as the output index file. By default, the file name is created by appending the extension <i>ind</i> to the base name of the first input file.</dd> 
<dt><b>-t</b><i> log</i></dt> 
<dd>Employ <i>log</i> as the transcript file. By default, the file name is created by appending the extension <i>ilg</i> to the base name of the first input file.</dd> 
<dt><b>-p</b><i> no</i></dt> 
<dd>Set the starting page number of the output index list to be <i>no</i>. The argument <i>no</i> may be numerical or one of the following: <i>any</i> (the next page to the end of contents), <i>odd</i> (the next odd page to the end of contents), <i>even</i> (the next even page to the end of contents).</dd> 
<dt><b>-E</b></dt> 
<dd>Set input/output character encoding to EUC-JP.</dd> 
<dt><b>-J</b></dt> 
<dd>Set input/output character encoding to JIS (ISO-2022-JP).</dd> 
<dt><b>-S</b></dt> 
<dd>Set input/output character encoding to Shift_JIS.</dd> 
<dt><b>-U</b></dt> 
<dd>Set input/output character encoding to UTF-8.</dd> 
<dt><b>-I</b><i> enc</i></dt> 
<dd>Set internal character encoding to <i>enc</i>. The argument <i>enc</i> may be <i>euc</i> (EUC-JP) or <i>utf8</i> (UTF-8). The default is set to <i>utf8</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--</b></dt> 
<dd>Arguments after <b>--</b> are not taken as options. This is useful when the input file name starts with '-'.  </dd>
</dl> <h2>STYLE FILE</h2>
<p>The style file informs <i>mendex</i> about the format of the <i>idx</i> input files and the intended format of the final output file. The format is upper compatible with the one for <i>makeindex</i>. The style file contains a list of &lt;<i>specifier</i> <i>attribute</i>&gt; pairs. There are two types of specifiers: input and output. Pairs do not have to appear in any particular order. A line begun by ´%´ is a comment.</p>

<p><b>Input file style parameter</b></p>
<dl> 
<dt><b>keyword</b> &lt;string&gt;</dt> 
<dd>&quot;\\indexentry&quot;</dd>
</dl>
<p>Command with an argument of index entry which is going to be processed.</p>
<dl> 
<dt><b>arg_open</b> &lt;char&gt;</dt> 
<dd>´{´</dd>
</dl>
<p>Opening delimiter which shows the beginning of index entry.</p>
<dl> 
<dt><b>arg_close</b> &lt;char&gt;</dt> 
<dd>´}´</dd>
</dl>
<p>Closing delimiter which shows the end of index entry.</p>
<dl> 
<dt><b>range_open</b> &lt;char&gt;</dt> 
<dd>´(´</dd>
</dl>
<p>Opening delimiter which shows the beginning of page range.</p>
<dl> 
<dt><b>range_close</b> &lt;char&gt;</dt> 
<dd>´)´</dd>
</dl>
<p>Closing delimiter which shows the end of page range.</p>
<dl> 
<dt><b>level</b> &lt;char&gt;</dt> 
<dd>´!´</dd>
</dl>
<p>Delimiter which shows lower level.</p>
<dl> 
<dt><b>actual</b> &lt;char&gt;</dt> 
<dd>´@´</dd>
</dl>
<p>Symbol which shows the next sequence is to appear as index strings in the output file.</p>
<dl> 
<dt><b>encap</b> &lt;char&gt;</dt> 
<dd>´|´</dd>
</dl>
<p>Symbol which shows the next sequence is to be used as command name attached to the page number.</p>
<dl> 
<dt><b>page_compositor</b> &lt;string&gt;</dt> 
<dd>&quot;-&quot;</dd>
</dl>
<p>Separator between page levels for a style with multi-levels of page numbers.</p>
<dl> 
<dt><b>page_precedence</b> &lt;string&gt;</dt> 
<dd>&quot;rnaRA&quot;</dd>
</dl>
<p>Priority of expression for page number. ´R´ and ´r´ correspond to Roman. ´n´ corresponds to arabic numeral. ´A´ and ´a´ correspond to Latin alphabet.</p>
<dl> 
<dt><b>quote</b> &lt;char&gt;</dt> 
<dd>´&quot;´</dd>
</dl>
<p>Escape character for <i>mendex</i> parameters.</p>
<dl> 
<dt><b>escape</b> &lt;char&gt;</dt> 
<dd>´\\´</dd>
</dl>
<p>Escape character for general scripts.</p>
<p><b>Output file style parameter</b></p>
<dl> 
<dt><b>preamble</b> &lt;string&gt;</dt> 
<dd>&quot;\\begin{theindex}\n&quot;</dd>
</dl>
<p>Preamble of output file.</p>
<dl> 
<dt><b>postamble</b> &lt;string&gt;</dt> 
<dd>&quot;\n\n\\end{theindex}\n&quot;</dd>
</dl>
<p>Postamble of output file.</p>
<dl> 
<dt><b>setpage_prefix</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\setcounter{page}{&quot;</dd>
</dl>
<p>Prefix of page number if start page is designated.</p>
<dl> 
<dt><b>setpage_suffix</b> &lt;string&gt;</dt> 
<dd>&quot;}\n&quot;</dd>
</dl>
<p>Suffix of page number if start page is designated.</p>
<dl> 
<dt><b>group_skip</b> &lt;string&gt;</dt> 
<dd>&quot;\n\n \\indexspace\n&quot;</dd>
</dl>
<p>Strings to insert vertical space before new section of index.</p>
<dl> 
<dt><b>lethead_prefix</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Prefix of heading for newly appeared heading letter.</p>
<dl> 
<dt><b>heading_prefix</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Same as <b>lethead_prefix</b>. (compatible with makeindex)</p>
<dl> 
<dt><b>lethead_suffix</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Suffix of heading for newly appeared heading letter.</p>
<dl> 
<dt><b>heading_suffix</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Same as <b>lethead_suffix</b>. (compatible with makeindex)</p>
<dl> 
<dt><b>lethead_flag</b> &lt;number&gt;</dt> 
<dd>0</dd>
</dl>
<p>Flag to control output of heading letters. ´0´, ´1´ and ´-1´ respectively denotes no output, uppercase and lowercase.</p>
<dl> 
<dt><b>heading_flag</b> &lt;number&gt;</dt> 
<dd>0</dd>
</dl>
<p>Same as <b>lethead_flag</b>. (Note: makeindex uses a different name <b>headings_flag</b>)</p>
<dl> 
<dt><b>item_0</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\item &quot;</dd>
</dl>
<p>Command sequence inserted between primary level entries.</p>
<dl> 
<dt><b>item_1</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subitem &quot;</dd>
</dl>
<p>Command sequence inserted between sub level entries.</p>
<dl> 
<dt><b>item_2</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subsubitem &quot;</dd>
</dl>
<p>Command sequence inserted between subsub level entries.</p>
<dl> 
<dt><b>item_01</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subitem &quot;</dd>
</dl>
<p>Command sequence inserted between primaly and sub level entries.</p>
<dl> 
<dt><b>item_x1</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subitem &quot;</dd>
</dl>
<p>Command sequence inserted between primary and sub level entries when main entry does not have page number.</p>
<dl> 
<dt><b>item_12</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subsubitem &quot;</dd>
</dl>
<p>Command sequence inserted between sub and subsub level entries.</p>
<dl> 
<dt><b>item_x2</b> &lt;string&gt;</dt> 
<dd>&quot;\n \\subsubitem &quot;</dd>
</dl>
<p>Command sequence inserted between sub and subsub level entries when sub level entry does not have page number.</p>
<dl> 
<dt><b>delim_0</b> &lt;string&gt;</dt> 
<dd>&quot;, &quot;</dd>
</dl>
<p>Delimiter string between primary level entry and first page number.</p>
<dl> 
<dt><b>delim_1</b> &lt;string&gt;</dt> 
<dd>&quot;, &quot;</dd>
</dl>
<p>Delimiter string between sub level entry and first page number.</p>
<dl> 
<dt><b>delim_2</b> &lt;string&gt;</dt> 
<dd>&quot;, &quot;</dd>
</dl>
<p>Delimiter string between subsub level entry and first page number.</p>
<dl> 
<dt><b>delim_n</b> &lt;string&gt;</dt> 
<dd>&quot;, &quot;</dd>
</dl>
<p>Delimiter string between page numbers commonly used for any entry level.</p>
<dl> 
<dt><b>delim_r</b> &lt;string&gt;</dt> 
<dd>&quot;--&quot;</dd>
</dl>
<p>Delimiter string between pages to show page range.</p>
<dl> 
<dt><b>delim_t</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Delimiter string output at the end of page number list.</p>
<dl> 
<dt><b>suffix_2p</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>String to be inserted in place of <b>delim_n</b> and the next page number when the two pages are contiguous.</p><p>It works only when the parameter is defined.
</p><dl> 
<dt><b>suffix_3p</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>String to be inserted in place of <b>delim_r</b> and the third page number when the three pages are contiguous. The parameter is prior to <b>suffix_mp</b>.</p><p>It works only when the parameter is defined.
</p><dl> 
<dt><b>suffix_mp</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>String to be inserted in place of <b>delim_r</b> and the last page number when the three or more pages are contiguous.</p><p>It works only when the parameter is defined.
</p><dl> 
<dt><b>encap_prefix</b> &lt;string&gt;</dt> 
<dd>&quot;\\&quot;</dd>
</dl>
<p>Prefix for an encapsulating command when the encapsulating command is added to the page number.</p>
<dl> 
<dt><b>encap_infix</b> &lt;string&gt;</dt> 
<dd>&quot;{&quot;</dd>
</dl>
<p>Prefix just before the page number when the encapsulating command is added to the page number.</p>
<dl> 
<dt><b>encap_suffix</b> &lt;string&gt;</dt> 
<dd>&quot;}&quot;.</dd>
</dl>
<p>Suffix after the page number when the encapsulating command is added to the page number.</p>
<dl> 
<dt><b>line_max</b> &lt;number&gt;</dt> 
<dd>72</dd>
</dl>
<p>Maximum number of one line. If exceed the number, lines are folded.</p>
<dl> 
<dt><b>indent_space</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Space for indent which inserted to top of folded line.</p>
<dl> 
<dt><b>indent_length</b> &lt;number&gt;</dt> 
<dd>16</dd>
</dl>
<p>Length of space for indent which inserted to top of folded line.</p>
<dl> 
<dt><b>symhead_positive</b> &lt;string&gt;</dt> 
<dd>&quot;Symbols&quot;</dd>
</dl>
<p>Strings to output as heading letter for numbers and symbols when lethead_flag or heading_flag is positive number.</p>
<dl> 
<dt><b>symhead_negative</b> &lt;string&gt;</dt> 
<dd>&quot;symbols&quot;</dd>
</dl>
<p>Strings to output as heading letter for numbers and symbols when lethead_flag or heading_flag is negative number.</p>
<dl> 
<dt><b>symbol</b> &lt;string&gt;</dt> 
<dd>&quot;&quot;</dd>
</dl>
<p>Strings to output as heading letter for numbers and symbols when symbol_flag is non zero.</p><p>If specified, the option is prior to symhead_positive and symhead_negative. (Extended by mendex)
</p><dl> 
<dt><b>symbol_flag</b> &lt;number&gt;</dt> 
<dd>1</dd>
</dl>
<p>Flag to output of symbol. If ´0´, do not output. (Extended by mendex)</p>
<dl> 
<dt><b>letter_head</b> &lt;number&gt;</dt> 
<dd>1</dd>
</dl>
<p>Flag of heading letter for Japanese Kana. If ´1´ and ´2´, Katakana and Hiragana is used, respectively. (Extended by mendex)</p>
<dl> 
<dt><b>priority</b> &lt;number&gt;</dt> 
<dd>0</dd>
</dl>
<p>Flag of sorting method for index words composed of Japanese and non-Japanese (ex. Latin scripts). If non zero, one space (U+20) is inserted between Japanese sequence and non-Japanese sequence in sorting procedure. (Extended by mendex)</p>
<dl> 
<dt><b>character_order</b> &lt;string&gt;</dt> 
<dd>&quot;SNEJ&quot;</dd>
</dl>
<p>Order of scripts and symbols. ´S´, ´N´, ´E´ and ´J´ respectively denotes symbol, numbers, English and Japanese. (Extended by mendex) Please make sure that ´S´ and ´N´ are next to each other, since <b>mendex</b> considers numbers as part of symbol.</p> <h2>ABOUT JAPANESE PROCESSING</h2>
<p><i>mendex</i> has an additional feature to simplify the procedure of handling Japanese indexes, compared to <i>makeindex</i>. Users can save the effort of manually specifying a reading for every kanji word. <br/> Japanese kanji words are usually sorted by the syllables of their readings (<i>´Yomi´</i>), which can be represented by kana (Hiragana, Katakana) scripts. <i>mendex</i> accepts index words specified in kana expression directly on an input file, and also accepts conversion from index words to kana scripts by referring to Japanese dictionaries.</p>

<p>Examples of internal simplification of syllables are shown below.</p>

<p><br/>
かぶしきがいしゃ		かふしきかいしや
<br/>
マッキントッシュ		まつきんとつしゆ
<br/>
ワープロ			わあふろ</p>
<p>The dictionary file consists of list with &lt;´index_word´ ´reading´&gt;. The index word can be written in any scripts (kanji, kana, etc), and the reading must be in Hiragana or Katakana scripts. The delimiter between the index word and its reading is one or more tab(s) or space(s). <br/> An example of a Japanese dictionary is shown below.</p>

<p><br/>
漢字		かんじ
<br/>
読み		よみ
<br/>
環境		かんきょう
<br/>
α		アルファ</p>
<p>Here, each index word is allowed to have only one Yomi. Though some kanji words (ex. 「表」) may have more than one Yomi´s (ex. 「ひょう」 and 「おもて」), only one of them can be registered in the dictionary. When some different Yomi´s are needed, they should be specified explicitly in kana expression (ex. \index{ひょう@表} or \index{おもて@表}) on the input file. <br/> Moreover, a dictionary file is automatically referred by setting the file name at an environment variable <i>INDEXDEFAULTDICTIONARY</i>. The dictionary set by the environment variable can be used together with file(s) specified by <i>-d</i> option.</p> <h2>ABOUT SORTING PROCEDURE</h2>
<p><i>mendex</i> sorts indexes as is (´sort by word order´) by default. Setting <i>-l</i> option, spaces between words in an index are truncated prior to sorting procedure (´sort by character order´). <br/> Even when sort by character order, the index at output remains the original sequence without the truncation. <br/> Follows show an example.</p>

<p><i>sort by word order		sort by character order</i>
<br/>
X Window			Xlib
<br/>
Xlib				XView
<br/>
XView				X Window</p>
<p>In addition, two sorting methods can be applied for indexes which contains both Japanese kana and other scripts (e.g. Latin script). By setting <i>priority</i> 0 (default) and 1 at a style file, a space between Japanese Kana and other scripts is inserted and not inserted respectively, prior to the sorting procedure. <br/> Follows show an example.</p>

<p><i>priority=0			priority=1</i>
<br/>
index sort			indファイル
<br/>
indファイル			index sort</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>mendex</i> refers environment variables as follows.</p>
<dl> 
<dt><i>INDEXSTYLE</i></dt> 
<dd>Directory where index style files exist.</dd> 
<dt><i>INDEXDEFAULTSTYLE</i></dt> 
<dd>Index style file to be referred to as default.</dd> 
<dt><i>INDEXDICTIONARY</i></dt> 
<dd>Directory where dictionary files exist.</dd> 
<dt><i>INDEXDEFAULTDICTIONARY</i></dt> 
<dd>Dictionary file which is automatically read.</dd>
</dl> <h2>DETAIL</h2>
<p>Detailed specification is compatible with <i>makeindex</i>.</p> <h2>KNOWN ISSUES</h2>
<p>When plural page number expression is used, <i>.idx</i> files should be specified along with the order of page numbers. Otherwise, wrong page numbers might be output.</p> <h2>SEE ALSO</h2>
<p>tex(1), <a href="/docs/linux/man/1-latex/">latex</a>(1), <a href="/docs/linux/man/1-makeindex/">makeindex</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Japanese TeX Development Community.</p>
