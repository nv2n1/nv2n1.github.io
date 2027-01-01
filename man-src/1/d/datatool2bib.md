---
title: "datatool2bib(1)"
name: "datatool2bib"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datatool2bib/"
description: "datatool2bib – Converts a .tex file containing datatool.sty databases to a .bib file in the format required for bib2gls."
---

<pre><code>datatool2bib [option]+ in-file bibfile</code></pre><h2>DESCRIPTION</h2>
<p>Converts a <i>.tex</i> file containing <i>datatool.sty</i> databases to a <i>.bib</i> file in the format required for <b>bib2gls</b>. Distributed with <i>bib2gls</i>.</p>
<p>The TeX Parser Library is used to parse the input, which may be a DTLTEX or DBTEX file or a file that contains database construction commands, such as &quot;\DTLnewdb&quot; or &quot;\DTLaction&quot;. The input file may also be a CSV file if used with <b>--read</b>.</p>
<p>The <b>datatool</b> and <b>datagidx</b> are automatically implemented so the input file does not need to include either them with &quot;\usepackage&quot;. In general, it's best not to include the entire document but instead input a file that just contains the database construction commands, as the TeX Parser Library only has a limited set of commands that it recognises.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>--version</b> or <b>-v</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>--silent</b> or <b>--quiet</b> or <b>-q</b></dt> 
<dd>Suppress all messages except for errors.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Switch on verbose mode.</dd> 
<dt><b>--no-verbose</b></dt> 
<dd>Switch off verbose mode.</dd> 
<dt><b>--debug</b> [<i>n</i>]</dt> 
<dd>Display debugging messages.</dd> 
<dt><b>--debug-mode</b> <i>setting</i></dt> 
<dd>May be used instead of <b>--debug</b> where the level number is difficult to remember. Value same as for <b>bib2gls</b>'s <b>--debug-mode</b> option.</dd> 
<dt><b>--no-debug</b></dt> 
<dd>Switch off debugging mode. Equivalent to <b>--debug</b> <b>0</b>.</dd> 
<dt><b>--log-file</b> <i>filename</i></dt> 
<dd>Log messages to given file. Intended primarily for debugging messages so enabling debug mode will automatically create a transcript file, but otherwise a file won't be created unless this option is used.</dd>
</dl> <h3>ENCOSING AND LOCALISATION OPTIONS</h3>
<dl> 
<dt><b>--texenc</b> <i>name</i></dt> 
<dd>Set the character encoding to <i>name</i> for the input <b>.tex</b> files.</dd> 
<dt><b>--bibenc</b> <i>name</i></dt> 
<dd>Set the character encoding to <i>name</i> for the output <b>.bib</b> files.</dd> 
<dt><b>--locale</b> <i>lang tag</i></dt> 
<dd>Use the language resource files associated with the given language tag <i>lang tag</i>. If there isn't an appropriate file, the <b>en</b> (English) file will be used.</dd>
</dl> <h3>FILTERING OPTIONS</h3>
<dl> 
<dt><b>--preamble-only</b> or <b>-p</b></dt> 
<dd>Only parse the document preamble. That is, stop parsing if &quot;\begin{document}&quot; encountered.</dd> 
<dt><b>--no-preamble-only</b></dt> 
<dd>Parse the entire document (default).</dd> 
<dt><b>--ignore-fields</b> <i>list</i> or <b>-f</b> <i>list</i></dt> 
<dd>Ignore all the fields in the comma-separated <i>list</i>. Each item in the list should identify the field by its original case-sensitive column key. <p>This option is cumulative.</p> </dd> 
<dt><b>--no-ignore-fields</b></dt> 
<dd>Cancels the effect of <b>--ignore-fields</b>.</dd> 
<dt><b>--skip-datagidx</b></dt> 
<dd>Skip the special <b>datagidx</b> internal database. (Default.)</dd> 
<dt><b>--no-skip-datagidx</b></dt> 
<dd>Don't skip the special <b>datagidx</b> internal database.</dd>
</dl> <h3>OUTPUT FILE OPTIONS</h3>
<dl> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite existing .bib files.</dd> 
<dt><b>--no-overwrite</b></dt> 
<dd>Don't overwrite existing .bib files.</dd> 
<dt><b>--split</b></dt> 
<dd>Split the entries into separate files according to the database.</dd> 
<dt><b>--no-split</b></dt> 
<dd>Don't split the entries into separate files (default).</dd>
</dl> <h3>ADJUSTMENT OPTIONS</h3>
<dl> 
<dt><b>--space-sub</b> <i>value</i> or <b>-s</b> <i>value</i></dt> 
<dd>Substitute spaces in labels with <i>value</i>.</dd> 
<dt><b>--field-map</b> <i>mappings</i> or <b>-m</b> <i>mappings</i></dt> 
<dd>Add source column key to destination field label mappings. The argument should be a comma-separated list of <i>col-key</i>=<i>bib-field</i> pairs. This option is cumulative.</dd> 
<dt><b>--no-field-map</b></dt> 
<dd>Cancels all mappings applied with <b>--field-map</b>.</dd> 
<dt><b>--index-conversion</b> or <b>-i</b></dt> 
<dd>Any entries that would normally be converted to @entry that don't have a <b>description</b> field will be converted to @index.</dd> 
<dt><b>--no-index-conversion</b></dt> 
<dd>Don't replace @entry with @index if the description is missing (default).</dd> 
<dt><b>--detect-symbols</b></dt> 
<dd>Attempt to detect entries that should be @symbol or @number based on the value of the <b>name</b> field.</dd> 
<dt><b>--no-detect-symbols</b></dt> 
<dd>Don't attempt symbol detection (default).</dd> 
<dt><b>--label</b> <i>col-key</i> or <b>-L</b></dt> 
<dd>Use column identified by <i>col-key</i> for the entry label. The default column key is <b>Label</b> so if the database doesn't have a column with this key, you will either need to specify a column with <b>--label</b> or use <b>--auto-label</b>. This option is ignored with <b>--auto-label</b>.</dd> 
<dt><b>--auto-label</b> or <b>-a</b></dt> 
<dd>Auto-generate entry labels instead of using a column value.</dd> 
<dt><b>--no-auto-label</b></dt> 
<dd>Don't auto-generate entry labels. Use the column identified by <b>--label</b> for the entry label. (Default.)</dd> 
<dt><b>--auto-label-prefix</b> <i>prefix</i></dt> 
<dd>Use <i>prefix</i> when auto-generating entry labels. Ignored with <b>--no-auto-label</b>.</dd> 
<dt><b>--adjust-gls</b></dt> 
<dd>Adjust labels in commands like &quot;\gls&quot; in field values. (Default.) This will also replace the <i>datagidx.sty</i> commands like &quot;\glsnl&quot; with the closest <i>glossaries.sty</i> equivalent.</dd> 
<dt><b>--no-adjust-gls</b></dt> 
<dd>Don't adjust labels in commands like &quot;\gls&quot; in field values.</dd> 
<dt><b>--dependency-field</b> <i>field-name</i></dt> 
<dd>Sets the name of the dependency field. Has no effect with <b>--no-strip-glsadd</b>. With <b>--strip-glsadd</b>, the label from the stripped &quot;\glsadd&quot; argument will be added to the field identified by <i>field-name</i>. The default is <b>dependency</b> which will be ignored by <b>bib2gls</b> unless instructed otherwise (via field aliasing etc).</dd> 
<dt><b>--no-dependency-field</b></dt> 
<dd>Don't save labels from any stripped &quot;\glsadd&quot; instances.</dd> 
<dt><b>--strip</b></dt> 
<dd>Switch on all strip options.</dd> 
<dt><b>--no-strip</b></dt> 
<dd>Switch off all strip options.</dd> 
<dt><b>--strip-glsadd</b></dt> 
<dd>Strip &quot;\glsadd&quot; and its argument from field values. (Default.)</dd> 
<dt><b>--no-strip-glsadd</b></dt> 
<dd>Don't strip &quot;\glsadd&quot; from field values.</dd> 
<dt><b>--strip-acronym-font</b></dt> 
<dd>Strip &quot;\acronymfont&quot; from field values. (Default.)</dd> 
<dt><b>--no-strip-acronym-font</b></dt> 
<dd>Don't strip &quot;\acronymfont&quot; from field values.</dd> 
<dt><b>--strip-acronym-text</b></dt> 
<dd>Strip <b>text</b> field for acronyms identified by &quot;\newacro&quot;. (Default.)</dd> 
<dt><b>--no-strip-acronym-text</b></dt> 
<dd>Don't strip <b>text</b> field for acronyms.</dd> 
<dt><b>--strip-acronym-name</b></dt> 
<dd>Strip <b>name</b> field for acronyms identified by &quot;\newacro&quot;. (Default.)</dd> 
<dt><b>--no-strip-acronym-name</b></dt> 
<dd>Don't strip <b>name</b> field for acronyms.</dd> 
<dt><b>--strip-case-change</b></dt> 
<dd>Strip known case-changing commands (such as &quot;\makefirstuc&quot; or &quot;\capitalisewords&quot;) from field values.</dd> 
<dt><b>--nostrip-case-change</b></dt> 
<dd>Don't strip case-changing commands. (Default.)</dd>
</dl> <h3>OTHER OPTIONS</h3>
<p>These options correspond to features introduced to <i>datatool.sty</i> version 3.0, which has a setting that stores the numeric value and currency symbol (where applicable) when parsing data. The original string (formatted number), numeric value and currency symbol are stored in a special datum format, which ordinarily expands to its original formatted text but also allows the previously parsed information to be easily extracted without having to reparse the data.</p>
<dl> 
<dt><b>--setup</b> <i>options</i></dt> 
<dd>Implement &quot;\DTLsetup{&quot;<i>options</i>&quot;}&quot; at the start. This can include options such as &quot;store-datum&quot;, &quot;new-value-expand&quot;, &quot;new-value-trim&quot; and &quot;default-name&quot;.</dd> 
<dt><b>--read</b> <i>options</i></dt> 
<dd>Instead of simply parsing the input file as a normal <i>.tex</i> file, the source is presented to the TeX parser as &quot;\DTLread[&quot;<i>options</i>&quot;]{&quot;<i>in-file</i>&quot;}&quot; where the options can be used to specify the file format (for example, &quot;format=tsv&quot;). <p>If the <i>options</i> list is empty (after trimming white space) then this becomes equivalent to <b>--no-read</b>.</p> </dd> 
<dt><b>--no-read</b></dt> 
<dd>The input file is parsed as a normal <i>.tex</i> file, which may be the complete document or a file that can be &quot;\input&quot; into a document. (Default.)</dd> 
<dt><b>--save-value</b> <i>suffix</i></dt> 
<dd>If a field value is parsed and identified as numeric, the unformatted numeric value will be saved in a field whose name is constructed from the original field name followed by the given <i>suffix</i>.</dd> 
<dt><b>--no-save-value</b></dt> 
<dd>Don't save numeric value in a separate field. (Default.)</dd> 
<dt><b>--save-currency</b> <i>suffix</i></dt> 
<dd>If a field value is parsed and identified as currency data, the currency symbol will be saved in a field whose name is constructed from the original field name followed by the given <i>suffix</i>.</dd> 
<dt><b>--no-save-currency</b></dt> 
<dd>Don't save currency symbol in a separate field. (Default.)</dd> 
<dt><b>--save-datum</b></dt> 
<dd>Equivalent to:  <pre>        --save-value '-value' --save-currency '-currency'
    </pre> </dd> 
<dt><b>--no-save-datum</b></dt> 
<dd>Equivalent to <b>--no-save-value</b> <b>--no-save-currency</b>.</dd>
</dl> <h2>REQUIRES</h2>
<p>Java 8 and a TeX distribution.</p> <h2>LICENSE</h2>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>RECOMMENDED READING</h2>
<p>The bib2gls manual:</p>

<pre>        texdoc bib2gls
</pre>
<p>The glossaries-extra manual:</p>

<pre>        texdoc glossaries-extra
</pre>
<p>The glossaries manual:</p>

<pre>        texdoc glossaries
</pre>
<p>The datatool manual:</p>

<pre>        texdoc datatool
</pre> <h2>AUTHOR</h2>
<p>Nicola L. C. Talbot, &lt;https://www.dickimaw-books.com/&gt;</p>
