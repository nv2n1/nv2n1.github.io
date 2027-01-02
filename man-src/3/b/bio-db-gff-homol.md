---
title: "Bio::DB::GFF::Homol(3)"
name: "bio-db-gff-homol"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-homol/"
description: "Bio::DB::GFF::Homol – A segment of DNA that is homologous to another"
---

<p>Bio::DB::GFF::Homol -- A segment of DNA that is homologous to another</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::DB::GFF.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Homol is a named subtype of Bio::DB::GFF::Segment. It inherits all the methods of its parent, and was created primarily to allow for <b>isa()</b> queries and for compatibility with Ace::Sequence::Homol.</p>
<p>A Homol object is typically returned as the method result of the Bio::DB::GFF::Feature-&gt;<b>target()</b> method.</p> <h2>METHODS</h2> <h3>name</h3>
<pre> Title   : name
 Usage   : $name = $homol-&gt;name
 Function: get the ID of the homology object
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $name = $homol-&gt;asString
 Function: same as name(), for operator overloading
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $id = $homol-&gt;id
 Function: get database ID in class:id format
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h2>BUGS</h2>
<p>This module is still under development.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::GFF, Bio::DB::RelSegment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
