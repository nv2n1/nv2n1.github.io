---
title: "Catmandu::Fix::marc_add(3)"
name: "catmandu-fix-marc_add"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_add/"
description: "Catmandu::Fix::marc_add – add new fields to marc"
---

<p>Catmandu::Fix::marc_add – add new fields to marc</p> <h2>SYNOPSIS</h2>
<pre><code>    # Set literal values
    marc_add('900', a, 'test' , 'b', test)
    marc_add('900', ind1 , ' ' , a, 'test' , 'b', test)
    marc_add('900', ind1 , ' ' , a, 'test' , 'b', test)
    # Set control fields
    marc_add('009','_','23123131')
    # Copy data from an other field (when the field value is an array, the
    # subfield will be repeated)
    marc_add('900', a, '$.my.data.field')</code></pre><h2>DESCRIPTION</h2>
<p>Add a new subfield to MARC record.</p> <h2>METHODS</h2> <h3>marc_add(MARC_FIELD, SUBFIELD, VALUE, [ SUBFIELD, VALUE , ... ])</h3>
<p>Add new subfields to a MARC record. The MARC_FIELD should contain a marc field name, all other arguments contain the subfields to be added.</p>
<p>By default literal values will be added. To point to an existing value in a record use the JSON_PATH syntax with a dollar '$.' added in front.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_add as =&gt; 'marc_add';
    my $data = { record =&gt; [...] };
    $data = marc_add($data,'245','a','title');
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::marc_set, Catmandu::Fix::marc_copy, Catmandu::Fix::marc_cut, Catmandu::Fix::marc_paste</p>
