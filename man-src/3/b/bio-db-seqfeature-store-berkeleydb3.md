---
title: "Bio::DB::SeqFeature::Store::berkeleydb3(3)"
name: "bio-db-seqfeature-store-berkeleydb3"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-berkeleydb3/"
description: "Bio::DB::SeqFeature::Store::berkeleydb3 – Storage and retrieval of sequence annotation data in Berkeleydb files"
---

<p>Bio::DB::SeqFeature::Store::berkeleydb3 -- Storage and retrieval of sequence annotation data in Berkeleydb files</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a feature database from scratch
  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dsn     =&gt; '/var/databases/fly4.3',
                                             -create  =&gt; 1);
  # get a feature from somewhere
  my $feature = Bio::SeqFeature::Generic-&gt;new(...);
  # store it
  $db-&gt;store($feature) or die "Couldn't store!";</code></pre><h2>DESCRIPTION</h2>
<p>This is a faster version of the berkeleydb storage adaptor for Bio::DB::SeqFeature::Store. It is used automatically when you create a new database with the original berkeleydb adaptor. When opening a database created under the original adaptor, the old code is used for backward compatibility.</p>
<p>Please see Bio::DB::SeqFeature::Store::berkeleydb for full usage instructions.</p> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::Store::memory, Bio::DB::SeqFeature::Store::DBI::mysql,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2009 Ontario Institute for Cancer Research</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
