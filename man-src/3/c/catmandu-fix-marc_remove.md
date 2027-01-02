---
title: "Catmandu::Fix::marc_remove(3)"
name: "catmandu-fix-marc_remove"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_remove/"
description: "Catmandu::Fix::marc_remove – remove marc (sub)fields"
---

<p>Catmandu::Fix::marc_remove – remove marc (sub)fields</p> <h2>SYNOPSIS</h2>
<pre><code>    # remove all marc 600 fields
    marc_remove('600')
    # remove the 245-a subfield
    marc_remove('245a')</code></pre><h2>DESCRIPTION</h2>
<p>Remove (sub)fields in a MARC record</p> <h2>METHODS</h2> <h3>marc_remove(MARC_PATH)</h3>
<p>Delete the (sub)fields from the MARC record as indicated by the MARC_PATH.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_remove as =&gt; 'marc_remove';
    my $data = { record =&gt; [...] };
    $data = marc_remove($data,'600');
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::marc_add, Catmandu::Fix::marc_copy, Catmandu::Fix::marc_cut, Catmandu::Fix::marc_paste, Catmandu::Fix::marc_set</p>
