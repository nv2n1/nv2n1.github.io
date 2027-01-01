---
title: "Locale::Po4a::Text(3)"
name: "locale-po4a-text"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-text/"
description: "Locale::Po4a::Text – convert text documents from/to PO files"
---

<p>Locale::Po4a::Text – convert text documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Text is a module to help the translation of text documents into other [human] languages.</p>
<p>Paragraphs are split on empty lines (or lines containing only spaces or tabulations).</p>
<p>If a paragraph contains a line starting by a space (or tabulation), this paragraph won't be rewrapped.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>keyvalue</b></dt> 
<dd>Treat paragraphs that look like a colon-separated key-value pair as verbatim (with the &quot;no-wrap&quot; flag in the PO file). A key-value pair string is a string like &quot;key: value&quot;, containing one or more non-colon and non-space characters followed by a colon followed by at least one non-space character before the end of the line.</dd> 
<dt><b>nobullets</b></dt> 
<dd>Deactivate the detection of bullets. <p>By default, when a bullet is detected, the bullet paragraph is not considered as a verbatim paragraph (with the &quot;no-wrap&quot; flag in the PO file). Instead, the corresponding paragraph is rewrapped in the translation.</p> </dd> 
<dt><b>tabs=</b><i>mode</i></dt> 
<dd>Specify how tabulations shall be handled. The <i>mode</i> can be any of:</dd>
</dl> <dl> 
<dt><b>split</b></dt> 
<dd>Lines with tabulations introduce breaks in the current paragraph.</dd> 
<dt><b>verbatim</b></dt> 
<dd>Paragraph containing tabulations will not be re-wrapped.</dd>
</dl> <p>By default, tabulations are considered as spaces.</p> <dl> 
<dt><b>breaks=</b><i>regex</i></dt> 
<dd>A regular expression matching lines which introduce breaks. The regular expression will be anchored so that the whole line must match.</dd> 
<dt><b>debianchangelog</b></dt> 
<dd>Handle the header and footer of released versions, which only contain non translatable information.</dd> 
<dt><b>fortunes</b></dt> 
<dd>Handle the fortunes format, which separate fortunes with a line which consists in '%' or '%%', and use '%%' as the beginning of a comment.</dd> 
<dt><b>markdown</b></dt> 
<dd>Handle some special markup in Markdown-formatted texts.</dd> 
<dt><b>yfm_keys</b> (markdown-only)</dt> 
<dd>Comma-separated list of keys to process for translation in the YAML Front Matter section. All other keys are skipped. Keys are matched with a case-sensitive match. If <b>yfm_paths</b> and <b>yfm_keys</b> are used together, values are included if they are matched by at least one of the options. Array values are always translated, unless the <b>yfm_skip_array</b> option is provided.</dd> 
<dt><b>yfm_lenient</b> (markdown only)</dt> 
<dd>Allow the YAML Front Matter parser to fail on malformated headers. This is particularly helpful when your file starts with a horizontal ruler instead of a YAML Front Matter, but you insist on using three dashes only for your ruler.</dd> 
<dt><b>yfm_paths</b> (markdown only)</dt> 
 
<dt><b>yfm_paths</b></dt> 
<dd>Comma-separated list of hash paths to process for extraction in the YAML Front Matter section, all other paths are skipped. Paths are matched with a case-sensitive match. If <b>yfm_paths</b> and <b>yfm_keys</b> are used together, values are included if they are matched by at least one of the options. Arrays values are always returned unless the <b>yfm_skip_array</b> option is provided.</dd> 
<dt><b>yfm_skip_array</b> (markdown-only)</dt> 
<dd>Do not translate array values in the YAML Front Matter section.</dd> 
<dt><b>control</b>[<b>=</b><i>field_list</i>]</dt> 
<dd>Handle Debian's control files. A comma-separated list of fields to be translated can be provided.</dd> 
<dt><b>neverwrap</b></dt> 
<dd>Prevent po4a from wrapping any lines. This means that every content is handled verbatim, even simple paragraphs.</dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>Tested successfully on simple text files and NEWS.Debian files.</p> <h2>AUTHORS</h2>
<pre> Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2005-2008 Nicolas FRANÇOIS &lt;nicolas.francois@centraliens.net&gt;.
 Copyright © 2008-2009, 2018 Jonas Smedegaard &lt;dr@jones.dk&gt;.
 Copyright © 2020 Martin Quinson &lt;mquinson#debian.org&gt;.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
