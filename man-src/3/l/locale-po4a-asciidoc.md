---
title: "Locale::Po4a::AsciiDoc(3)"
name: "locale-po4a-asciidoc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-asciidoc/"
description: "Locale::Po4a::AsciiDoc – convert AsciiDoc documents from/to PO files"
---

<p>Locale::Po4a::AsciiDoc – convert AsciiDoc documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::AsciiDoc is a module to help the translation of documentation in the AsciiDoc format.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>definitions</b></dt> 
<dd>The name of a file containing definitions for po4a, as defined in the <b>INLINE CUSTOMIZATION</b> section. You can use this option if it is not possible to put the definitions in the document being translated. <p>In a definitions file, lines must not start by two slashes, but directly by <b>po4a:</b>.</p> </dd> 
<dt><b>entry</b></dt> 
<dd>Space-separated list of attribute entries you want to translate. By default, no attribute entries are translatable.</dd> 
<dt><b>macro</b></dt> 
<dd>Space-separated list of macro definitions.</dd> 
<dt><b>style</b></dt> 
<dd>Space-separated list of style definitions.</dd> 
<dt><b>forcewrap</b></dt> 
<dd>Enable automatic line wrapping in non-verbatim blocks, even if the result could be misinterpreted by AsciiDoc formatters. <p>By default, po4a will not wrap the produced AsciiDoc files because a manual inspection is mandated to ensure that the wrapping does not change the formatting. Consider for instance the following list item:</p>  <pre> * a long sentence that is ending with a number 1. A second sentence.
    </pre> <p>If the wrapping leads to the following presentation, the item is split into a numbered sub-list. To make things worse, only the speakers of the language used in the translation can inspect the situation.</p>  <pre> * a long sentence that is ending with a number
   1. A second sentence.
    </pre> <p>Note that not wrapping the files produced by po4a should not be a problem since those files are meant to be processed automatically. They should not be regarded as source files anyway.</p> <p>With this option, po4a will produce better-looking AsciiDoc files, but it may lead to possibly erroneous formatted outputs.</p> </dd> 
<dt><b>noimagetargets</b></dt> 
<dd>By default, the targets of block images are translatable to give opportunity to make the content point to translated images. This can be stopped by setting this option.</dd> 
<dt><b>tablecells</b></dt> 
<dd>This option is a flag that enables sub-table segmentation into cell content. The segmentation is limited to cell content, without any parsing inside of it.</dd> 
<dt><b>compat</b></dt> 
<dd>Switch parsing rules to compatibility with different tools. Available options are &quot;asciidoc&quot; or &quot;asciidoctor&quot;. Asciidoctor has stricter parsing rules, such as equality of length of opening and closing block fences.</dd> 
<dt><b>nolinting</b></dt> 
<dd>Disable linting messages. When the source code cannot be fixed for clearer document structure, these messages are useless.</dd> 
<dt><b>cleanspaces</b></dt> 
<dd>Remove extra spaces from the source segments in no-wrap mode. This is useful when the translation tools are sensitive to the number of spaces.</dd> 
<dt><b>yfm_keys</b></dt> 
<dd>Comma-separated list of keys to process for translation in the YAML Front Matter section. All other keys are skipped. Keys are matched with a case-sensitive match. If <b>yfm_paths</b> and <b>yfm_keys</b> are used together, values are included if they are matched by at least one of the options. Array values are always translated, unless the <b>yfm_skip_array</b> option is provided.</dd> 
<dt><b>yfm_skip_array</b></dt> 
<dd>Do not translate array values in the YAML Front Matter section.</dd> 
<dt><b>yfm_paths</b></dt> 
<dd>Comma-separated list of hash paths to process for extraction in the YAML Front Matter section, all other paths are skipped. Paths are matched with a case-sensitive match. If <b>yfm_paths</b> and <b>yfm_keys</b> are used together, values are included if they are matched by at least one of the options. Arrays values are always returned unless the <b>yfm_skip_array</b> option is provided.</dd>
</dl> <h2>INLINE CUSTOMIZATION</h2>
<p>The AsciiDoc module can be customized with lines starting by <b>//po4a:</b>. These lines are interpreted as commands to the parser. The following commands are recognized:</p>
<dl> 
<dt><b>//po4a: macro </b><i>name</i><b>[</b><i>attribute list</i><b>]</b></dt> 
<dd>This describes in detail the parameters of a <b>macro</b>; <i>name</i> must be a valid macro name, and it ends with an underscore if the target must be translated. <p>The <i>attribute list</i> argument is a comma separated list which contains information about translatable arguments. This list contains either numbers, to define positional parameters, or named attributes.</p> <p>If a plus sign (<b>+</b>) is prepended to <i>name</i>, then the macro and its arguments are translated as a whole. There is no need to define attribute list in this case, but brackets must be present.</p> </dd> 
<dt><b>//po4a: style </b><b>[</b><i>attribute list</i><b>]</b></dt> 
<dd>This describes in detail which attributes of a style must be translated. <p>The <i>attribute list</i> argument is a comma separated list which contains information about translatable arguments. This list contains either numbers, to define positional parameters, or named attributes. The first attribute is the style name, it will not be translated.</p> <p>If a plus sign (<b>+</b>) is prepended to the style name, then the attribute list is translated as a whole. There is no need to define translatable attributes.</p> <p>If a minus sign (<b>-</b>) is prepended to the style name, then this attribute is not translated.</p> <p>If a percent signe (<b>%</b>) is appended to the style name, then the style is processed as verbatim. The lines in paragraph or block of such style are preserved in the po files and the corresponding entries are marked as no-wrap.</p> </dd> 
<dt><b>//po4a: entry </b><i>name</i></dt> 
<dd>This declares an attribute entry as being translatable. By default, they are not translated.</dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>Tested successfully on simple AsciiDoc files.</p> <h2>AUTHORS</h2>
<pre> Nicolas François &lt;nicolas.francois@centraliens.net&gt;
 Denis Barbier &lt;barbier@linuxfr.org&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2005-2008 Nicolas FRANÇOIS &lt;nicolas.francois@centraliens.net&gt;.
 Copyright © 2012 Denis BARBIER &lt;barbier@linuxfr.org&gt;.
 Copyright © 2017 Martin Quinson &lt;mquinson#debian.org&gt;.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
