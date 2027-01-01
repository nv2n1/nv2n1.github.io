---
title: "Locale::Po4a::Yaml(3)"
name: "locale-po4a-yaml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-yaml/"
description: "Locale::Po4a::Yaml – convert YAML files from/to PO files"
---

<p>Locale::Po4a::Yaml – convert YAML files from/to PO files</p> <h2>DESCRIPTION</h2>
<p>Locale::Po4a::Yaml is a module to help the translation of Yaml files into other [human] languages.</p>
<p>The module extracts the value of YAML hashes and arrays. Hash keys are not extracted.</p>
<p>NOTE: This module parses the YAML file with YAML::Tiny.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>keys</b></dt> 
<dd>Space-separated list of hash keys to process for extraction, all other keys are skipped. Keys are matched with a case-sensitive match. If <b>paths</b> and <b>keys</b> are used together, values are included if they are matched by at least one of the options. Arrays values are always returned unless the <b>skip_array</b> option is provided.</dd> 
<dt><b>paths</b></dt> 
<dd>Comma-separated list of hash paths to process for extraction, all other paths are skipped. Paths are matched with a case-sensitive match. If <b>paths</b> and <b>keys</b> are used together, values are included if they are matched by at least one of the options. Arrays values are always returned unless the <b>skip_array</b> option is provided.</dd> 
<dt><b>skip_array</b></dt> 
<dd>Do not translate array values.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Brian Exelbierd &lt;bex@pobox.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2017 Brian Exelbierd.
 Copyright © 2022 Martin Quinson &lt;mquinson#debian.org&gt;.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
