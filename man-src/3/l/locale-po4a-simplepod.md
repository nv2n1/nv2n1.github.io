---
title: "Locale::Po4a::SimplePod(3)"
name: "locale-po4a-simplepod"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-simplepod/"
description: "Locale::Po4a::SimplePod – convert POD data from/to PO files, with Pod::Simple"
---

<p>1;</p>
<p>__END__</p> <h2>NAME</h2>
<p>Locale::Po4a::SimplePod - convert POD data from/to PO files, with Pod::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>  [po4a_paths] /path/to/pot $lang:/path/to/po
  [type:SimplePod] /path/to/source.pod $lang:/path/to/localized.pod</code></pre><p>or</p><pre><code>  [po4a_paths] /path/to/pot $lang:/path/to/po
  [po4a_alias:pod] SimplePod
  [type:pod] /path/to/source.pod $lang:/path/to/localized.pod</code></pre><h2>DESCRIPTION</h2>
<p>This is a module to help the translation of documentation in the POD format (the preferred language for documenting Perl) into other human languages.</p>
<p>The main differences between the current Pod format and the SimplePod format are as follows:</p>
<ul> <li>SimplePod format never includes additional newlines in messages to be translated. The current Pod format, however, may contain extra newlines, particularly in verbatim message entries.</li> <li>Paragraphs may be rendered with line wrapping. The Pod::Parser module might apply special handling for line wrapping, making it difficult to replicate with Pod::Simple. However, Pod::Simple appears to produce a more natural output.</li> <li>In SimplePod, the &quot;=for&quot; message (e.g., &quot;=for comment text&quot;) does not include a format name (such as &quot;comment&quot;), so the message consists solely of text. In contrast, the current Pod format retains the format name, resulting in a message like &quot;comment text&quot;. The former behavior is considered more comfortable for translators.</li> <li>Entries like the one below, which denote &quot;=end comment&quot;, are no longer present as seen in the current Pod module. Since these are not translatable messages, their absence is an improvement.  <pre>  #. type: =end
  #: sample.pod:10
  msgid &quot;comment&quot;
  msgstr &quot;&quot;
    </pre> </li> <li>Text blocks whose POD format validity is uncertain are now treated as &quot;no-wrap&quot;. This applies, for example, to the content within a &quot;=begin html&quot; block. In the Pod module, these were not treated as &quot;no-wrap&quot;, which sometimes resulted in line wrapping.</li> <li>The &quot;=begin&quot; parameter section is no longer subject to translation. In the current Pod module, it is included. If there is a demand to include it in translation, please report it.</li>
</ul> <h2>STATUS OF THIS MODULE</h2>
<p>This module is still newly developed, so it is less stable than Locale::Po4a::Pod. It continues to evolve, and there is room for further refinement. Its behavior might change over time, and additional options may be introduced to better optimize the translation experience for users. Feedback and use cases from real-world applications will play a key role in guiding its future development.</p>
<p>The code is fully covered by our test suite, and we're not aware of any existing bugs. However, as of 2025, it hasn't been battle-tested in real-world translation workflows by external projects. That said, we believe the module is ready for production use, even if some bugs may inevitably be discovered as it gains wider adoption.</p>
<p>This module is intended to replace the current Locale::Po4a::Pod module. The reason is that Pod::Parser, which is used by the current Locale::Po4a::Pod, is now deprecated, and it is recommended to use Pod::Simple instead. See also GitHub issue #256 &quot;Consider migrating away from deprecated &quot;Pod::Parser&quot;&quot; &lt;https://github.com/mquinson/po4a/issues/256&gt;.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Locale::Po4a::Pod, Locale::Po4a::TransTractor, <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7), Locale::Po4a::SimplePod::Parser.</p> <h2>AUTHORS</h2>
<pre>  gemmaro &lt;gemmaro.dev@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2025 gemmaro &lt;gemmaro.dev@gmail.com&gt;.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
