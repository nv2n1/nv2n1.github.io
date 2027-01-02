---
title: "Biber::Annotation(3)"
name: "biber-annotation"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-annotation/"
description: "Biber::Entry::Annotation – Biber::Annotation objects"
---

<p>Biber::Entry::Annotation – Biber::Annotation objects</p> <h3>set_annotation</h3>
<pre>  Record an annotation for a scope and citekey
</pre> <h3>inherit_annotations</h3>
<pre>  Inherit, in a granular manner, annotations for a particular entryfield from
  one entry to another for all annotation names, reindxeing any item counts using
  an offset since annotations might be copied due to xdata inheritance which can
  change the item positions of annotations
</pre> <h3>copy_annotations</h3>
<pre>  Copy all annotations from one entry to another
</pre> <h3>get_annotation_names</h3>
<pre>  Retrieve all annotation names for a citekey and field
</pre> <h3>get_annotations</h3>
<pre>  Retrieve all annotations for a scope and citekey
</pre> <h3>get_annotation</h3>
<pre>  Retrieve an specific annotation for a scope, citekey and name
</pre> <h3>is_literal_annotation</h3>
<pre>  Check if an annotation is a literal annotation
</pre> <h3>is_annotated_field</h3>
<pre>  Returns boolean to say if a field is annotated
</pre> <h3>get_field_annotation</h3>
<pre>  Retrieve 'field' scope annotation for a field. There will only be one.
</pre> <h3>get_annotated_fields</h3>
<pre>  Retrieve all annotated fields for a particular scope for a key
</pre> <h3>get_annotated_items</h3>
<pre>  Retrieve the itemcounts for a particular scope, key, field and nam3
</pre> <h3>get_annotated_parts</h3>
<pre>  Retrieve the parts for a particular scope, key, field, name and itemcount
</pre> <h3>dump</h3>
<pre>    Dump config information (for debugging)
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
