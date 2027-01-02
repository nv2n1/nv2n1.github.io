---
title: "XML::Filter::Sort::Buffer(3)"
name: "xml-filter-sort-buffer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-sort-buffer/"
description: "XML::Filter::Sort::Buffer – Implementation class used by XML::Filter::Sort"
---

<p>XML::Filter::Sort::Buffer – Implementation class used by XML::Filter::Sort</p> <h2>DESCRIPTION</h2>
<p>The documentation is targetted at developers wishing to extend or replace this class. For user documentation, see XML::Filter::Sort.</p>
<p>For an overview of the classes and methods used for buffering, see XML::Filter::Sort::BufferMgr.</p> <h2>BUFFER LIFE CYCLE</h2>
<p>A <b>XML::Filter::Sort::Buffer</b> object is created by a <b>XML::Filter::Sort::BufferMgr</b> object using the new() method.</p>
<p>The <b>XML::Filter::Sort</b> object will then propagate any SAX events it receives, to the buffer object until the end of the record is reached. As each element is added to the buffer, its contents are compared to the sort key paths and the sort key values are extracted.</p>
<p>When the end of the record is reached, the close() method is called. The return value from this method is the list of sort keys.</p>
<p>The buffer manager will store the buffer until the end of the record sequence is reached. Then it will retrieve each buffer in order of the sort key values and call the buffer's to_sax() method to send all buffered events to the downstream handler.</p>
<p>Following the call to to_sax(), the buffer is discarded. No destructor method is used - everything is handled by Perl's garbage collector.</p> <h2>DATA STRUCTURES</h2>
<p>The buffer contains a 'tree' of SAX events. The tree is simply an array of 'nodes'. Text nodes are represented as scalars. Other nodes are represented as arrayrefs. The first element of a node array is a single character identifying the node type:</p>

<pre>  e - element
  c - comment
  p - processing instruction
</pre>
<p>The second element is the node data (the hash from the original SAX event). The child nodes of an element node are represented by the third element as an arrayref.</p>
<p>For example, this XML:</p>

<pre>  &lt;person age=&quot;27&quot;&gt;
    &lt;lastname&gt;smith&lt;/lastname&gt;
  &lt;/person&gt;
</pre>
<p>Would be buffered as this data structure:</p>

<pre>  [
    [
      'e',
      {
        'Name' =&gt; 'person'
        'Prefix' =&gt; '',
        'LocalName' =&gt; 'person',
        'NamespaceURI' =&gt; '',
        'Attributes' =&gt; {
          '{}age' =&gt; {
            'LocalName' =&gt; 'age',
            'NamespaceURI' =&gt; '',
            'Value' =&gt; '27',
            'Prefix' =&gt; '',
            'Name' =&gt; 'age'
          }
        },
      },
      [
        &quot;\n  &quot;,
        [
          'e',
          {
            'Name' =&gt; 'lastname'
            'Prefix' =&gt; '',
            'LocalName' =&gt; 'lastname',
            'NamespaceURI' =&gt; '',
            'Attributes' =&gt; {},
          },
          [
            'smith'
          ]
        ],
        &quot;\n  &quot;,
      ]
    ]
  ]
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2002 Grant McLean &lt;grantm@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
