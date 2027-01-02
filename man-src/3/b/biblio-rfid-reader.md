---
title: "Biblio::RFID::Reader(3)"
name: "biblio-rfid-reader"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-reader/"
description: "Biblio::RFID::Reader – simple way to write RFID applications in perl"
---

<p>Biblio::RFID::Reader – simple way to write RFID applications in perl</p> <h2>DESCRIPTION</h2>
<p>This module will probe all available readers and use calls from Biblio::RFID::Reader::API to invoke correct reader.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<pre>  my $rfid = Biblio::RFID::Reader-&gt;new( 'optional reader filter' );
</pre> <h3>tags</h3>
<pre>  my @visible = $rfid-&gt;tags(
                enter =&gt; sub { my $tag = shift; },
                leave =&gt; sub { my $tag = shift; },
                reader =&gt; sub { my $reader = shift; ref($reader) =~ m/something/ },
  );
</pre> <h3>blocks</h3>
<pre>  my $blocks_arrayref = $rfid-&gt;blocks( $tag );
</pre> <h3>afi</h3>
<pre>  my $afi = $rfid-&gt;afi( $tag );
</pre> <h3>to_hash</h3>
<pre>  $self-&gt;to_hash( $tag );
</pre> <h3>debug</h3>
<pre>  $self-&gt;debug(1); # or more
</pre> <h3>from_reader</h3>
<pre>  my $reader = $self-&gt;from_reader( $tag );
</pre> <h2>PRIVATE</h2> <h3>_invalidate_tag</h3>
<pre>  $rfid-&gt;_invalidate_tag( $tag );
</pre> <h3>_available</h3>
<p>Probe each RFID reader supported and returns succefull ones</p>

<pre>  my $rfid_readers = Biblio::RFID::Reader-&gt;_available( $regex_filter );
</pre> <h2>AUTOLOAD</h2>
<p>On any other function calls, we just marshall to all readers</p> <h2>SEE ALSO</h2> <h3>RFID reader implementations</h3>
<p>Biblio::RFID::Reader::3M810</p>
<p>Biblio::RFID::Reader::CPRM02</p>
<p>Biblio::RFID::Reader::librfid</p>
