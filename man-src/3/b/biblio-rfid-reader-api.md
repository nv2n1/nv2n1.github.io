---
title: "Biblio::RFID::Reader::API(3)"
name: "biblio-rfid-reader-api"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-reader-api/"
description: "Biblio::RFID::Reader::API – low-level RFID reader documentation"
---

<p>Biblio::RFID::Reader::API – low-level RFID reader documentation</p> <h2>MANDATORY METHODS</h2>
<p>Each reader must implement following hooks as sub-classes.</p> <h3>init</h3>
<pre>  $self-&gt;init;
</pre> <h3>inventory</h3>
<pre>  my @tags = $self-&gt;invetory;
</pre> <h3>read_blocks</h3>
<pre>  my $hash = $self-&gt;read_blocks( $tag );
</pre>
<p>All blocks are under key which is tag UID with array of blocks returned from reader</p>

<pre>  $hash = { 'E000000123456789' =&gt; [ 'blk1', 'blk2', ... ] };
</pre>
<p>Biblio::RFID::Reader::3M810 sends tag UID with data payload, so we might expect to receive response from other tags from protocol specification,</p> <h3>write_blocks</h3>
<pre>  $self-&gt;write_blocks( $tag =&gt; $bytes );
  $self-&gt;write_blocks( $tag =&gt; [ 'blk1', 'blk2', ... ] );
</pre> <h3>read_afi</h3>
<pre>  my $afi = $self-&gt;read_afi( $tag );
</pre> <h3>write_afi</h3>
<pre>  $self-&gt;write_afi( $tag =&gt; $afi );
</pre> <h3>tag_type</h3>
<pre>  $self-&gt;tag_type( $tag );
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Just calls &quot;init&quot; in reader implementation so this class can be used as simple stub base class like Biblio::RFID::Reader::librfid does</p>
