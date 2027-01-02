---
title: "editorconfig-format(5)"
name: "editorconfig-format"
section: "5"
letter: "e"
url: "/docs/linux/man/5-editorconfig-format/"
description: "editorconfig-format – EditorConfig File Format"
---

<p>editorconfig-format – EditorConfig File Format</p> <h2>EditorConfig File Format</h2>
<p>EditorConfig files use an INI format that is compatible with the format used by Python ConfigParser Library, but [ and ] are allowed in the section names. The section names are filepath globs, similar to the format accepted by gitignore. Forward slashes (/) are used as path separators and semicolons (;) or octothorpes (#) are used for comments. Comments should go individual lines. EditorConfig files should be UTF-8 encoded, with either CRLF or LF line separators.</p>

<p>Filename globs containing path separators (/) match filepaths in the same way as the filename globs used by .gitignore files. Backslashes (\) are not allowed as path separators.</p>

<p>A semicolon character (;) starts a line comment that terminates at the end of the line. Line comments and blank lines are ignored when parsing. Comments may be added to the ends of non-empty lines. An octothorpe character (#) may be used instead of a semicolon to denote the start of a comment.</p> <h2>Filename and Location</h2>
<p>When a filename is given to EditorConfig a search is performed in the directory of the given file and all parent directories for an EditorConfig file (named &quot;.editorconfig&quot; by default). All found EditorConfig files are searched for sections with section names matching the given filename. The search will stop if an EditorConfig file is found with the root property set to true or when reaching the root filesystem directory.</p>

<p>Files are read top to bottom and the most recent rules found take precedence. If multiple EditorConfig files have matching sections, the rules from the closer EditorConfig file are read last, so properties in closer files take precedence.</p> <h2>Wildcard Patterns</h2>
<p>Section names in EditorConfig files are filename globs that support pattern matching through Unix shell-style wildcards. These filename globs recognize the following as special characters for wildcard matching:</p>

<p>* Matches any string of characters, except path separators (/)</p>
<p>** Matches any string of characters</p>
<p>? Matches any single character</p>
<p>[seq] Matches any single character in seq</p>
<p>[!seq] Matches any single character not in seq</p>
<p>{s1,s2,s3} Matches any of the strings given (separated by commas, can be nested)</p>
<p>{num1..num2} Matches any integer numbers between num1 and num2, where num1 and num2 can be either positive or negative</p>

<p>The backslash character () can be used to escape a character so it is not interpreted as a special character.</p>

<p>The maximum length of a section name is 4096 characters. All sections exceeding this limit are ignored.</p> <h2>Supported Properties</h2>
<p>EditorConfig file sections contain properties, which are name-value pairs separated by an equal sign (=). EditorConfig plugins will ignore unrecognized property names and properties with invalid values.</p>

<p>Here is the list of all property names understood by EditorConfig and all valid values for these properties:</p>

<ul> <li><b>indent_style</b>: set to &quot;tab&quot; or &quot;space&quot; to use hard tabs or soft tabs respectively. The values are case insensitive.</li> <li><b>indent_size</b>: a whole number defining the number of columns used for each indentation level and the width of soft tabs (when supported). If this equals to &quot;tab&quot;, the <b>indent_size</b> will be set to the tab size, which should be tab_width if <b>tab_width</b> is specified, or the tab size set by editor if <b>tab_width</b> is not specified. The values are case insensitive.</li> <li><b>tab_width</b>: a whole number defining the number of columns used to represent a tab character. This defaults to the value of <b>indent_size</b> and should not usually need to be specified.</li> <li><b>end_of_line</b>: set to &quot;lf&quot;, &quot;cr&quot;, or &quot;crlf&quot; to control how line breaks are represented. The values are case insensitive.</li> <li><b>charset</b>: set to &quot;latin1&quot;, &quot;utf-8&quot;, &quot;utf-8-bom&quot;, &quot;utf-16be&quot; or &quot;utf-16le&quot; to control the character set. Use of &quot;utf-8-bom&quot; is discouraged.</li> <li><b>trim_trailing_whitespace</b>: set to &quot;true&quot; to remove any whitespace characters preceding newline characters and &quot;false&quot; to ensure it doesn't.</li> <li><b>insert_final_newline</b>: set to &quot;true&quot; ensure file ends with a newline when saving and &quot;false&quot; to ensure it doesn't.</li> <li><b>root</b>: special property that should be specified at the top of the file outside of any sections. Set to &quot;true&quot; to stop .editorconfig files search on current file. The value is case insensitive.</li>
</ul>
<p>For any property, a value of &quot;unset&quot; is to remove the effect of that property, even if it has been set before. For example, add &quot;indent_size =unset&quot; to undefine indent_size property (and use editor default).</p>

<p>Property names are case insensitive and all property names are lowercased when parsing. The maximum length of a property name is 50 characters and the maximum length of a property value is 255 characters. Any property beyond these limits would be ignored.</p>
