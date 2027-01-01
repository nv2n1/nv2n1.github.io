---
title: "Locale::Po4a::Org(3)"
name: "locale-po4a-org"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-org/"
description: "Locale::Po4a::Org – convert Org documents from/to PO files."
---

<p>Locale::Po4a::Org – convert Org documents from/to PO files.</p> <h2>SYNOPSIS</h2>
<pre><code> [type:org] /path/to/master.org              \
        $lang:/path/to/translation.$lang.org \
        opt:"                                \
        --option skip_keywords='             \
            include                          \
            export_file_name                 \
            link'                            \
        --option skip_properties='           \
            copying                          \
            NOBLOCKING                       \
            ORDERED'"</code></pre><h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>&quot;Locale::Po4a::Org&quot; is a module to help the translation of documentation in the Org format, used by the Org Mode &lt;https://orgmode.org/&gt;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>skip_keywords</b></dt> 
<dd>Space-separated list of keywords which won't be translated.</dd> 
<dt><b>skip_properties</b></dt> 
<dd>Space-separated list of properties which won't be translated.</dd> 
<dt><b>skip_heading</b></dt> 
<dd>If this is a true value, skip translating headings. When your translation is converted to Texinfo format, the translation of headings can cause node names to become bizarre. This option prevents that.</dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>This module is in an early stage of development. It is tested successfully on simple Org files, such as the Org Mode Compact Guide &lt;https://orgmode.org/guide/&gt;. However it does not support the full Org syntax &lt;https://orgmode.org/worg/org-syntax.html&gt;; footnotes and nested plain lists cannot currently be parsed, for example.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> gemmaro &lt;gemmaro.dev@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2024 gemmaro.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the <i>COPYING</i> file).</p>
