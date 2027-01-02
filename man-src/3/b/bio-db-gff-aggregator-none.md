---
title: "Bio::DB::GFF::Aggregator::none(3)"
name: "bio-db-gff-aggregator-none"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-aggregator-none/"
description: "Bio::DB::GFF::Aggregator::none – No aggregation"
---

<p>Bio::DB::GFF::Aggregator::none -- No aggregation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  # Open the sequence database
  my $db      = Bio::DB::GFF-&gt;new( -adaptor =&gt; 'dbi:mysql',
                                   -dsn     =&gt; 'dbi:mysql:elegans42',
                                   -aggregator =&gt; 'none'
                                 );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Aggregator::none can be used to indicate that you do not want any aggregation performed. It is equivalent to providing undef to the <b>-aggregator</b> argument. It overrides <b>disaggregate()</b> and <b>aggregate()</b> so that they do exactly nothing.</p>
