---
title: "ebook-convert(1)"
name: "ebook-convert"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebook-convert/"
description: "ebook-convert – ebook-convert"
---

<p>ebook-convert – ebook-convert</p> 
<pre>ebook-convert input_file output_file [options]
</pre>
<p>Convert an e-book from one format to another.</p>
<p>input_file is the input and output_file is the output. Both must be specified as the first two arguments to the command.</p>
<p>The output e-book format is guessed from the file extension of output_file. output_file can also be of the special format .EXT where EXT is the output file extension. In this case, the name of the output file is derived from the name of the input file. Note that the filenames must not start with a hyphen. Finally, if output_file has no extension, then it is treated as a folder and an &quot;open e-book&quot; (OEB) consisting of HTML files is written to that folder. These files are the files that would normally have been passed to the output plugin.</p>
<p>After specifying the input and output file you can customize the conversion by specifying various options. The available options depend on the input and output file types. To get help on them specify the input and output file and then use the -h option.</p>
<p>For full documentation of the conversion system see E-book conversion</p>
<p>Whenever you pass arguments to <b>ebook-convert</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p>
<p>The options and default values for the options change depending on both the input and output formats, so you should always check with:</p> 
<pre>ebook-convert myfile.input_format myfile.output_format -h
</pre>
<p>Below are the options that are common to all conversion, followed by the options specific to every input and output format.</p> <ul> <li>Look and Feel</li> <li>Heuristic Processing</li> <li>Search and Replace</li> <li>Structure Detection</li> <li>Table of Contents</li> <li>Metadata</li> <li>Debug</li> <li>AZW4 Input Options</li> <li>CHM Input Options</li> <li>Comic Input Options</li> <li>DJVU Input Options</li> <li>DOCX Input Options</li> <li>EPUB Input Options</li> <li>FB2 Input Options</li> <li>HTLZ Input Options</li> <li>HTML Input Options</li> <li>LIT Input Options</li> <li>LRF Input Options</li> <li>MOBI Input Options</li> <li>ODT Input Options</li> <li>PDB Input Options</li> <li>PDF Input Options</li> <li>PML Input Options</li> <li>RB Input Options</li> <li>RTF Input Options</li> <li>Recipe Input Options</li> <li>SNB Input Options</li> <li>TCR Input Options</li> <li>TXT Input Options</li> <li>AZW3 Output Options</li> <li>DOCX Output Options</li> <li>EPUB Output Options</li> <li>FB2 Output Options</li> <li>HTML Output Options</li> <li>HTMLZ Output Options</li> <li>KEPUB Output Options</li> <li>LIT Output Options</li> <li>LRF Output Options</li> <li>MOBI Output Options</li> <li>OEB Output Options</li> <li>PDB Output Options</li> <li>PDF Output Options</li> <li>PML Output Options</li> <li>RB Output Options</li> <li>RTF Output Options</li> <li>SNB Output Options</li> <li>TCR Output Options</li> <li>TXT Output Options</li> <li>TXTZ Output Options</li>
</ul><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--input-profile</b></dt> 
<dd>Specify the input profile. The input profile gives the conversion system information on how to interpret various information in the input document. For example resolution dependent lengths (i.e. lengths in pixels). Choices are: cybookg3, cybook_opus, default, hanlinv3, hanlinv5, illiad, irexdr1000, irexdr800, kindle, msreader, mobipocket, nook, sony, sony300, sony900</dd>
</dl><dl> 
<dt><b>--list-recipes</b></dt> 
<dd>List builtin recipe names. You can create an e-book from a builtin recipe like this: ebook-convert <b>&quot;</b>Recipe Name.recipe<b>&quot;</b> output.epub</dd>
</dl><dl> 
<dt><b>--output-profile</b></dt> 
<dd>Specify the output profile. The output profile tells the conversion system how to optimize the created document for the specified device. In some cases, an output profile can be used to optimize the output for a particular device, but this is rarely necessary. Choices are:cybookg3, cybook_opus, default, generic_eink, generic_eink_hd, generic_eink_large, hanlinv3, hanlinv5, illiad, ipad, ipad3, irexdr1000, irexdr800, jetbook5, kindle, kindle_dx, kindle_fire, kindle_oasis, kindle_pw, kindle_pw3, kindle_scribe, kindle_voyage, kobo, msreader, mobipocket, nook, nook_color, nook_hd_plus, pocketbook_inkpad3, pocketbook_lux, pocketbook_hd, pocketbook_900, pocketbook_pro_912, galaxy, sony, sony300, sony900, sony-landscape, sonyt3, tablet</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>LOOK AND FEEL</h2>
<p>Options to control the look and feel of the output</p> <dl> 
<dt><b>--asciiize</b></dt> 
<dd>Transliterate Unicode characters to an ASCII representation. Use with care because this will replace Unicode characters with ASCII. For instance it will replace <b>&quot;</b>Pelé<b>&quot;</b> with <b>&quot;</b>Pele<b>&quot;</b>. Also, note that in cases where there are multiple representations of a character (characters shared by Chinese and Japanese for instance) the representation based on the current calibre interface language will be used.</dd>
</dl><dl> 
<dt><b>--base-font-size</b></dt> 
<dd>The base font size in pts. All font sizes in the produced book will be rescaled based on this size. By choosing a larger size you can make the fonts in the output bigger and vice versa. By default, when the value is zero, the base font size is chosen based on the output profile you chose.</dd>
</dl><dl> 
<dt><b>--change-justification</b></dt> 
<dd>Change text justification. A value of <b>&quot;</b>left<b>&quot;</b> converts all justified text in the source to left aligned (i.e. unjustified) text. A value of <b>&quot;</b>justify<b>&quot;</b> converts all unjustified text to justified. A value of <b>&quot;</b>original<b>&quot;</b> (the default) does not change justification in the source file. Note that only some output formats support justification.</dd>
</dl><dl> 
<dt><b>--disable-font-rescaling</b></dt> 
<dd>Disable all rescaling of font sizes.</dd>
</dl><dl> 
<dt><b>--embed-all-fonts</b></dt> 
<dd>Embed every font that is referenced in the input document but not already embedded. This will search your system for the fonts, and if found, they will be embedded. Embedding will only work if the format you are converting to supports embedded fonts, such as EPUB, AZW3, DOCX or PDF. Please ensure that you have the proper license for embedding the fonts used in this document.</dd>
</dl><dl> 
<dt><b>--embed-font-family</b></dt> 
<dd>Embed the specified font family into the book. This specifies the <b>&quot;</b>base<b>&quot;</b> font used for the book. If the input document specifies its own fonts, they may override this base font. You can use the filter style information option to remove fonts from the input document. Note that font embedding only works with some output formats, principally EPUB, AZW3 and DOCX.</dd>
</dl><dl> 
<dt><b>--expand-css</b></dt> 
<dd>By default, calibre will use the shorthand form for various CSS properties such as margin, padding, border, etc. This option will cause it to use the full expanded form instead. Note that CSS is always expanded when generating EPUB files with the output profile set to one of the Nook profiles as the Nook cannot handle shorthand CSS.</dd>
</dl><dl> 
<dt><b>--extra-css</b></dt> 
<dd>Either the path to a CSS stylesheet or raw CSS. This CSS will be appended to the style rules from the source file, so it can be used to override those rules.</dd>
</dl><dl> 
<dt><b>--filter-css</b></dt> 
<dd>A comma separated list of CSS properties that will be removed from all CSS style rules. This is useful if the presence of some style information prevents it from being overridden on your device. For example: font-family,color,margin-left,margin-right</dd>
</dl><dl> 
<dt><b>--font-size-mapping</b></dt> 
<dd>Mapping from CSS font names to font sizes in pts. An example setting is 12,12,14,16,18,20,22,24. These are the mappings for the sizes xx-small to xx-large, with the final size being for huge fonts. The font rescaling algorithm uses these sizes to intelligently rescale fonts. The default is to use a mapping based on the output profile you chose.</dd>
</dl><dl> 
<dt><b>--insert-blank-line</b></dt> 
<dd>Insert a blank line between paragraphs. Will not work if the source file does not use paragraphs (&lt;p&gt; or &lt;div&gt; tags).</dd>
</dl><dl> 
<dt><b>--insert-blank-line-size</b></dt> 
<dd>Set the height of the inserted blank lines (in em). The height of the lines between paragraphs will be twice the value set here.</dd>
</dl><dl> 
<dt><b>--keep-ligatures</b></dt> 
<dd>Preserve ligatures present in the input document. A ligature is a combined character of a pair of characters like ff, fi, fl et cetera. Most readers do not have support for ligatures in their default fonts, so they are unlikely to render correctly. By default, calibre will turn a ligature into the corresponding pair of normal characters. Note that ligatures here mean only unicode ligatures not ligatures created via CSS or font styles. This option will preserve them instead.</dd>
</dl><dl> 
<dt><b>--line-height</b></dt> 
<dd>The line height in pts. Controls spacing between consecutive lines of text. Only applies to elements that do not define their own line height. In most cases, the minimum line height option is more useful. By default no line height manipulation is performed.</dd>
</dl><dl> 
<dt><b>--linearize-tables</b></dt> 
<dd>Some badly designed documents use tables to control the layout of text on the page. When converted these documents often have text that runs off the page and other artifacts. This option will extract the content from the tables and present it in a linear fashion.</dd>
</dl><dl> 
<dt><b>--margin-bottom</b></dt> 
<dd>Set the bottom margin in pts. Default is 5.0. Setting this to less than zero will cause no margin to be set (the margin setting in the original document will be preserved). Note: Page oriented formats such as PDF and DOCX have their own margin settings that take precedence.</dd>
</dl><dl> 
<dt><b>--margin-left</b></dt> 
<dd>Set the left margin in pts. Default is 5.0. Setting this to less than zero will cause no margin to be set (the margin setting in the original document will be preserved). Note: Page oriented formats such as PDF and DOCX have their own margin settings that take precedence.</dd>
</dl><dl> 
<dt><b>--margin-right</b></dt> 
<dd>Set the right margin in pts. Default is 5.0. Setting this to less than zero will cause no margin to be set (the margin setting in the original document will be preserved). Note: Page oriented formats such as PDF and DOCX have their own margin settings that take precedence.</dd>
</dl><dl> 
<dt><b>--margin-top</b></dt> 
<dd>Set the top margin in pts. Default is 5.0. Setting this to less than zero will cause no margin to be set (the margin setting in the original document will be preserved). Note: Page oriented formats such as PDF and DOCX have their own margin settings that take precedence.</dd>
</dl><dl> 
<dt><b>--minimum-line-height</b></dt> 
<dd>The minimum line height, as a percentage of the element<b>'</b>s calculated font size. calibre will ensure that every element has a line height of at least this setting, irrespective of what the input document specifies. Set to zero to disable. Default is 120%. Use this setting in preference to the direct line height specification, unless you know what you are doing. For example, you can achieve <b>&quot;</b>double spaced<b>&quot;</b> text by setting this to 240.</dd>
</dl><dl> 
<dt><b>--remove-paragraph-spacing</b></dt> 
<dd>Remove spacing between paragraphs. Also sets an indent on paragraphs of 1.5em. Spacing removal will not work if the source file does not use paragraphs (&lt;p&gt; or &lt;div&gt; tags).</dd>
</dl><dl> 
<dt><b>--remove-paragraph-spacing-indent-size</b></dt> 
<dd>When calibre removes blank lines between paragraphs, it automatically sets a paragraph indent, to ensure that paragraphs can be easily distinguished. This option controls the width of that indent (in em). If you set this value negative, then the indent specified in the input document is used, that is, calibre does not change the indentation.</dd>
</dl><dl> 
<dt><b>--smarten-punctuation</b></dt> 
<dd>Convert plain quotes, dashes and ellipsis to their typographically correct equivalents. For details, see: &lt;https://daringfireball.net/projects/smartypants&gt;.</dd>
</dl><dl> 
<dt><b>--subset-embedded-fonts</b></dt> 
<dd>Subset all embedded fonts. Every embedded font is reduced to contain only the glyphs used in this document. This decreases the size of the font files. Useful if you are embedding a particularly large font with lots of unused glyphs.</dd>
</dl><dl> 
<dt><b>--transform-css-rules</b></dt> 
<dd>Path to a file containing rules to transform the CSS styles in this book. The easiest way to create such a file is to use the wizard for creating rules in the calibre GUI. Access it in the <b>&quot;</b>Look &amp; feel-&gt;Transform styles<b>&quot;</b> section of the conversion dialog. Once you create the rules, you can use the <b>&quot;</b>Export<b>&quot;</b> button to save them to a file.</dd>
</dl><dl> 
<dt><b>--transform-html-rules</b></dt> 
<dd>Path to a file containing rules to transform the HTML in this book. The easiest way to create such a file is to use the wizard for creating rules in the calibre GUI. Access it in the <b>&quot;</b>Look &amp; feel-&gt;Transform HTML<b>&quot;</b> section of the conversion dialog. Once you create the rules, you can use the <b>&quot;</b>Export<b>&quot;</b> button to save them to a file.</dd>
</dl><dl> 
<dt><b>--unsmarten-punctuation</b></dt> 
<dd>Convert fancy quotes, dashes and ellipsis to their plain equivalents.</dd>
</dl><h2>HEURISTIC PROCESSING</h2>
<p>Modify the document text and structure using common patterns. Disabled by default. Use --enable-heuristics to enable. Individual actions can be disabled with the --disable-* options.</p> <dl> 
<dt><b>--disable-dehyphenate</b></dt> 
<dd>Analyze hyphenated words throughout the document. The document itself is used as a dictionary to determine whether hyphens should be retained or removed.</dd>
</dl><dl> 
<dt><b>--disable-delete-blank-paragraphs</b></dt> 
<dd>Remove empty paragraphs from the document when they exist between every other paragraph</dd>
</dl><dl> 
<dt><b>--disable-fix-indents</b></dt> 
<dd>Turn indentation created from multiple non-breaking space entities into CSS indents.</dd>
</dl><dl> 
<dt><b>--disable-format-scene-breaks</b></dt> 
<dd>Left aligned scene break markers are center aligned. Replace soft scene breaks that use multiple blank lines with horizontal rules.</dd>
</dl><dl> 
<dt><b>--disable-italicize-common-cases</b></dt> 
<dd>Look for common words and patterns that denote italics and italicize them.</dd>
</dl><dl> 
<dt><b>--disable-markup-chapter-headings</b></dt> 
<dd>Detect unformatted chapter headings and sub headings. Change them to h2 and h3 tags. This setting will not create a TOC, but can be used in conjunction with structure detection to create one.</dd>
</dl><dl> 
<dt><b>--disable-renumber-headings</b></dt> 
<dd>Looks for occurrences of sequential &lt;h1&gt; or &lt;h2&gt; tags. The tags are renumbered to prevent splitting in the middle of chapter headings.</dd>
</dl><dl> 
<dt><b>--disable-unwrap-lines</b></dt> 
<dd>Unwrap lines using punctuation and other formatting clues.</dd>
</dl><dl> 
<dt><b>--enable-heuristics</b></dt> 
<dd>Enable heuristic processing. This option must be set for any heuristic processing to take place.</dd>
</dl><dl> 
<dt><b>--html-unwrap-factor</b></dt> 
<dd>Scale used to determine the length at which a line should be unwrapped. Valid values are a decimal between 0 and 1. The default is 0.4, just below the median line length. If only a few lines in the document require unwrapping this value should be reduced</dd>
</dl><dl> 
<dt><b>--replace-scene-breaks</b></dt> 
<dd>Replace scene breaks with the specified text. By default, the text from the input document is used.</dd>
</dl><h2>SEARCH AND REPLACE</h2>
<p>Modify the document text and structure using user defined patterns.</p> <dl> 
<dt><b>--search-replace</b></dt> 
<dd>Path to a file containing search and replace regular expressions. The file must contain alternating lines of regular expression followed by replacement pattern (which can be an empty line). The regular expression must be in the Python regex syntax and the file must be UTF-8 encoded.</dd>
</dl><dl> 
<dt><b>--sr1-replace</b></dt> 
<dd>Replacement to replace the text found with sr1-search.</dd>
</dl><dl> 
<dt><b>--sr1-search</b></dt> 
<dd>Search pattern (regular expression) to be replaced with sr1-replace.</dd>
</dl><dl> 
<dt><b>--sr2-replace</b></dt> 
<dd>Replacement to replace the text found with sr2-search.</dd>
</dl><dl> 
<dt><b>--sr2-search</b></dt> 
<dd>Search pattern (regular expression) to be replaced with sr2-replace.</dd>
</dl><dl> 
<dt><b>--sr3-replace</b></dt> 
<dd>Replacement to replace the text found with sr3-search.</dd>
</dl><dl> 
<dt><b>--sr3-search</b></dt> 
<dd>Search pattern (regular expression) to be replaced with sr3-replace.</dd>
</dl><h2>STRUCTURE DETECTION</h2>
<p>Control auto-detection of document structure.</p> <dl> 
<dt><b>--add-alt-text-to-img</b></dt> 
<dd>When an &lt;img&gt; tag has no alt attribute, check the associated image file for metadata that specifies alternate text, and use it to fill in the alt attribute. The alt attribute improves accessibility by providing text descriptions for users who cannot see or fully interpret visual content.</dd>
</dl><dl> 
<dt><b>--chapter</b></dt> 
<dd>An XPath expression to detect chapter titles. The default is to consider &lt;h1&gt; or &lt;h2&gt; tags that contain the words <b>&quot;</b>chapter<b>&quot;</b>, <b>&quot;</b>book<b>&quot;</b>, <b>&quot;</b>section<b>&quot;</b>, <b>&quot;</b>prologue<b>&quot;</b>, <b>&quot;</b>epilogue<b>&quot;</b> or <b>&quot;</b>part<b>&quot;</b> as chapter titles as well as any tags that have class=<b>&quot;</b>chapter<b>&quot;</b>. The expression used must evaluate to a list of elements. To disable chapter detection, use the expression <b>&quot;</b>/<b>&quot;</b>. See the XPath Tutorial in the calibre User Manual for further help on using this feature.</dd>
</dl><dl> 
<dt><b>--chapter-mark</b></dt> 
<dd>Specify how to mark detected chapters. A value of <b>&quot;</b>pagebreak<b>&quot;</b> will insert page breaks before chapters. A value of <b>&quot;</b>rule<b>&quot;</b> will insert a line before chapters. A value of <b>&quot;</b>none<b>&quot;</b> will disable chapter marking and a value of <b>&quot;</b>both<b>&quot;</b> will use both page breaks and lines to mark chapters.</dd>
</dl><dl> 
<dt><b>--disable-remove-fake-margins</b></dt> 
<dd>Some documents specify page margins by specifying a left and right margin on each individual paragraph. calibre will try to detect and remove these margins. Sometimes, this can cause the removal of margins that should not have been removed. In this case you can disable the removal.</dd>
</dl><dl> 
<dt><b>--insert-metadata</b></dt> 
<dd>Insert the book metadata at the start of the book. This is useful if your e-book reader does not support displaying/searching metadata directly.</dd>
</dl><dl> 
<dt><b>--page-breaks-before</b></dt> 
<dd>An XPath expression. Page breaks are inserted before the specified elements. To disable use the expression: /</dd>
</dl><dl> 
<dt><b>--prefer-metadata-cover</b></dt> 
<dd>Use the cover detected from the source file in preference to the specified cover.</dd>
</dl><dl> 
<dt><b>--remove-first-image</b></dt> 
<dd>Remove the first image from the input e-book. Useful if the input document has a cover image that is not identified as a cover. In this case, if you set a cover in calibre, the output document will end up with two cover images if you do not specify this option.</dd>
</dl><dl> 
<dt><b>--start-reading-at</b></dt> 
<dd>An XPath expression to detect the location in the document at which to start reading. Some e-book reading programs (most prominently the Kindle) use this location as the position at which to open the book. See the XPath tutorial in the calibre User Manual for further help using this feature.</dd>
</dl><h2>TABLE OF CONTENTS</h2>
<p>Control the automatic generation of a Table of Contents. By default, if the source file has a Table of Contents, it will be used in preference to the automatically generated one.</p> <dl> 
<dt><b>--duplicate-links-in-toc</b></dt> 
<dd>When creating a TOC from links in the input document, allow duplicate entries, i.e. allow more than one entry with the same text, provided that they point to a different location.</dd>
</dl><dl> 
<dt><b>--level1-toc</b></dt> 
<dd>XPath expression that specifies all tags that should be added to the Table of Contents at level one. If this is specified, it takes precedence over other forms of auto-detection. See the XPath Tutorial in the calibre User Manual for examples.</dd>
</dl><dl> 
<dt><b>--level2-toc</b></dt> 
<dd>XPath expression that specifies all tags that should be added to the Table of Contents at level two. Each entry is added under the previous level one entry. See the XPath Tutorial in the calibre User Manual for examples.</dd>
</dl><dl> 
<dt><b>--level3-toc</b></dt> 
<dd>XPath expression that specifies all tags that should be added to the Table of Contents at level three. Each entry is added under the previous level two entry. See the XPath Tutorial in the calibre User Manual for examples.</dd>
</dl><dl> 
<dt><b>--max-toc-links</b></dt> 
<dd>Maximum number of links to insert into the TOC. Set to 0 to disable. Default is: 50. Links are only added to the TOC if less than the threshold number of chapters were detected.</dd>
</dl><dl> 
<dt><b>--no-chapters-in-toc</b></dt> 
<dd>Don<b>'</b>t add auto-detected chapters to the Table of Contents.</dd>
</dl><dl> 
<dt><b>--toc-filter</b></dt> 
<dd>Remove entries from the Table of Contents whose titles match the specified regular expression. Matching entries and all their children are removed.</dd>
</dl><dl> 
<dt><b>--toc-threshold</b></dt> 
<dd>If fewer than this number of chapters is detected, then links are added to the Table of Contents. Default: 6</dd>
</dl><dl> 
<dt><b>--use-auto-toc</b></dt> 
<dd>Normally, if the source file already has a Table of Contents, it is used in preference to the auto-generated one. With this option, the auto-generated one is always used.</dd>
</dl><h2>METADATA</h2>
<p>Options to set metadata in the output</p> <dl> 
<dt><b>--author-sort</b></dt> 
<dd>String to be used when sorting by author.</dd>
</dl><dl> 
<dt><b>--authors</b></dt> 
<dd>Set the authors. Multiple authors should be separated by ampersands.</dd>
</dl><dl> 
<dt><b>--book-producer</b></dt> 
<dd>Set the book producer.</dd>
</dl><dl> 
<dt><b>--comments</b></dt> 
<dd>Set the e-book description.</dd>
</dl><dl> 
<dt><b>--cover</b></dt> 
<dd>Set the cover to the specified file or URL</dd>
</dl><dl> 
<dt><b>--isbn</b></dt> 
<dd>Set the ISBN of the book.</dd>
</dl><dl> 
<dt><b>--language</b></dt> 
<dd>Set the language.</dd>
</dl><dl> 
<dt><b>--pubdate</b></dt> 
<dd>Set the publication date (assumed to be in the local timezone, unless the timezone is explicitly specified)</dd>
</dl><dl> 
<dt><b>--publisher</b></dt> 
<dd>Set the e-book publisher.</dd>
</dl><dl> 
<dt><b>--rating</b></dt> 
<dd>Set the rating. Should be a number between 1 and 5.</dd>
</dl><dl> 
<dt><b>--read-metadata-from-opf, --from-opf, -m</b></dt> 
<dd>Read metadata from the specified OPF file. Metadata read from this file will override any metadata in the source file.</dd>
</dl><dl> 
<dt><b>--series</b></dt> 
<dd>Set the series this e-book belongs to.</dd>
</dl><dl> 
<dt><b>--series-index</b></dt> 
<dd>Set the index of the book in this series.</dd>
</dl><dl> 
<dt><b>--tags</b></dt> 
<dd>Set the tags for the book. Should be a comma separated list.</dd>
</dl><dl> 
<dt><b>--timestamp</b></dt> 
<dd>Set the book timestamp (no longer used anywhere)</dd>
</dl><dl> 
<dt><b>--title</b></dt> 
<dd>Set the title.</dd>
</dl><dl> 
<dt><b>--title-sort</b></dt> 
<dd>The version of the title to be used for sorting.</dd>
</dl><h2>DEBUG</h2>
<p>Options to help with debugging the conversion</p> <dl> 
<dt><b>--debug-pipeline, -d</b></dt> 
<dd>Save the output from different stages of the conversion pipeline to the specified folder. Useful if you are unsure at which stage of the conversion process a bug is occurring.</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>Level of verbosity. Specify multiple times for greater verbosity. Specifying it twice will result in full verbosity, once medium verbosity and zero times least verbosity.</dd>
</dl><h2>AZW4 INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>CHM INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>COMIC INPUT OPTIONS</h2> <dl> 
<dt><b>--colors</b></dt> 
<dd>Reduce the number of colors used in the image. This works only if you choose the PNG output format. It is useful to reduce file sizes. Set to zero to turn off. Maximum value is 256. It is off by default.</dd>
</dl><dl> 
<dt><b>--comic-image-size</b></dt> 
<dd>Specify the image size as width x height pixels, for example: 123x321. Normally, an image size is automatically calculated from the output profile, this option overrides it.</dd>
</dl><dl> 
<dt><b>--despeckle</b></dt> 
<dd>Enable Despeckle. Reduces speckle noise. May greatly increase processing time.</dd>
</dl><dl> 
<dt><b>--disable-trim</b></dt> 
<dd>Disable trimming of comic pages. For some comics, trimming might remove content as well as borders.</dd>
</dl><dl> 
<dt><b>--dont-add-comic-pages-to-toc</b></dt> 
<dd>When converting a CBC do not add links to each page to the TOC. Note this only applies if the TOC has more than one section</dd>
</dl><dl> 
<dt><b>--dont-grayscale</b></dt> 
<dd>Do not convert the image to grayscale (black and white)</dd>
</dl><dl> 
<dt><b>--dont-normalize</b></dt> 
<dd>Disable normalize (improve contrast) color range for pictures. Default: False</dd>
</dl><dl> 
<dt><b>--dont-sharpen</b></dt> 
<dd>Disable sharpening.</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--keep-aspect-ratio</b></dt> 
<dd>Maintain picture aspect ratio. Default is to fill the screen.</dd>
</dl><dl> 
<dt><b>--landscape</b></dt> 
<dd>Don<b>'</b>t split landscape images into two portrait images</dd>
</dl><dl> 
<dt><b>--no-process</b></dt> 
<dd>Apply no processing to the image</dd>
</dl><dl> 
<dt><b>--no-sort</b></dt> 
<dd>Don<b>'</b>t sort the files found in the comic alphabetically by name. Instead use the order they were added to the comic.</dd>
</dl><dl> 
<dt><b>--output-format</b></dt> 
<dd>The format that images in the created e-book are converted to. You can experiment to see which format gives you optimal size and look on your device.</dd>
</dl><dl> 
<dt><b>--right2left</b></dt> 
<dd>Used for right-to-left publications like manga. Causes landscape pages to be split into portrait pages from right to left.</dd>
</dl><dl> 
<dt><b>--wide</b></dt> 
<dd>Keep aspect ratio and scale image using screen height as image width for viewing in landscape mode.</dd>
</dl><h2>DJVU INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>DOCX INPUT OPTIONS</h2> <dl> 
<dt><b>--docx-inline-subsup</b></dt> 
<dd>Render superscripts and subscripts so that they do not affect the line height</dd>
</dl><dl> 
<dt><b>--docx-no-cover</b></dt> 
<dd>Normally, if a large image is present at the start of the document that looks like a cover, it will be removed from the document and used as the cover for created e-book. This option turns off that behavior.</dd>
</dl><dl> 
<dt><b>--docx-no-pagebreaks-between-notes</b></dt> 
<dd>Do not insert a page break after every endnote.</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>EPUB INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>FB2 INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--no-inline-fb2-toc</b></dt> 
<dd>Do not insert a Table of Contents at the beginning of the book</dd>
</dl><h2>HTLZ INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>HTML INPUT OPTIONS</h2> <dl> 
<dt><b>--allow-local-files-outside-root</b></dt> 
<dd>Normally, resources linked to by the HTML file or its children will only be allowed if they are in a sub-folder of the original HTML file. This option allows including local files from any location on your computer. This can be a security risk if you are converting untrusted HTML and expecting to distribute the result of the conversion.</dd>
</dl><dl> 
<dt><b>--breadth-first</b></dt> 
<dd>Traverse links in HTML files breadth first. Normally, they are traversed depth first.</dd>
</dl><dl> 
<dt><b>--dont-package</b></dt> 
<dd>Normally this input plugin re-arranges all the input files into a standard folder hierarchy. Only use this option if you know what you are doing as it can result in various nasty side effects in the rest of the conversion pipeline.</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--max-levels</b></dt> 
<dd>Maximum levels of recursion when following links in HTML files. Must be non-negative. 0 implies that no links in the root HTML file are followed. Default is 5.</dd>
</dl><h2>LIT INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>LRF INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>MOBI INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>ODT INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>PDB INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>PDF INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--no-images</b></dt> 
<dd>Do not extract images from the document</dd>
</dl><dl> 
<dt><b>--pdf-engine</b></dt> 
<dd>The PDF engine to use, the <b>&quot;</b>calibre<b>&quot;</b> engine is recommended as it has automatic header and footer removal. Choices: calibre, pdftohtml</dd>
</dl><dl> 
<dt><b>--pdf-footer-regex</b></dt> 
<dd>Regular expression to remove lines at the bottom of a page. This only looks at the last line of a page and works only with the calibre PDF engine.</dd>
</dl><dl> 
<dt><b>--pdf-footer-skip</b></dt> 
<dd>Skip everything to the specified number of pixels at the bottom of a page. Negative numbers mean auto-detect and remove footers, zero means do not remove footers and positive numbers mean remove footers that appear below that many pixels from the bottom of the page. Works only with the calibre PDF engine.</dd>
</dl><dl> 
<dt><b>--pdf-header-regex</b></dt> 
<dd>Regular expression to remove lines at the top of a page. This only looks at the first line of a page and works only with the calibre PDF engine.</dd>
</dl><dl> 
<dt><b>--pdf-header-skip</b></dt> 
<dd>Skip everything to the specified number of pixels at the top of a page. Negative numbers mean auto-detect and remove headers, zero means do not remove headers and positive numbers mean remove headers that appear above that many pixels from the top of the page. Works only with the new PDF engine.</dd>
</dl><dl> 
<dt><b>--unwrap-factor</b></dt> 
<dd>Scale used to determine the length at which a line should be unwrapped. Valid values are a decimal between 0 and 1. The default is 0.45, just below the median line length.</dd>
</dl><h2>PML INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>RB INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>RTF INPUT OPTIONS</h2> <dl> 
<dt><b>--ignore-wmf</b></dt> 
<dd>Ignore WMF images instead of replacing them with a placeholder image.</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>RECIPE INPUT OPTIONS</h2> <dl> 
<dt><b>--dont-download-recipe</b></dt> 
<dd>Do not download latest version of builtin recipes from the calibre server</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--lrf</b></dt> 
<dd>Optimize fetching for subsequent conversion to LRF.</dd>
</dl><dl> 
<dt><b>--password</b></dt> 
<dd>Password for sites that require a login to access content.</dd>
</dl><dl> 
<dt><b>--recipe-specific-option</b></dt> 
<dd>Recipe specific options. Syntax is option_name:value. For example: <b>--recipe-specific-option</b> = <b>date</b>:2030-11-31. Can be specified multiple times to set different options. To see a list of all available options for a recipe, use <b>--recipe-specific-option</b> = <b>list</b>.</dd>
</dl><dl> 
<dt><b>--test</b></dt> 
<dd>Useful for recipe development. Forces max_articles_per_feed to 2 and downloads at most 2 feeds. You can change the number of feeds and articles by supplying optional arguments. For example: <b>--test</b> 3 1 will download at most 3 feeds and only 1 article per feed.</dd>
</dl><dl> 
<dt><b>--username</b></dt> 
<dd>Username for sites that require a login to access content.</dd>
</dl><h2>SNB INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>TCR INPUT OPTIONS</h2> <dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><h2>TXT INPUT OPTIONS</h2> <dl> 
<dt><b>--formatting-type</b></dt> 
<dd>Formatting used within the document. * auto: Automatically decide which formatting processor to use * plain: No formatting * heuristic: Use heuristics to determine chapter headings, italics, etc. * textile: Use the Textile markup language * markdown: Use the Markdown markup language To learn more about Markdown see &lt;https://daringfireball.net/projects/markdown/&gt;</dd>
</dl><dl> 
<dt><b>--input-encoding</b></dt> 
<dd>Specify the character encoding of the input document. If set this option will override any encoding declared by the document itself. Particularly useful for documents that do not declare an encoding or that have erroneous encoding declarations.</dd>
</dl><dl> 
<dt><b>--markdown-extensions</b></dt> 
<dd>Enable extensions to Markdown syntax. Extensions are formatting that is not part of the standard Markdown format. The extensions enabled by default: footnotes, tables, toc. To learn more about Markdown extensions, see &lt;https://python-markdown.github.io/extensions/&gt; This should be a comma separated list of extensions to enable: * abbr: Abbreviations * admonition: Support admonitions * attr_list: Add attribute to HTML tags * codehilite: Add code highlighting via Pygments * def_list: Definition lists * extra: Enables various common extensions * fenced_code: Alternative code block syntax * footnotes: Footnotes * legacy_attrs: Use legacy element attributes * legacy_em: Use legacy underscore handling for connected words * meta: Metadata in the document * nl2br: Treat newlines as hard breaks * sane_lists: Do not allow mixing list types * smarty: Use Markdown<b>'</b>s internal smartypants parser * tables: Support tables * toc: Generate a table of contents * wikilinks: Wiki style links</dd>
</dl><dl> 
<dt><b>--paragraph-type</b></dt> 
<dd>Paragraph structure to assume. The value of <b>&quot;</b>off<b>&quot;</b> is useful for formatted documents such as Markdown or Textile. Choices are: * auto: Try to auto detect paragraph type * block: Treat a blank line as a paragraph break * single: Assume every line is a paragraph * print: Assume every line starting with 2+ spaces or a tab starts a paragraph * unformatted: Most lines have hard line breaks, few/no blank lines or indents * off: Don<b>'</b>t modify the paragraph structure</dd>
</dl><dl> 
<dt><b>--preserve-spaces</b></dt> 
<dd>Normally extra spaces are condensed into a single space. With this option all spaces will be displayed.</dd>
</dl><dl> 
<dt><b>--txt-in-remove-indents</b></dt> 
<dd>Normally extra space at the beginning of lines is retained. With this option they will be removed.</dd>
</dl><h2>AZW3 OUTPUT OPTIONS</h2> <dl> 
<dt><b>--dont-compress</b></dt> 
<dd>Disable compression of the file contents.</dd>
</dl><dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated AZW3 file to the specified folder. The contents of the folder are first deleted, so be careful.</dd>
</dl><dl> 
<dt><b>--mobi-toc-at-start</b></dt> 
<dd>When adding the Table of Contents to the book, add it at the start of the book instead of the end. Not recommended.</dd>
</dl><dl> 
<dt><b>--no-inline-toc</b></dt> 
<dd>Don<b>'</b>t add Table of Contents to the book. Useful if the book has its own table of contents.</dd>
</dl><dl> 
<dt><b>--prefer-author-sort</b></dt> 
<dd>When present, use author sort field as author.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--share-not-sync</b></dt> 
<dd>Enable sharing of book content via Facebook etc. on the Kindle. WARNING: Using this feature means that the book will not auto sync its last read position on multiple devices. Complain to Amazon.</dd>
</dl><dl> 
<dt><b>--toc-title</b></dt> 
<dd>Title for any generated inline table of contents.</dd>
</dl><h2>DOCX OUTPUT OPTIONS</h2> <dl> 
<dt><b>--docx-custom-page-size</b></dt> 
<dd>Custom size of the document. Use the form width x height, for example: <i>123x321</i> to specify the width and height (in pts). This overrides any specified page-size.</dd>
</dl><dl> 
<dt><b>--docx-no-cover</b></dt> 
<dd>Do not insert the book cover as an image at the start of the document. If you use this option, the book cover will be discarded.</dd>
</dl><dl> 
<dt><b>--docx-no-toc</b></dt> 
<dd>Do not insert the table of contents as a page at the start of the document.</dd>
</dl><dl> 
<dt><b>--docx-page-margin-bottom</b></dt> 
<dd>The size of the bottom page margin, in pts. Default is 72pt. Overrides the common bottom page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--docx-page-margin-left</b></dt> 
<dd>The size of the left page margin, in pts. Default is 72pt. Overrides the common left page margin setting.</dd>
</dl><dl> 
<dt><b>--docx-page-margin-right</b></dt> 
<dd>The size of the right page margin, in pts. Default is 72pt. Overrides the common right page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--docx-page-margin-top</b></dt> 
<dd>The size of the top page margin, in pts. Default is 72pt. Overrides the common top page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--docx-page-size</b></dt> 
<dd>The size of the page. Default is letter. Choices are [<b>'</b>a0<b>'</b>, <b>'</b>a1<b>'</b>, <b>'</b>a2<b>'</b>, <b>'</b>a3<b>'</b>, <b>'</b>a4<b>'</b>, <b>'</b>a5<b>'</b>, <b>'</b>a6<b>'</b>, <b>'</b>b0<b>'</b>, <b>'</b>b1<b>'</b>, <b>'</b>b2<b>'</b>, <b>'</b>b3<b>'</b>, <b>'</b>b4<b>'</b>, <b>'</b>b5<b>'</b>, <b>'</b>b6<b>'</b>, <b>'</b>legal<b>'</b>, <b>'</b>letter<b>'</b>]</dd>
</dl><dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated DOCX file to the specified folder. The contents of the folder are first deleted, so be careful.</dd>
</dl><dl> 
<dt><b>--preserve-cover-aspect-ratio</b></dt> 
<dd>Preserve the aspect ratio of the cover image instead of stretching it out to cover the entire page.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>EPUB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--dont-split-on-page-breaks</b></dt> 
<dd>Turn off splitting at page breaks. Normally, input files are automatically split at every page break into two files. This gives an output e-book that can be parsed faster and with less resources. However, splitting is slow and if your source file contains a very large number of page breaks, you should turn off splitting on page breaks.</dd>
</dl><dl> 
<dt><b>--epub-flatten</b></dt> 
<dd>This option is needed only if you intend to use the EPUB with FBReaderJ. It will flatten the file system inside the EPUB, putting all files into the top level.</dd>
</dl><dl> 
<dt><b>--epub-inline-toc</b></dt> 
<dd>Insert an inline Table of Contents that will appear as part of the main book content.</dd>
</dl><dl> 
<dt><b>--epub-max-image-size</b></dt> 
<dd>The maximum image size (width x height). A value of profile means use the screen size from the output profile. A value of none means no maximum size is specified. For example, a value of 100x200 will cause all images to be resized so that their width is no more than 100 pixels and their height is no more than 200 pixels. Note that this only affects the size of the actual image files themselves. Any given image may be rendered at a different size depending on the styling applied to it in the document.</dd>
</dl><dl> 
<dt><b>--epub-toc-at-end</b></dt> 
<dd>Put the inserted inline Table of Contents at the end of the book instead of the start.</dd>
</dl><dl> 
<dt><b>--epub-version</b></dt> 
<dd>The version of the EPUB file to generate. EPUB 2 is the most widely compatible, only use EPUB 3 if you know you actually need it.</dd>
</dl><dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated book to the specified folder. The contents of the folder are first deleted, so be careful.</dd>
</dl><dl> 
<dt><b>--flow-size</b></dt> 
<dd>Split all HTML files larger than this size (in KB). This is necessary as most EPUB readers cannot handle large file sizes. The default of 260KB is the size required for Adobe Digital Editions. Set to 0 to disable size based splitting.</dd>
</dl><dl> 
<dt><b>--no-default-epub-cover</b></dt> 
<dd>Normally, if the input file has no cover and you don<b>'</b>t specify one, a default cover is generated with the title, authors, etc. This option disables the generation of this cover.</dd>
</dl><dl> 
<dt><b>--no-svg-cover</b></dt> 
<dd>Do not use SVG for the book cover. Use this option if your EPUB is going to be used on a device that does not support SVG, like the iPhone or the JetBook Lite. Without this option, such devices will display the cover as a blank page.</dd>
</dl><dl> 
<dt><b>--preserve-cover-aspect-ratio</b></dt> 
<dd>When using an SVG cover, this option will cause the cover to scale to cover the available screen area, but still preserve its aspect ratio (ratio of width to height). That means there may be white borders at the sides or top and bottom of the image, but the image will never be distorted. Without this option the image may be slightly distorted, but there will be no borders.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--toc-title</b></dt> 
<dd>Title for any generated inline table of contents.</dd>
</dl><h2>FB2 OUTPUT OPTIONS</h2> <dl> 
<dt><b>--fb2-genre</b></dt> 
<dd>Genre for the book. Choices: sf_history, sf_action, sf_epic, sf_heroic, sf_detective, sf_cyberpunk, sf_space, sf_social, sf_horror, sf_humor, sf_fantasy, sf, det_classic, det_police, det_action, det_irony, det_history, det_espionage, det_crime, det_political, det_maniac, det_hard, thriller, detective, prose_classic, prose_history, prose_contemporary, prose_counter, prose_rus_classic, prose_su_classics, love_contemporary, love_history, love_detective, love_short, love_erotica, adv_western, adv_history, adv_indian, adv_maritime, adv_geo, adv_animal, adventure, child_tale, child_verse, child_prose, child_sf, child_det, child_adv, child_education, children, poetry, dramaturgy, antique_ant, antique_european, antique_russian, antique_east, antique_myths, antique, sci_history, sci_psychology, sci_culture, sci_religion, sci_philosophy, sci_politics, sci_business, sci_juris, sci_linguistic, sci_medicine, sci_phys, sci_math, sci_chem, sci_biology, sci_tech, science, comp_www, comp_programming, comp_hard, comp_soft, comp_db, comp_osnet, computers, ref_encyc, ref_dict, ref_ref, ref_guide, reference, nonf_biography, nonf_publicism, nonf_criticism, design, nonfiction, religion_rel, religion_esoterics, religion_self, religion, humor_anecdote, humor_prose, humor_verse, humor, home_cooking, home_pets, home_crafts, home_entertain, home_health, home_garden, home_diy, home_sport, home_sex, home See: &lt;http://www.fictionbook.org/index.php/Eng:FictionBook_2.1_genres&gt; for a complete list with descriptions.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--sectionize</b></dt> 
<dd>Specify how sections are created: * nothing: A single section * files: Section per file * toc: Section per entry in the ToC If ToC based generation fails, adjust the <b>&quot;</b>Structure detection<b>&quot;</b> and/or <b>&quot;</b>Table of Contents<b>&quot;</b> settings (turn on <b>&quot;</b>Force use of auto-generated Table of Contents<b>&quot;</b>).</dd>
</dl><h2>HTML OUTPUT OPTIONS</h2> <dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated ZIP file to the specified folder. WARNING: The contents of the folder will be deleted.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--template-css</b></dt> 
<dd>CSS file used for the output instead of the default CSS.</dd>
</dl><dl> 
<dt><b>--template-html</b></dt> 
<dd>Template used for the generation of the HTML contents of the book instead of the default template. In Mustache format.</dd>
</dl><dl> 
<dt><b>--template-html-index</b></dt> 
<dd>Template used for generation of the HTML index file instead of the default template. In Mustache format.</dd>
</dl><h2>HTMLZ OUTPUT OPTIONS</h2> <dl> 
<dt><b>--htmlz-class-style</b></dt> 
<dd>How to handle the CSS when using css-type = <b>'</b>class<b>'</b>. Default is external. external: Use an external CSS file inline: Use a &lt;style&gt; tag in the HTML file</dd>
</dl><dl> 
<dt><b>--htmlz-css-type</b></dt> 
<dd>Specify the handling of CSS. Default is class. class: Use CSS classes inline: Use the style attribute tag: Use HTML tags wherever possible</dd>
</dl><dl> 
<dt><b>--htmlz-title-filename</b></dt> 
<dd>If set this option causes the file name of the HTML file inside the HTMLZ archive to be based on the book title.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>KEPUB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--dont-split-on-page-breaks</b></dt> 
<dd>Turn off splitting at page breaks. Normally, input files are automatically split at every page break into two files. This gives an output e-book that can be parsed faster and with less resources. However, splitting is slow and if your source file contains a very large number of page breaks, you should turn off splitting on page breaks.</dd>
</dl><dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated book to the specified folder. The contents of the folder are first deleted, so be careful.</dd>
</dl><dl> 
<dt><b>--flow-size</b></dt> 
<dd>Split all HTML files larger than this size (in KB). This is necessary as some devices cannot handle large file sizes. Set to 0 to disable size based splitting.</dd>
</dl><dl> 
<dt><b>--kepub-affect-hyphenation</b></dt> 
<dd>Modify how hyphenation is performed for this book. Note that hyphenation does not perform well for all languages, as it depends on the dictionaries present on the device, which are not always of the highest quality.</dd>
</dl><dl> 
<dt><b>--kepub-disable-hyphenation</b></dt> 
<dd>Override all hyphenation settings in book, forcefully disabling hyphenation completely.</dd>
</dl><dl> 
<dt><b>--kepub-hyphenation-limit-lines</b></dt> 
<dd>Maximum consecutive hyphenated lines.</dd>
</dl><dl> 
<dt><b>--kepub-hyphenation-min-chars</b></dt> 
<dd>Minimum word length to hyphenate, in characters.</dd>
</dl><dl> 
<dt><b>--kepub-hyphenation-min-chars-after</b></dt> 
<dd>Minimum characters after hyphens.</dd>
</dl><dl> 
<dt><b>--kepub-hyphenation-min-chars-before</b></dt> 
<dd>Minimum characters before hyphens.</dd>
</dl><dl> 
<dt><b>--kepub-max-image-size</b></dt> 
<dd>The maximum image size (width x height). A value of profile means use the screen size from the output profile. A value of none means no maximum size is specified. For example, a value of 100x200 will cause all images to be resized so that their width is no more than 100 pixels and their height is no more than 200 pixels. Note that this only affects the size of the actual image files themselves. Any given image may be rendered at a different size depending on the styling applied to it in the document.</dd>
</dl><dl> 
<dt><b>--kepub-prefer-justification</b></dt> 
<dd>The KEPUB renderer on the Kobo has a bug when text justification is turned on. It will either not justify text properly or when highlighting there will be gaps between neighboring highlighted parts of text. By default, calibre generates KEPUB that avoid the highlighting gaps at the expense of worse text justification. This option reverses that tradeoff. Use this option if you use justification when reading on your Kobo device.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>LIT OUTPUT OPTIONS</h2> <dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>LRF OUTPUT OPTIONS</h2> <dl> 
<dt><b>--enable-autorotation</b></dt> 
<dd>Enable auto-rotation of images that are wider than the screen width.</dd>
</dl><dl> 
<dt><b>--header</b></dt> 
<dd>Add a header to all the pages with title and author.</dd>
</dl><dl> 
<dt><b>--header-format</b></dt> 
<dd>Set the format of the header. %a is replaced by the author and %t by the title. Default is %t by %a</dd>
</dl><dl> 
<dt><b>--header-separation</b></dt> 
<dd>Add extra spacing below the header. Default is 0 pt.</dd>
</dl><dl> 
<dt><b>--minimum-indent</b></dt> 
<dd>Minimum paragraph indent (the indent of the first line of a paragraph) in pts. Default: 0</dd>
</dl><dl> 
<dt><b>--mono-family</b></dt> 
<dd>The monospace family of fonts to embed</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--render-tables-as-images</b></dt> 
<dd>This option has no effect</dd>
</dl><dl> 
<dt><b>--sans-family</b></dt> 
<dd>The sans-serif family of fonts to embed</dd>
</dl><dl> 
<dt><b>--serif-family</b></dt> 
<dd>The serif family of fonts to embed</dd>
</dl><dl> 
<dt><b>--text-size-multiplier-for-rendered-tables</b></dt> 
<dd>Multiply the size of text in rendered tables by this factor. Default is 1.0</dd>
</dl><dl> 
<dt><b>--wordspace</b></dt> 
<dd>Set the space between words in pts. Default is 2.5</dd>
</dl><h2>MOBI OUTPUT OPTIONS</h2> <dl> 
<dt><b>--dont-compress</b></dt> 
<dd>Disable compression of the file contents.</dd>
</dl><dl> 
<dt><b>--extract-to</b></dt> 
<dd>Extract the contents of the generated MOBI file to the specified folder. The contents of the folder are first deleted, so be careful.</dd>
</dl><dl> 
<dt><b>--mobi-file-type</b></dt> 
<dd>By default calibre generates MOBI files that contain the old MOBI 6 format. This format is compatible with all devices. However, by changing this setting, you can tell calibre to generate MOBI files that contain both MOBI 6 and the new KF8 format, or only the new KF8 format. KF8 has more features than MOBI 6, but only works with newer Kindles. Allowed values: old, both, new</dd>
</dl><dl> 
<dt><b>--mobi-ignore-margins</b></dt> 
<dd>Ignore margins in the input document. If False, then the MOBI output plugin will try to convert margins specified in the input document, otherwise it will ignore them.</dd>
</dl><dl> 
<dt><b>--mobi-keep-original-images</b></dt> 
<dd>By default calibre converts all images to JPEG format in the output MOBI file. This is for maximum compatibility as some older MOBI viewers have problems with other image formats. This option tells calibre not to do this. Useful if your document contains lots of GIF/PNG images that become very large when converted to JPEG.</dd>
</dl><dl> 
<dt><b>--mobi-toc-at-start</b></dt> 
<dd>When adding the Table of Contents to the book, add it at the start of the book instead of the end. Not recommended.</dd>
</dl><dl> 
<dt><b>--no-inline-toc</b></dt> 
<dd>Don<b>'</b>t add Table of Contents to the book. Useful if the book has its own table of contents.</dd>
</dl><dl> 
<dt><b>--personal-doc</b></dt> 
<dd>Tag for MOBI files to be marked as personal documents. This option has no effect on the conversion. It is used only when sending MOBI files to a device. If the file being sent has the specified tag, it will be marked as a personal document when sent to the Kindle. Use the value * to match all books.</dd>
</dl><dl> 
<dt><b>--prefer-author-sort</b></dt> 
<dd>When present, use author sort field as author.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--share-not-sync</b></dt> 
<dd>Enable sharing of book content via Facebook etc. on the Kindle. WARNING: Using this feature means that the book will not auto sync its last read position on multiple devices. Complain to Amazon.</dd>
</dl><dl> 
<dt><b>--toc-title</b></dt> 
<dd>Title for any generated inline table of contents.</dd>
</dl><h2>OEB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>PDB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--format, -f</b></dt> 
<dd>Format to use inside the PDB container. Choices are: doc, ereader, ztxt</dd>
</dl><dl> 
<dt><b>--inline-toc</b></dt> 
<dd>Add Table of Contents to beginning of the book.</dd>
</dl><dl> 
<dt><b>--pdb-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is cp1252. Note: This option is not honored by all formats.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>PDF OUTPUT OPTIONS</h2> <dl> 
<dt><b>--custom-size</b></dt> 
<dd>Custom size of the document. Use the form width x height e.g. <i>123x321</i> to specify the width and height. This overrides any specified paper-size.</dd>
</dl><dl> 
<dt><b>--paper-size</b></dt> 
<dd>The size of the paper. This size will be overridden when a non default output profile is used. Default is letter. Choices are a0, a1, a2, a3, a4, a5, a6, b0, b1, b2, b3, b4, b5, b6, legal, letter</dd>
</dl><dl> 
<dt><b>--pdf-add-toc</b></dt> 
<dd>Add a Table of Contents at the end of the PDF that lists page numbers. Useful if you want to print out the PDF. If this PDF is intended for electronic use, use the PDF Outline instead.</dd>
</dl><dl> 
<dt><b>--pdf-default-font-size</b></dt> 
<dd>The default font size (in pixels)</dd>
</dl><dl> 
<dt><b>--pdf-footer-template</b></dt> 
<dd>An HTML template used to generate footers on every page. The strings _PAGENUM_, _TITLE_, _AUTHOR_ and _SECTION_ will be replaced by their current values.</dd>
</dl><dl> 
<dt><b>--pdf-header-template</b></dt> 
<dd>An HTML template used to generate headers on every page. The strings _PAGENUM_, _TITLE_, _AUTHOR_ and _SECTION_ will be replaced by their current values.</dd>
</dl><dl> 
<dt><b>--pdf-hyphenate</b></dt> 
<dd>Break long words at the end of lines. This can give the text at the right margin a more even appearance. Note that depending on the fonts used this option can break the copying of text from the PDF file.</dd>
</dl><dl> 
<dt><b>--pdf-mark-links</b></dt> 
<dd>Surround all links with a red box, useful for debugging.</dd>
</dl><dl> 
<dt><b>--pdf-mono-family</b></dt> 
<dd>The font family used to render monospace fonts. Will work only if the font is available system-wide.</dd>
</dl><dl> 
<dt><b>--pdf-mono-font-size</b></dt> 
<dd>The default font size for monospaced text (in pixels)</dd>
</dl><dl> 
<dt><b>--pdf-no-cover</b></dt> 
<dd>Do not insert the book cover as an image at the start of the document. If you use this option, the book cover will be discarded.</dd>
</dl><dl> 
<dt><b>--pdf-odd-even-offset</b></dt> 
<dd>Shift the text horizontally by the specified offset (in pts). On odd numbered pages, it is shifted to the right and on even numbered pages to the left. Use negative numbers for the opposite effect. Note that this setting is ignored on pages where the margins are smaller than the specified offset. Shifting is done by setting the PDF CropBox, not all software respects the CropBox.</dd>
</dl><dl> 
<dt><b>--pdf-page-margin-bottom</b></dt> 
<dd>The size of the bottom page margin, in pts. Default is 72pt. Overrides the common bottom page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--pdf-page-margin-left</b></dt> 
<dd>The size of the left page margin, in pts. Default is 72pt. Overrides the common left page margin setting.</dd>
</dl><dl> 
<dt><b>--pdf-page-margin-right</b></dt> 
<dd>The size of the right page margin, in pts. Default is 72pt. Overrides the common right page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--pdf-page-margin-top</b></dt> 
<dd>The size of the top page margin, in pts. Default is 72pt. Overrides the common top page margin setting, unless set to zero.</dd>
</dl><dl> 
<dt><b>--pdf-page-number-map</b></dt> 
<dd>Adjust page numbers, as needed. Syntax is a JavaScript expression for the page number. For example, <b>&quot;</b>if (n &lt; 3) 0; else n - 3;<b>&quot;</b>, where n is current page number.</dd>
</dl><dl> 
<dt><b>--pdf-page-numbers</b></dt> 
<dd>Add page numbers to the bottom of every page in the generated PDF file. If you specify a footer template, it will take precedence over this option.</dd>
</dl><dl> 
<dt><b>--pdf-sans-family</b></dt> 
<dd>The font family used to render sans-serif fonts. Will work only if the font is available system-wide.</dd>
</dl><dl> 
<dt><b>--pdf-serif-family</b></dt> 
<dd>The font family used to render serif fonts. Will work only if the font is available system-wide.</dd>
</dl><dl> 
<dt><b>--pdf-standard-font</b></dt> 
<dd>The type of font family used to render font for which no font family is specified.</dd>
</dl><dl> 
<dt><b>--pdf-use-document-margins</b></dt> 
<dd>Use the page margins specified in the input document via @page CSS rules. This will cause the margins specified in the conversion settings to be ignored. If the document does not specify page margins, the conversion settings will be used as a fallback.</dd>
</dl><dl> 
<dt><b>--preserve-cover-aspect-ratio</b></dt> 
<dd>Preserve the aspect ratio of the cover, instead of stretching it to fill the full first page of the generated PDF.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--toc-title</b></dt> 
<dd>Title for generated table of contents.</dd>
</dl><dl> 
<dt><b>--uncompressed-pdf</b></dt> 
<dd>Generate an uncompressed PDF, useful for debugging.</dd>
</dl><dl> 
<dt><b>--unit, -u</b></dt> 
<dd>The unit of measure for page sizes. Default is inch. Choices are millimeter, centimeter, point, inch, pica, didot, cicero, devicepixel Note: This does not override the unit for margins!</dd>
</dl><dl> 
<dt><b>--use-profile-size</b></dt> 
<dd>Instead of using the paper size specified in the PDF Output options, use a paper size corresponding to the current output profile. Useful if you want to generate a PDF for viewing on a specific device.</dd>
</dl><h2>PML OUTPUT OPTIONS</h2> <dl> 
<dt><b>--full-image-depth</b></dt> 
<dd>Do not reduce the size or bit depth of images. Images have their size and depth reduced by default to accommodate applications that can not convert images on their own such as Dropbook.</dd>
</dl><dl> 
<dt><b>--inline-toc</b></dt> 
<dd>Add Table of Contents to beginning of the book.</dd>
</dl><dl> 
<dt><b>--pml-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is cp1252.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>RB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--inline-toc</b></dt> 
<dd>Add Table of Contents to beginning of the book.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>RTF OUTPUT OPTIONS</h2> <dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><h2>SNB OUTPUT OPTIONS</h2> <dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--snb-dont-indent-first-line</b></dt> 
<dd>Specify whether or not to insert two space characters to indent the first line of each paragraph.</dd>
</dl><dl> 
<dt><b>--snb-full-screen</b></dt> 
<dd>Resize all the images for full screen mode.</dd>
</dl><dl> 
<dt><b>--snb-hide-chapter-name</b></dt> 
<dd>Specify whether or not to hide the chapter title for each chapter. Useful for image-only output (eg. comics).</dd>
</dl><dl> 
<dt><b>--snb-insert-empty-line</b></dt> 
<dd>Specify whether or not to insert an empty line between two paragraphs.</dd>
</dl><dl> 
<dt><b>--snb-max-line-length</b></dt> 
<dd>The maximum number of characters per line. This splits on the first space before the specified value. If no space is found the line will be broken at the space after and will exceed the specified value. Also, there is a minimum of 25 characters. Use 0 to disable line splitting.</dd>
</dl><dl> 
<dt><b>--snb-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is utf-8.</dd>
</dl><h2>TCR OUTPUT OPTIONS</h2> <dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--tcr-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is utf-8.</dd>
</dl><h2>TXT OUTPUT OPTIONS</h2> <dl> 
<dt><b>--force-max-line-length</b></dt> 
<dd>Force splitting on the max-line-length value when no space is present. Also allows max-line-length to be below the minimum</dd>
</dl><dl> 
<dt><b>--inline-toc</b></dt> 
<dd>Add Table of Contents to beginning of the book.</dd>
</dl><dl> 
<dt><b>--keep-color</b></dt> 
<dd>Do not remove font color from output. This is only useful when TXT output formatting is set to textile. Textile is the only formatting that supports setting font color. If this option is not specified font color will not be set and default to the color displayed by the reader (generally this is black).</dd>
</dl><dl> 
<dt><b>--keep-image-references</b></dt> 
<dd>Do not remove image references within the document. This is only useful when paired with a TXT output formatting option that is not none because links are always removed with plain text output.</dd>
</dl><dl> 
<dt><b>--keep-links</b></dt> 
<dd>Do not remove links within the document. This is only useful when paired with a TXT output formatting option that is not none because links are always removed with plain text output.</dd>
</dl><dl> 
<dt><b>--max-line-length</b></dt> 
<dd>The maximum number of characters per line. This splits on the first space before the specified value. If no space is found the line will be broken at the space after and will exceed the specified value. Also, there is a minimum of 25 characters. Use 0 to disable line splitting.</dd>
</dl><dl> 
<dt><b>--newline, -n</b></dt> 
<dd>Type of newline to use. Options are [<b>'</b>old_mac<b>'</b>, <b>'</b>system<b>'</b>, <b>'</b>unix<b>'</b>, <b>'</b>windows<b>'</b>]. Default is <b>'</b>system<b>'</b>. Use <b>'</b>old_mac<b>'</b> for compatibility with Mac OS 9 and earlier. For macOS use <b>'</b>unix<b>'</b>. <b>'</b>system<b>'</b> will default to the newline type used by this OS.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--txt-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is utf-8.</dd>
</dl><dl> 
<dt><b>--txt-output-formatting</b></dt> 
<dd>Formatting used within the document. * plain: Plain text * markdown: Markdown formatted text * textile: Textile formatted text</dd>
</dl><dl> 
<dt><b>--use-alt-text-for-images</b></dt> 
<dd>Replace images with the text from the alt attribute, if any. Ignored if the option to keep image references is specified.</dd>
</dl><h2>TXTZ OUTPUT OPTIONS</h2> <dl> 
<dt><b>--force-max-line-length</b></dt> 
<dd>Force splitting on the max-line-length value when no space is present. Also allows max-line-length to be below the minimum</dd>
</dl><dl> 
<dt><b>--inline-toc</b></dt> 
<dd>Add Table of Contents to beginning of the book.</dd>
</dl><dl> 
<dt><b>--keep-color</b></dt> 
<dd>Do not remove font color from output. This is only useful when TXT output formatting is set to textile. Textile is the only formatting that supports setting font color. If this option is not specified font color will not be set and default to the color displayed by the reader (generally this is black).</dd>
</dl><dl> 
<dt><b>--keep-image-references</b></dt> 
<dd>Do not remove image references within the document. This is only useful when paired with a TXT output formatting option that is not none because links are always removed with plain text output.</dd>
</dl><dl> 
<dt><b>--keep-links</b></dt> 
<dd>Do not remove links within the document. This is only useful when paired with a TXT output formatting option that is not none because links are always removed with plain text output.</dd>
</dl><dl> 
<dt><b>--max-line-length</b></dt> 
<dd>The maximum number of characters per line. This splits on the first space before the specified value. If no space is found the line will be broken at the space after and will exceed the specified value. Also, there is a minimum of 25 characters. Use 0 to disable line splitting.</dd>
</dl><dl> 
<dt><b>--newline, -n</b></dt> 
<dd>Type of newline to use. Options are [<b>'</b>old_mac<b>'</b>, <b>'</b>system<b>'</b>, <b>'</b>unix<b>'</b>, <b>'</b>windows<b>'</b>]. Default is <b>'</b>system<b>'</b>. Use <b>'</b>old_mac<b>'</b> for compatibility with Mac OS 9 and earlier. For macOS use <b>'</b>unix<b>'</b>. <b>'</b>system<b>'</b> will default to the newline type used by this OS.</dd>
</dl><dl> 
<dt><b>--pretty-print</b></dt> 
<dd>If specified, the output plugin will try to create output that is as human readable as possible. May not have any effect for some output plugins.</dd>
</dl><dl> 
<dt><b>--txt-output-encoding</b></dt> 
<dd>Specify the character encoding of the output document. The default is utf-8.</dd>
</dl><dl> 
<dt><b>--txt-output-formatting</b></dt> 
<dd>Formatting used within the document. * plain: Plain text * markdown: Markdown formatted text * textile: Textile formatted text</dd>
</dl><dl> 
<dt><b>--use-alt-text-for-images</b></dt> 
<dd>Replace images with the text from the alt attribute, if any. Ignored if the option to keep image references is specified.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
