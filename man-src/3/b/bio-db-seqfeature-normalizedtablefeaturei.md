---
title: "Bio::DB::SeqFeature::NormalizedTableFeatureI(3)"
name: "bio-db-seqfeature-normalizedtablefeaturei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-normalizedtablefeaturei/"
description: "Bio::DB::SeqFeature::NormalizedTableFeatureI – Interface for normalized features whose hierarchy is stored in a table"
---

<p>Bio::DB::SeqFeature::NormalizedTableFeatureI -- Interface for normalized features whose hierarchy is stored in a table</p> <h2>SYNOPSIS</h2>
<pre><code>none</code></pre><h2>DESCRIPTION</h2>
<p>This is an extremely simple interface that contains a single method, <b>subfeatures_are_stored_in_a_table()</b>. This method returns a true value.</p>
<p>Bio::DB::SeqFeature::Store feature classes will inherit this interface to flag that in addition to being able to store features in a normalized way, they will use the Bio::DB::SeqFeature::Store database to record their parent/child relationships. A class that inherits from NormalizedTableFeatureI will also inherit from NormalizedFeatureI, as the first is a subclass of the second.</p> <h2>BUGS</h2>
<p>None, but the whole class design might be flawed.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::bdb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
