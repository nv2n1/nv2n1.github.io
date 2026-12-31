---

title: "bib2gls(1)"
name: "bib2gls"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bib2gls/"
description: "bib2gls is designed to work with the glossaries-extra LaTeX package."
---

<pre><code>bib2gls [option]+ auxfile</code></pre><h2>DESCRIPTION</h2>
<p><b>bib2gls</b> is designed to work with the <b>glossaries-extra</b> LaTeX package. (The <b>record</b> package option is required.) The application performs two functions in one: (1) selects entries from .bib files according to information found in the <i>auxfile</i> (similar to <b>bibtex</b>); (2) hierarchically sorts entries and collates location lists (similar to <b>makeindex</b> and <b>xindy</b>). The .aux extension may be omitted from <i>auxfile</i>.</p>
<p>The <i>auxfile</i> (and corresponding .log file) should either be in the current directory or in the directory specified by <b>--dir</b>. Bib files can either be relative to the directory the <i>auxfile</i> is in or in a location that can be found by kpsewhich.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--aux-input-action</b> <i>setting</i></dt> 
<dd>Determines what to do when <b>bib2gls</b> encounters &quot;\@input&quot; in the <i>aux</i> file. The <i>setting</i> may be one of:</dd>
</dl> <dl> 
<dt><b>follow</b></dt> 
<dd>Follow the reference (that is, input the file as usual).</dd> 
<dt><b>skip-after-bibglsaux</b> (or <b>skip after bibglsaux</b>)</dt> 
<dd>Follow the reference for each &quot;\@input&quot; encountered until &quot;\@bibgls@input&quot; is encountered, after which skip all remaining instances of &quot;\@input&quot; (default).</dd> 
<dt><b>skip</b></dt> 
<dd>Skip all instances of &quot;\@input&quot; (but not &quot;\@bibgls@input&quot; which is always followed).</dd>
</dl> <p>The &quot;\@bibgls@input&quot; command will be in the <i>aux</i> file if the package option &quot;bibglsaux&quot; has been used.</p> <dl> 
<dt><b>--break-space</b></dt> 
<dd>Interpret &quot;~&quot; (tilde) character and &quot;\nobreakspace&quot; as a normal space.</dd> 
<dt><b>--cite-as-record</b></dt> 
<dd>Treat &quot;\citation&quot; as an ignored record.</dd> 
<dt><b>--collapse-same-location-range</b></dt> 
<dd>Collapse an explicit range that has a duplicate start and end location into a normal record (default).</dd> 
<dt><b>--custom-packages</b> <i>list</i></dt> 
<dd>Instruct the TeX parser library to attempt to parse the packages listed in <i>list</i>. This is intended for simple custom packages that don't contain complex code.</dd> 
<dt><b>--datatool-sort-markers</b></dt> 
<dd>The interpreter will use the <i>datatool-base.sty</i> marker commands to match their localised definitions within &quot;\DTLsortwordlist&quot; (<i>datatool</i> v3.0+). You will need a sort method that doesn't ignore the control characters used by those commands.</dd> 
<dt><b>--date-in-header</b> (or <b>-D</b>)</dt> 
<dd>The header comment at the start of the <i>.glstex</i> file will include the file modification date.</dd> 
<dt><b>--debug</b> [<i>n</i>]</dt> 
<dd>Switch on the debug mode at the given setting <i>n</i>, which should be a non-negative integer. If <i>n</i> is <b>0</b> then the debug mode is switched off. If omitted, <i>n</i> is set to 1, which corresponds to <b>--debug-mode</b> <b>io</b>. Any positive number will enable all of <b>bib2gls</b>'s debugging messages. The amount of TeX Parser Library debugging messages depends on bitwise operation of <i>n</i>.</dd> 
<dt><b>--debug-mode</b> <i>setting</i></dt> 
<dd>May be used instead of <b>--debug</b> where the level number is difficult to remember. The <i>setting</i> may be a comma-separated list of any of the keywords:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Highest level (likely to result in a large transcript file). Equivalent to switching on all settings.</dd> 
<dt><b>catcode</b></dt> 
<dd>TeX Parser category code changes.</dd> 
<dt><b>cs</b></dt> 
<dd>TeX Parser command definitions.</dd> 
<dt><b>decl</b></dt> 
<dd>TeX Parser declarations.</dd> 
<dt><b>expansion</b></dt> 
<dd>TeX Parser expansions (may result in a large transcript file).</dd> 
<dt><b>expansion-list</b></dt> 
<dd>TeX Parser stack expansions (may result in a large transcript file).</dd> 
<dt><b>expansion-once</b></dt> 
<dd>TeX Parser one-level expansions.</dd> 
<dt><b>expansion-once-list</b></dt> 
<dd>TeX Parser one-level list expansions.</dd> 
<dt><b>io</b></dt> 
<dd>TeX Parser I/O operations (open, close and fetch token).</dd> 
<dt><b>popped</b></dt> 
<dd>TeX Parser stack popping.</dd> 
<dt><b>process</b></dt> 
<dd>TeX Parser macro process (may result in a large transcript file).</dd> 
<dt><b>process-generic-cs</b></dt> 
<dd>TeX Parser generic command process.</dd> 
<dt><b>process-stack</b></dt> 
<dd>TeX Parser stack process (may result in a large transcript file).</dd> 
<dt><b>process-stack-list</b></dt> 
<dd>TeX Parser detailed stack process (may result in a large transcript file).</dd> 
<dt><b>read</b></dt> 
<dd>TeX Parser codepoint read from file (likely to result in a large transcript file).</dd> 
<dt><b>sty-data</b></dt> 
<dd>TeX Parser data (typically relates to internal objects that don't have an analogous TeX macro). This includes data gathered from the aux file.</dd>
</dl> <p>For example: &quot;bib2gls --debug-mode io,catcode,sty-data mydoc&quot;</p> <dl> 
<dt><b>--default-encoding</b> <i>name</i></dt> 
<dd>Set the default character encoding for input and output files. If omitted, the JVM default encoding is assumed.</dd> 
<dt><b>--dir</b> <i>directory</i> (or <b>-d</b> &lt;directory&gt;)</dt> 
<dd>Files are relative to <i>directory</i>. (This doesn't change the current working directory.)</dd> 
<dt><b>--expand-fields</b></dt> 
<dd>Don't write &quot;\glsnoexpandfields&quot; to the <i>.glstex</i> file.</dd> 
<dt><b>--force-cross-resource-refs</b> or <b>-x</b></dt> 
<dd>Force cross-resource referencing mode on.</dd> 
<dt><b>--group</b> or <b>-g</b></dt> 
<dd>Add <b>group</b> field to entries.</dd> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>--ignore-packages</b> <i>list</i> (or <b>-k</b> <i>list</i>)</dt> 
<dd>Don't parse the log file for the packages listed in <i>list</i>. Note that <b>--packages</b> overrides this option, so if the same package is listed in both <b>--ignore-packages</b> and <b>--packages</b> then the interpreter will check if it's supported. This option has a cumulative action. Only known packages may be included in <i>list</i>.</dd> 
<dt><b>--interpret</b></dt> 
<dd>Use the TeX Parser Library to interpret known (La)TeX commands (default).</dd> 
<dt><b>--list-known-packages</b></dt> 
<dd>Lists all the packages that have are known to the TeX parser library and then exits (with exit code 0). Any of the listed packages may be used in <b>--packages</b> or <b>--ignore-packages</b>.</dd> 
<dt><b>--locale</b> <i>lang</i> (or <b>-l</b> <i>lang</i>)</dt> 
<dd>Use language resource file for <i>lang</i> (which should be an IETF locale tag).</dd> 
<dt><b>--log-encoding</b> <i>name</i></dt> 
<dd>Set the character encoding for the <i>log</i> files (which may not be the same as the encoding for the document LaTeX files).</dd> 
<dt><b>--log-file</b> <i>file</i> (or <b>-t</b> &lt;file&gt;)</dt> 
<dd>Set the transcript file.</dd> 
<dt><b>--merge-nameref-on</b> <i>rule</i></dt> 
<dd>Rule for merging locations created with the <b>record=nameref</b> package option (requires <i>glossaries-extra.sty</i> version 1.37+). The <i>rule</i> may be one of: <b>hcounter</b>, <b>href</b>, <b>title</b> or <b>location</b>.</dd> 
<dt><b>--merge-wrglossary-records</b></dt> 
<dd>Merge an entry's <b>wrglossary</b> records for the same page locations. (For use with the <b>indexcounter</b> package option.)</dd> 
<dt><b>--mfirstuc-math-protection</b></dt> 
<dd>Switch on the auto-insertion of an empty group for math-shift (&quot;$&quot;). <p>If <i>mfirstuc</i> v2.08+, <i>glossaries</i> v4.50+ and <i>glossaries-extra</i> v1.49+ are detected, the default will be <b>--no-mfirstuc-math-protection</b> as there should no longer be any need for this protection.</p> </dd> 
<dt><b>--mfirstuc-protection</b> <i>fields</i>|<b>all</b> (or <b>-u</b> <i>fields</i>|<b>all</b>)</dt> 
<dd>Insert an empty group if fields start with certain problematic commands to protect against case-changing commands like &quot;\Gls&quot;. <p>The default is to do this for all fields. To do this for only a subset of fields, set <i>fields</i> to a comma-separated list of fields (e.g. <b>name,short,long</b>). The keyword <b>all</b> indicates all fields.</p> <p>If <i>mfirstuc</i> v2.08+, <i>glossaries</i> v4.50+ and <i>glossaries-extra</i> v1.49+ are detected, the default will be <b>--no-mfirstuc-protection</b> as there should no longer be any need for this protection.</p> </dd> 
<dt><b>--nested-link-check</b> <i>list</i>|<b>none</b></dt> 
<dd>Check each field listed in <i>list</i> for potentially problematic nested link text. (Default list: name, text, plural, first, firstplural, short, shortplural, long, longplural, symbol). <p>If <b>none</b>, disable check.</p> </dd> 
<dt><b>--no-break-space</b></dt> 
<dd>Interpret &quot;~&quot; (tilde) and &quot;\nobreakspace&quot; as a non-breaking space (default).</dd> 
<dt><b>--no-cite-as-record</b></dt> 
<dd>Don't check for instances of &quot;\citation&quot; in the <i>.aux</i> file (default).</dd> 
<dt><b>--no-collapse-same-location-range</b></dt> 
<dd>Don't collapse an explicit range that has a duplicate start and end location into a normal record.</dd> 
<dt><b>--no-datatool-sort-markers</b></dt> 
<dd>The interpreter will use the normal definition of the <i>datatool-base.sty</i> sort marker commands.</dd> 
<dt><b>--no-date-in-header</b></dt> 
<dd>The header comment at the start of the <i>.glstex</i> file will not include the file modification date (default).</dd> 
<dt><b>--no-debug</b> (or <b>--nodebug</b>)</dt> 
<dd>Switch off debug mode. (Equivalent to <b>--debug</b> <b>0</b>)</dd> 
<dt><b>--no-expand-fields</b></dt> 
<dd>Write &quot;\glsnoexpandfields&quot; to the <i>.glstex</i> file (default).</dd> 
<dt><b>--no-force-cross-resource-refs</b></dt> 
<dd>Don't force cross-resource referencing mode on (default).</dd> 
<dt><b>--no-group</b></dt> 
<dd>Don't add <b>group</b> field to entries (default).</dd> 
<dt><b>--no-interpret</b></dt> 
<dd>Don't try interpreting (La)TeX commands. The TeX Parser Library will still be used to parse the <i>aux</i> and <i>bib</i> files.</dd> 
<dt><b>--no-merge-wrglossary-records</b></dt> 
<dd>Don't merge an entry's <b>wrglossary</b> records.</dd> 
<dt><b>--no-mfirstuc-math-protection</b></dt> 
<dd>Switch off the auto-insertion of an empty group for math-shift (&quot;$&quot;).</dd> 
<dt><b>--no-mfirstuc-protection</b></dt> 
<dd>Switch off the auto-insertion of an empty group for all fields.</dd> 
<dt><b>--no-nested-link-check</b></dt> 
<dd>Don't check for potentially problematic nested link text. (Equivalent to <b>--nested-link-check</b> <b>none</b>)</dd> 
<dt><b>--no-obey-aux-catcode</b></dt> 
<dd>Ignore category code changing commands encountered in the aux file.</dd> 
<dt><b>--no-provide-glossaries</b></dt> 
<dd>Don't write &quot;\provideignoredglossary*&quot; to the <i>.glstex</i> file to provide unknown glossaries except in documented situations (<b>master</b>, <b>secondary</b> and <b>trigger-type</b> resource options). This setting is the default.</dd> 
<dt><b>--no-record-count</b></dt> 
<dd>Don't add record count field to entries (default). This option automatically implements <b>--no-record-count-unit</b>.</dd> 
<dt><b>--no-record-count-unit</b></dt> 
<dd>Don't add unit record count field to entries (default).</dd> 
<dt><b>--no-replace-quotes</b></dt> 
<dd>Don't replace quote characters (default).</dd> 
<dt><b>--no-retain-formats</b></dt> 
<dd>Normal location merging rules apply (default).</dd> 
<dt><b>--no-shift-zero-sections</b></dt> 
<dd>Don't check for locations ending with &quot;.0&quot; (default).</dd> 
<dt><b>--no-support-unicode-script</b></dt> 
<dd>Text superscript (&quot;\textsuperscript&quot;) or subscripts (&quot;\textsubscript&quot;) won't be converted to Unicode superscript/subscript characters. For example, &quot;\textsuperscript{2}&quot; will be converted to &quot;&lt;sup&gt;2&lt;/sup&gt;&quot; and the markup will be stripped leaving just the character 2.</dd> 
<dt><b>--no-trim-fields</b></dt> 
<dd>Don't trim leading and trailing spaces from fields (default). This option cancels <b>--trim-only-fields</b> and <b>--trim-fields</b>.</dd> 
<dt><b>--no-verbose</b> (or <b>--noverbose</b>)</dt> 
<dd>Switch off verbose mode. (Some messages will still be written to STDOUT.)</dd> 
<dt><b>--no-warn-non-bib-fields</b></dt> 
<dd>Don't warn if internal non-bib fields are found in the <i>.bib</i> file. The use of these internal fields can cause unexpected results, so only use this option if you have taken appropriate precautions.</dd> 
<dt><b>--no-warn-unknown-entry-types</b></dt> 
<dd>Don't warn if any unknown entry types are found in the <i>.bib</i> file.</dd> 
<dt><b>--obey-aux-catcode</b></dt> 
<dd>Obey known category code changing commands encountered in the aux file.</dd> 
<dt><b>--packages</b> <i>list</i> (or <b>-p</b> <i>list</i>)</dt> 
<dd>Instruct the TeX parser library to pretend the packages listed in <i>list</i> have been used by the document. Note that there's only a limited number of packages supported by the TeX parser library. This option has a cumulative action so <b>--packages wasysym,pifont</b> is the same as <b>--packages wasysym --packages pifont</b>. <p>You can find out the list of supported packages with <b>--list-known-packages</b>.</p> </dd> 
<dt><b>--provide-glossaries</b></dt> 
<dd>Write &quot;\provideignoredglossary*&quot; to the <i>.glstex</i> file to provide unknown glossaries.</dd> 
<dt><b>--quiet</b> (or <b>-q</b>)</dt> 
<dd>Only display error messages. All other messages are just written to the transcript file.</dd> 
<dt><b>--record-count</b> or <b>-c</b></dt> 
<dd>Add record count fields to entries.</dd> 
<dt><b>--record-count-rule</b> <i>rule</i> or <b>-r</b> <i>rule</i></dt> 
<dd>Sets the rule used by <b>--record-count</b> and <b>--record-count-unit</b>. This option automatically implements <b>--record-count</b>. <p>The <i>rule</i> may be: &quot;all&quot; or &quot;a&quot; (count all records), &quot;non-ignored&quot; or &quot;n&quot; (count all non-ignored records), &quot;f/&quot;<i>regex</i>&quot;/&quot; (only count records where the format matches the regular expression <i>regex</i>), &quot;c/&quot;<i>regex</i>&quot;/&quot; (only count records where the counter name matches the regular expression <i>regex</i>), or &quot;f/&quot;<i>regex1</i>&quot;/c/&quot;<i>regex2</i>&quot;/&quot;<i>op</i> (only count records where the format matches the regular expression <i>regex1</i> and/or the counter name matches the regular expression <i>regex2</i>). The <i>op</i> part is optional. If present it may be one of: &quot;and&quot; (format AND counter must match), &quot;or&quot; (format OR counter must match). If <i>op</i> is omitted, AND is assumed.</p> </dd> 
<dt><b>--record-count-unit</b> or <b>-n</b></dt> 
<dd>Add unit record count fields to entries. This option automatically implements <b>--record-count</b>.</dd> 
<dt><b>--replace-quotes</b></dt> 
<dd>Replace single and double quote characters (&quot;'&quot; and &quot;&quot;&quot;) with &quot;\bibglsaposchar&quot; and &quot;\bibglsdoublequotechar&quot; in field values and group information written to the <i>.glstex</i> file.</dd> 
<dt><b>--retain-formats</b> <i>list</i></dt> 
<dd>Indicates which location formats should always be retained even if it causes a partial duplicate. Only exact duplicates will be merged.</dd> 
<dt><b>--shift-zero-sections</b></dt> 
<dd>Shift up section locations ending with &quot;.0&quot; (for sections deeper than chapter). This action is applied recursively. <p>For example, if a record has counter &quot;subsection&quot; and location 2.0.0 then this will first be replaced with counter &quot;section&quot; and location 2.0 but since this still has a section location ending with &quot;.0&quot; the function will be applied again and the counter will be changed to &quot;chapter&quot; and the location will be changed to 2 (so the location subsection 2.0.0 ends up as chapter 2). The log file (and verbose mode) will have a line for each change in the recursion.</p> </dd> 
<dt><b>--shortcuts</b> <i>option</i></dt> 
<dd>Check for the shortcut commands when searching for dependencies. Permitted values of <i>option</i>: <b>acronyms</b> (or <b>acro</b>), <b>ac</b>, <b>abbreviations</b> (or <b>abbr</b>), <b>all</b> (or <b>true</b>), <b>none</b> (or <b>false</b>). This overrides the setting given in <i>auxfile</i>.</dd> 
<dt><b>--map-format</b> <i>key</i><b>:</b><i>value</i>[<b>,</b><i>key</i><b>:</b><i>value</i>]* (or <b>-m</b> <i>key</i><b>:</b><i>value</i>[<b>,</b><i>key</i><b>:</b><i>value</i>]*)</dt> 
<dd>Set location format mappings.</dd> 
<dt><b>--silent</b></dt> 
<dd>Only display error messages. All other messages are just written to the transcript file. (Synonym of <b>--quiet</b>.)</dd> 
<dt><b>--support-unicode-script</b></dt> 
<dd>Text superscript (&quot;\textsuperscript&quot;) or subscripts (&quot;\textsubscript&quot;) will use Unicode superscript/subscript characters if available. For example, &quot;\textsuperscript{2}&quot; will be converted to U+00B2 (superscript two).</dd> 
<dt><b>--tex-encoding</b> <i>name</i></dt> 
<dd>Set the character encoding for the <i>glstex</i> files. This overrides the setting given in <i>auxfile</i>.</dd> 
<dt><b>--trim-except-fields</b> <i>list</i></dt> 
<dd>Trim leading and trailing spaces from all fields except those listed. This option is cumulative but is cancelled by <b>--trim-fields</b> and <b>--no-trim-fields</b>. This option may not be used with <b>--trim-only-fields</b>.</dd> 
<dt><b>--trim-fields</b></dt> 
<dd>Trim leading and trailing spaces from all fields. This option cancels <b>--trim-only-fields</b> and <b>--no-trim-fields</b>.</dd> 
<dt><b>--trim-only-fields</b> <i>list</i></dt> 
<dd>Trim leading and trailing spaces from only the listed fields. This option is cumulative but is cancelled by <b>--trim-fields</b> and <b>--no-trim-fields</b>. This option may not be used with <b>--trim-except-fields</b>.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Switch on verbose mode.</dd> 
<dt><b>--version</b> or <b>-v</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>--warn-non-bib-fields</b></dt> 
<dd>Warn if internal non-bib fields are found in the <i>.bib</i> file.</dd> 
<dt><b>--warn-unknown-entry-types</b></dt> 
<dd>Warn if any unknown entry types are found in the <i>.bib</i> file.</dd>
</dl> <h2>REQUIRES</h2>
<p>Java 8 or later and a TeX distribution.</p> <h2>LICENSE</h2>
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
