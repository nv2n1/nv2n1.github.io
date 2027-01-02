---
title: "Pandoc::Metadata(3)"
name: "pandoc-metadata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-metadata/"
description: "Pandoc::Metadata – pandoc document metadata"
---

<p>Pandoc::Metadata – pandoc document metadata</p> <h2>DESCRIPTION</h2>
<p>Document metadata such as author, title, and date can be embedded in different documents formats. Metadata can be provided in Pandoc markdown format with metadata blocks &lt;http://pandoc.org/MANUAL.html#metadata-blocks&gt; at the top of a markdown file or in YAML format like this:</p>

<pre>  ---
  title: a title
  author:
    - first author
    - second author
  published: true
  ...
</pre>
<p>Pandoc supports document metadata build of strings (&quot;MetaString&quot;), boolean values (&quot;MetaBool&quot;), lists (&quot;MetaList&quot;), key-value maps (&quot;MetaMap&quot;), lists of inline elements (&quot;MetaInlines&quot;) and lists of block elements (&quot;MetaBlocks&quot;). Simple strings and boolean values can also be specified via pandoc command line option &quot;-M&quot; or &quot;--metadata&quot;:</p>

<pre>  pandoc -M key=string
  pandoc -M key=false
  pandoc -M key=true
  pandoc -M key
</pre>
<p>Perl module Pandoc::Elements exports functions to construct metadata elements in the internal document model and the general helper function &quot;metadata&quot;.</p> <h2>COMMON METHODS</h2>
<p>All Metadata Elements support common element methods (&quot;name&quot;, &quot;to_json&quot;, &quot;string&quot;, ...) and return true for method &quot;is_meta&quot;.</p> <h3>value( [ $key | $pointer ] [ %options ] )</h3>
<p>Called without an argument this method returns an unblessed deep copy of the metadata element. Plain keys at the root level (unless they start with &quot;/&quot;) and JSON Pointer expressions (RFC 6901 &lt;http://tools.ietf.org/html/rfc6901&gt;) can be used to select subfields. Note that JSON Pointer escapes slash as &quot;~1&quot; and character &quot;~&quot; as &quot;~0&quot;. URI Fragment syntax is not supported.</p>

<pre>  $doc-&gt;value;                   # full metadata
  $doc-&gt;value(&quot;&quot;);               # full metadata, explicitly
  $doc-&gt;value('/author');        # author field
  $doc-&gt;value('author');         # author field, plain key
  $doc-&gt;value('/author/name');   # name subfield of author field
  $doc-&gt;value('/author/0');      # first author field
  $doc-&gt;value('/author/0/name'); # name subfield of first author field
  $doc-&gt;value('/~1~0');          # metadata field '/~'
  $doc-&gt;value('/');              # field with empty string as key
</pre>
<p>Returns &quot;undef&quot; if the selected field does not exist.</p>
<p>As a debugging aid you can set option &quot;strict&quot; to a true value. In this case the method will &quot;croak&quot; if an invalid pointer, invalid array index, non-existing key or non-existing array index is encountered.</p>
<p>Instances of MetaInlines and MetaBlocks are stringified by unless option &quot;element&quot; is set to &quot;keep&quot;.</p>
<p>Setting option &quot;boolean&quot; to &quot;JSON::PP&quot; will return &quot;JSON::PP:true&quot; or &quot;JSON::PP::false&quot; for MetaBool instances.</p> <h2>METADATA ELEMENTS</h2> <h3>MetaString</h3>
<p>A plain text string metadata value.</p>

<pre>    MetaString $string
    metadata &quot;$string&quot;
</pre> <h3>MetaBool</h3>
<p>A Boolean metadata value. The special values &quot;false&quot; and &quot;FALSE&quot; are recognized as false in addition to normal false values (0, &quot;undef&quot;, &quot;&quot;, ...).</p>

<pre>    MetaBool $value
    metadata JSON::true()
    metadata JSON::false()
</pre> <h3>MetaList</h3>
<p>A list of other metadata elements.</p>

<pre>    MetaList [ @values ]
    metadata [ @values ]
</pre> <h3>MetaMap</h3>
<p>A map of keys to other metadata elements.</p>

<pre>    MetaMap { %map }
    metadata { %map }
</pre> <h3>MetaInlines</h3>
<p>Container for a list of inlines in metadata.</p>

<pre>    MetaInlines [ @inlines ]
</pre> <h3>MetaBlocks</h3>
<p>Container for a list of blocks in metadata.</p>

<pre>    MetaBlocks [ @blocks ]
</pre>
<p>The &quot;string&quot; method concatenates all stringified content blocks separated by empty lines.</p>
