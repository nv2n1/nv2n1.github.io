---
title: "MsOffice::Word::Surgeon::Run(3)"
name: "msoffice-word-surgeon-run"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-run/"
description: "MsOffice::Word::Surgeon::Run – internal representation for a \"run of text\""
---

<p>MsOffice::Word::Surgeon::Run – internal representation for a &quot;run of text&quot;</p> <h2>DESCRIPTION</h2>
<p>This is used internally by MsOffice::Word::Surgeon for storing a &quot;run of text&quot; in a MsWord document. It loosely corresponds to a &quot;&lt;w:r&gt;&quot; node in OOXML, but may also contain an anonymous XML fragment which is the part of the document just before the &quot;&lt;w:r&gt;&quot; node -- used for reconstructing the complete document after having changed the contents of some runs.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $run = MsOffice::Word::Surgeon::Run(
    xml_before  =&gt; $xml_string,
    props       =&gt; $properties_string,
    inner_texts =&gt; [MsOffice::Word::Surgeon::Text(...), ...],
  );
</pre>
<p>Constructor for a new run object. Arguments are :</p>
<dl> 
<dt>xml_before</dt> 
<dd>A string containing arbitrary XML preceding that run in the complete document. The string may be empty but must be present.</dd> 
<dt>props</dt> 
<dd>A string containing XML for the properties of this run (for example instructions for bold, italic, font, etc.). The module does not parse this information; it just compares the string for equality with the next run.</dd> 
<dt>inner_texts</dt> 
<dd>An array of MsOffice::Word::Surgeon::Text objects, corresponding to the XML &quot;&lt;w:t&gt;&quot; nodes inside the run.</dd>
</dl> <h3>as_xml</h3>
<pre>  my $xml = $run-&gt;as_xml;
</pre>
<p>Returns the XML representation of that run.</p> <h3>merge</h3>
<pre>  $run-&gt;merge($next_run);
</pre>
<p>Merge the contents of $next_run together with the current run. This is only possible if both runs have the same properties (same string returned by the &quot;props&quot; method), and if the next run has an empty &quot;xml_before&quot; attribute; if the conditions are not met, an exception is raised.</p> <h3>replace</h3>
<pre>  my $xml = $run-&gt;replace($pattern, $replacement_callback, %replacement_args);
</pre>
<p>Replaces all occurrences of $pattern within all text nodes by a new string computed by $replacement_callback, and returns a new xml string corresponding to the result of all these replacements. This is the internal implementation for public method &quot;replace&quot; in MsOffice::Word::Surgeon::PackagePart.</p> <h3>remove_caps_property</h3>
<p>Searches in the run properties for a &quot;&lt;w:caps/&gt;&quot; property; if found, removes it, and replaces all inner texts by their uppercase equivalents.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
