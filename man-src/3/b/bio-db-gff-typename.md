---
title: "Bio::DB::GFF::Typename(3)"
name: "bio-db-gff-typename"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-typename/"
description: "Bio::DB::GFF::Typename – The name of a feature type"
---

<p>Bio::DB::GFF::Typename -- The name of a feature type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  my $type = Bio::DB::GFF::Typename-&gt;new(similarity =&gt; 'BLAT_EST_GENOME');
  my $segment = $segment-&gt;features($type);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Typename objects encapsulate the combination of feature method and source used by the GFF flat file format. They can be used in the Bio::DB::GFF modules wherever a feature type is called for.</p>
<p>Since there are relatively few types and many features, this module maintains a memory cache of unique types so that two features of the same type will share the same Bio::DB::GFF::Typename object.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : $type = Bio::DB::GFF::Typename-&gt;new($method,$source)
 Function: create a new Bio::DB::GFF::Typename object
 Returns : a new Bio::DB::GFF::Typename object
 Args    : method and source
 Status  : Public
</pre> <h3>method</h3>
<pre> Title   : method
 Usage   : $method = $type-&gt;method([$newmethod])
 Function: get or set the method
 Returns : a method name
 Args    : new method name (optional)
 Status  : Public
</pre> <h3>source</h3>
<pre> Title   : source
 Usage   : $source = $type-&gt;source([$newsource])
 Function: get or set the source
 Returns : a source name
 Args    : new source name (optional)
 Status  : Public
</pre> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $string = $type-&gt;asString
 Function: get the method and source as a string
 Returns : a string in &quot;method:source&quot; format
 Args    : none
 Status  : Public
</pre>
<p>This method is used by operator overloading to overload the '&quot;&quot;' operator.</p> <h3>clone</h3>
<pre> Title   : clone
 Usage   : $new_clone = $type-&gt;clone;
 Function: clone this object
 Returns : a new Bio::DB::GFF::Typename object
 Args    : none
 Status  : Public
</pre>
<p>This method creates an exact copy of the object.</p> <h3>match</h3>
<pre> Title   : match
 Usage   : $boolean = $type-&gt;match($type_or_string)
 Function: fuzzy match on types
 Returns : a flag indicating that the argument matches the object
 Args    : a Bio::DB::GFF::typename object, or a string in method:source format
 Status  : Public
</pre>
<p>This match allows Sequence:Link and Sequence: to match, but not Sequence:Link and Sequence:Genomic_canonical.</p> <h2>BUGS</h2>
<p>This module is still under development.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::GFF, Bio::DB::RelSegment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
