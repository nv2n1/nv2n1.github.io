---
title: "YAML::PP::Schema::Merge(3)"
name: "yaml-pp-schema-merge"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-merge/"
description: "YAML::PP::Schema::Merge – Enabling YAML merge keys for mappings"
---

<p>YAML::PP::Schema::Merge – Enabling YAML merge keys for mappings</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP;
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Merge /] );
    my $yaml = &lt;&lt;'EOM';
    ---
    - &amp;CENTER { x: 1, y: 2 }
    - &amp;LEFT { x: 0, y: 2 }
    - &amp;BIG { r: 10 }
    - &amp;SMALL { r: 1 }
    # All the following maps are equal:
    - # Explicit keys
      x: 1
      y: 2
      r: 10
      label: center/big
    - # Merge one map
      &lt;&lt; : *CENTER
      r: 10
      label: center/big
    - # Merge multiple maps
      &lt;&lt; : [ *CENTER, *BIG ]
      label: center/big
    - # Override
      &lt;&lt; : [ *BIG, *LEFT, *SMALL ]
      x: 1
      label: center/big
    EOM
    my $data = $yp-&gt;load_string($yaml);
    # $data-&gt;[4] == $data-&gt;[5] == $data-&gt;[6] == $data-&gt;[7]</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;https://yaml.org/type/merge.html&gt; for the specification.</p>
<p>Quote:</p>
<p>&quot;Specify one or more mappings to be merged with the current one.</p>
<p>The &quot;&lt;&lt;&quot; merge key is used to indicate that all the keys of one or more specified maps should be inserted into the current map. If the value associated with the key is a single mapping node, each of its key/value pairs is inserted into the current mapping, unless the key already exists in it. If the value associated with the merge key is a sequence, then this sequence is expected to contain mapping nodes and each of these nodes is merged in turn according to its order in the sequence. Keys in mapping nodes earlier in the sequence override keys specified in later mapping nodes.&quot;</p>
<p>The implementation of this in a generic way is not trivial, because we also have to handle duplicate keys, and YAML::PP allows you to write your own handler for processing mappings.</p>
<p>So the inner API of that is not stable at this point.</p>
<p>Note that if you enable this schema, a plain scalar `&lt;&lt;` will be seen as special anywhere in your document, so if you want a literal `&lt;&lt;`, you have to put it in quotes.</p>
<p>Note that the performed merge is not a &quot;deep merge&quot;. Only top-level keys are merged.</p> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl>
