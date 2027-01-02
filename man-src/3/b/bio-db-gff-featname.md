---
title: "Bio::DB::GFF::Featname(3)"
name: "bio-db-gff-featname"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-featname/"
description: "Bio::DB::GFF::Featname – The name of a feature"
---

<p>Bio::DB::GFF::Featname -- The name of a feature</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42');
  my $feature = Bio::DB::GFF::Featname-&gt;new(Locus =&gt; 'unc-19');
  my $segment = $db-&gt;segment($feature);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Featname is the name of a feature. It contains two fields: name and class. It is typically used by the Bio::DB::GFF module to denote a group, and is accepted by Bio::DB::Relsegment-&gt;<b>new()</b> and Bio::DB::GFF-&gt;<b>segment()</b> as a replacement for the -name and -class arguments.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : $name = Bio::DB::GFF::Featname-&gt;new($class,$name)
 Function: create a new Bio::DB::GFF::Featname object
 Returns : a new Bio::DB::GFF::Featname object
 Args    : class and ID
 Status  : Public
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $id = $name-&gt;id
 Function: return a unique ID for the combination of class and name
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This method returns a unique combination of the name and class in the form &quot;class:name&quot;. Coincidentally, this is the same format used by AceDB.</p> <h3>name</h3>
<pre> Title   : name
 Usage   : $name = $name-&gt;name
 Function: return the name of the Featname
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>class</h3>
<pre> Title   : class
 Usage   : $class = $name-&gt;class
 Function: return the name of the Featname
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $string = $name-&gt;asString
 Function: same as name()
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This method is used to overload the &quot;&quot; operator. It is equivalent to calling <b>name()</b>.</p> <h3>clone</h3>
<pre> Title   : clone
 Usage   : $new_clone = $type-&gt;clone;
 Function: clone this object
 Returns : a new Bio::DB::GFF::Featname object
 Args    : none
 Status  : Public
</pre>
<p>This method creates an exact copy of the object.</p> <h2>BUGS</h2>
<p>This module is still under development.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::GFF, Bio::DB::RelSegment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
