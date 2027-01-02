---
title: "MsOffice::Word::Surgeon::Text(3)"
name: "msoffice-word-surgeon-text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-text/"
description: "MsOffice::Word::Surgeon::Text – internal representation for a node of literal text"
---

<p>MsOffice::Word::Surgeon::Text – internal representation for a node of literal text</p> <h2>DESCRIPTION</h2>
<p>This is used internally by MsOffice::Word::Surgeon for storing a chunk of literal text in a MsWord document. It loosely corresponds to a &quot;&lt;w:t&gt;&quot; node in OOXML, but may also contain an anonymous XML fragment which is the part of the document just before the &quot;&lt;w:t&gt;&quot; node -- used for reconstructing the complete document after having changed the contents of some text nodes.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $text_node = MsOffice::Word::Surgeon::Text(
    xml_before   =&gt; $xml_string,
    literal_text =&gt; $text_string,
  );
</pre>
<p>Constructor for a new text object. Arguments are :</p>
<dl> 
<dt>xml_before</dt> 
<dd>A string containing arbitrary XML preceding that text node in the complete document. The string may be empty but must be present.</dd> 
<dt>literal_text</dt> 
<dd>A string of literal text.</dd>
</dl> <h3>as_xml</h3>
<pre>  my $xml = $text_node-&gt;as_xml;
</pre>
<p>Returns the XML representation of that text node. The attribute &quot;xml:space=&quot;preserve&quot;&quot; is automatically added if the literal text starts of ends with a space character.</p> <h3>merge</h3>
<pre>  $text_node-&gt;merge($next_text_node);
</pre>
<p>Merge the contents of $next_text_node together with the current text node. This is only possible if the next text node has an empty &quot;xml_before&quot; attribute; if this condition is not met, an exception is raised.</p> <h3>replace</h3>
<pre>  my $xml = $text_node-&gt;replace($pattern, $replacement_callback, %args);
</pre>
<p>Replaces all occurrences of $pattern within the text node by a new string computed by $replacement_callback, and returns a new xml string corresponding to the result of all these replacements. This is the internal implementation for public method &quot;replace&quot; in MsOffice::Word::Surgeon.</p> <h3>to_uppercase</h3>
<p>Puts the literal text within the node into uppercase letters.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
