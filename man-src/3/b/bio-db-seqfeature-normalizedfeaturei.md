---
title: "Bio::DB::SeqFeature::NormalizedFeatureI(3)"
name: "bio-db-seqfeature-normalizedfeaturei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-normalizedfeaturei/"
description: "Bio::DB::SeqFeature::NormalizedFeatureI – Interface for normalized features"
---

<p>Bio::DB::SeqFeature::NormalizedFeatureI -- Interface for normalized features</p> <h2>SYNOPSIS</h2>
<pre><code>none</code></pre><h2>DESCRIPTION</h2>
<p>This is an extremely simple interface that contains a single method, <b>subfeatures_are_normalized()</b>. This method returns a true value.</p>
<p>Bio::DB::SeqFeature::Store feature classes will inherit this interface to flag that they are able to store subfeatures in a normalized way such that the subfeature is actually contained in the Bio::DB::SeqFeature::Store database and the parent feature contains only the subfeatures primary ID.</p> <h2>BUGS</h2>
<p>None, but the whole class design might be flawed.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::bdb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
