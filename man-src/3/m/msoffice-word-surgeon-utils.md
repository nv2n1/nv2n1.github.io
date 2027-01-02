---
title: "MsOffice::Word::Surgeon::Utils(3)"
name: "msoffice-word-surgeon-utils"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-utils/"
description: "MsOffice::Word::Surgeon::Utils – utility functions for MsOffice::Word::Surgeon"
---

<p>MsOffice::Word::Surgeon::Utils – utility functions for MsOffice::Word::Surgeon</p> <h2>SYNOPSIS</h2>
<pre><code>  use MsOffice::Word::Surgeon::Utils qw(maybe_preserve_spaces);
  my $attr = maybe_preserve_spaces($some_text);</code></pre><h2>DESCRIPTION</h2>
<p>Functions in this module are used internally by MsOffice::Word::Surgeon.</p> <h2>FUNCTIONS</h2> <h3>maybe_preserve_spaces</h3>
<pre>  my $attr = maybe_preserve_spaces($some_text);
</pre>
<p>Returns the XML attribute to be inserted into &quot;&lt;w:t&gt;&quot; nodes and &quot;&lt;w:delText&gt;&quot; nodes when the literal text within the node starts or ends with a space -- in that case the XML should contain the attribute &quot;xml:space=&quot;preserve&quot;&quot;</p> <h3>is_at_run_level</h3>
<pre>   if (is_at_run_level($xml)) {...}
</pre>
<p>Returns true if the given XML fragment ends with a &quot;&lt;/w:r&gt;&quot;, &quot;&lt;/w:del&gt;&quot; or &quot;&lt;/w:ins&gt;&quot; node.</p> <h3>parse_attrs</h3>
<pre>  my %attrs = parse_attrs($lst_attrs)
</pre>
<p>Returns a hash of name-value pairs parsed from the input string. Values may be enclosed in single or in double quotes. Values are entity-decoded.</p> <h3>decode_entities</h3>
<pre>  decode_entities($string)
</pre>
<p>Decodes XML entities within the supplied string (in-place decoding).</p> <h3>encode_entities</h3>
<pre>  encode_entities($string)
</pre>
<p>Encodes XML entities within the supplied string (in-place encoding).</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
