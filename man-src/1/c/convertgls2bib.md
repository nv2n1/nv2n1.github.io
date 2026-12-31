---

title: "convertgls2bib(1)"
name: "convertgls2bib"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertgls2bib/"
description: "convertgls2bib – Converts a .tex file containing glossary definitions using commands like \"\\newglossaryentry\" and \"\\newacronym\" to a .bib file in the format required for bib2gls."
---

<pre><code>convertgls2bib [option]+ texfile bibfile</code></pre><h2>DESCRIPTION</h2>
<p>Converts a <b>.tex</b> file containing glossary definitions using commands like &quot;\newglossaryentry&quot; and &quot;\newacronym&quot; to a <b>.bib</b> file in the format required for <b>bib2gls</b>. Distributed with <i>bib2gls</i>.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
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
<dd>Ignore all the fields in the comma-separated <i>list</i>. If the list includes <b>sort</b>, <b>type</b> or <b>category</b> it will automatically implement the corresponding <b>--ignore-sort</b>, <b>--ignore-type</b> or <b>--ignore-category</b> option. Each item in the list should identify the field by its original case-sensitive key. <p>This option is cumulative.</p> </dd> 
<dt><b>--no-ignore-fields</b></dt> 
<dd>Cancels the effect of <b>--ignore-fields</b>.</dd> 
<dt><b>--ignore-category</b></dt> 
<dd>Omit the <b>category</b> field. Default if <b>--split-on-category</b>.</dd> 
<dt><b>--no-ignore-category</b></dt> 
<dd>Don't omit the <b>category</b> field. Default unless <b>--split-on-category</b>.</dd> 
<dt><b>--ignore-type</b></dt> 
<dd>Omit the <b>type</b> field. Default if <b>--split-on-type</b>.</dd> 
<dt><b>--no-ignore-type</b></dt> 
<dd>Don't omit the <b>type</b> field. Default unless <b>--split-on-type</b>.</dd> 
<dt><b>--ignore-sort</b></dt> 
<dd>Ignore the <b>sort</b> field (default).</dd> 
<dt><b>--no-ignore-sort</b></dt> 
<dd>Don't ignore the <b>sort</b> field.</dd>
</dl> <h3>OUTPUT FILE OPTIONS</h3>
<dl> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite existing .bib files. Default unless <b>--split-on-type</b> used.</dd> 
<dt><b>--no-overwrite</b></dt> 
<dd>Don't overwrite existing .bib files. Default if <b>--split-on-type</b> used.</dd> 
<dt><b>--split-on-type</b> or <b>-t</b></dt> 
<dd>Split the entries into separate files according to the <b>type</b> field. This option automatically implements <b>--ignore-type</b> and <b>--no-overwrite</b>.</dd> 
<dt><b>--no-split-on-type</b></dt> 
<dd>Don't split the entries into separate files according to the <b>type</b> field (default).</dd> 
<dt><b>--split-on-category</b> or <b>-c</b></dt> 
<dd>Split the entries into separate files according to the <b>category</b> field. This option automatically implements <b>--ignore-category</b> and <b>--no-overwrite</b>.</dd> 
<dt><b>--no-split-on-category</b></dt> 
<dd>Don't split the entries into separate files according to the <b>category</b> field (default).</dd>
</dl> <h3>ADJUSTMENT OPTIONS</h3>
<dl> 
<dt><b>--absorb-see</b></dt> 
<dd>Absorb &quot;\glssee&quot; and &quot;\glsxtrindexseealso&quot; into the data (default).</dd> 
<dt><b>--no-absorb-see</b></dt> 
<dd>Don't absorb &quot;\glssee&quot; and &quot;\glsxtrindexseealso&quot; into the data.</dd> 
<dt><b>--index-conversion</b> or <b>-i</b></dt> 
<dd>Any entries that would normally be converted to @entry that don't have a description or just have the description set to &quot;\nopostdesc&quot; or &quot;\glsxtrnopostpunc&quot; will be converted to @index and the <b>description</b> field will be omitted.</dd> 
<dt><b>--no-index-conversion</b></dt> 
<dd>Don't use @index instead of @entry if the description is empty or just &quot;\nopostdesc&quot; or &quot;\glsxtrnopostpunc&quot; (default).</dd> 
<dt><b>--space-sub</b> <i>value</i> or <b>-s</b> <i>value</i></dt> 
<dd>Substitute spaces in labels with <i>value</i>.</dd> 
<dt><b>--field-map</b> <i>mappings</i> or <b>-m</b> <i>mappings</i></dt> 
<dd>Add source key to destination field label mapping. The argument should be a comma-separated list of <i>src-field</i>=<i>dest-field</i> pairs. This option is cumulative. <p>The deprecated <b>--key-map</b> is a synonym of <b>--field-map</b>.</p> </dd> 
<dt><b>--no-field-map</b></dt> 
<dd>Cancels all mappings applied with <b>--field-map</b>. The deprecated <b>--no-key-map</b> is a synonym of <b>--field-map</b>.</dd> 
<dt><b>--internal-field-map</b> <i>mappings</i></dt> 
<dd>Adds the given mappings to the default set of internal field to key mappings. (For example, <b>desc</b> is the internal field label of the <b>description</b> key.) This option is cumulative. <p>This option is only needed if the internal field label is supplied in the argument of command such as &quot;\glssetnoexpandfield&quot;.</p> </dd>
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
</pre> <h2>AUTHOR</h2>
<p>Nicola L. C. Talbot, &lt;https://www.dickimaw-books.com/&gt;</p>
