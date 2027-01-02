---
title: "NetSDS::Util::Struct(3)"
name: "netsds-util-struct"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-struct/"
description: "NetSDS::Util::Struct – data structure convertors"
---

<p>NetSDS::Util::Struct – data structure convertors</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::Struct;
        ...
        my $str = dump_to_row($some_structure);</code></pre><h2>DESCRIPTION</h2>
<p>NetSDS::Util::Struct module contains different utilities for data structures processing.</p> <h2>EXPORTED METHODS</h2>
<dl> 
<dt><b>dump_to_string(...)</b></dt> 
<dd>Returns cleaned dump to scalar.</dd> 
<dt><b>dump_to_row(...)</b></dt> 
<dd>Returns cleaned dump to scalar.</dd> 
<dt><b>to_array($data)</b></dt> 
 
<dt><b>arrays_to_hash($keys_ref, </b><b>$values_ref</b><b>)</b> - translate arrays to hash</dt> 
<dd>Parameters: references to keys array and values array <p>Return: hash</p> <p>If @$keys_ref is longer than @$values_ref - rest of keys filled with &quot;undef&quot; values.</p> <p>If @$keys_ref is shorter than @$values_ref - rest of values are discarded.</p> <p>If any of parameters isn't array reference then &quot;undef&quot; will return.</p> <p>Example:</p>  <pre>        my %h = array2hash(['fruit','animal'], ['apple','horse']);
    </pre> <p>Result should be a hash:</p>  <pre>        (
                fruit =&gt; 'apple',
                animal =&gt; 'horse'
        )
    </pre> </dd> 
<dt><b>merge_hash($target, </b><b>$source</b><b>)</b> - merge two hashes</dt> 
<dd>Parameters: references to target and source hashes. <p>This method adds source hash to target one and return value as a result.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>TODO</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p>None</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
