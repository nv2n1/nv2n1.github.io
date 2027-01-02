---
title: "Boulder::String(3)"
name: "boulder-string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-string/"
description: "Boulder::String – Read and write tag/value data from a string."
---

<p>Boulder::String – Read and write tag/value data from a string.</p> <h2>SYNOPSIS</h2>
<pre><code>   #!/bin/perl
   # Read a B&lt;Stone&gt; from stdin and create a string that can be 
   # passed to a dumb sub, which doesn't know about Stones.
   use Boulder::Stream;
   use Boulder::String;
   
   my $stream = Boulder::Stream-&gt;newFh;
   
   # read a stone from stdin
   my $record = &lt;$stream&gt; );
      print $stream $record;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::String provides access to Boulder IO hierarchical tag/value data. Stone objects printed to the tied string are appended to the string in Boulder format.</p> <h2>Boulder::Stream METHODS</h2> <h3>$stream = Boulder::Stream-&gt;new($in_string,\$out_string);</h3>
<p>The <b></b><b>new()</b><b></b> method creates a new <b>Boulder::String</b> object. You must provide an input string and a reference to an output string. The input string may be empty.</p> <h3>$stream-&gt;write_record($stone)</h3>
<p>Write the passed stone in Boulder IO format into $out_string.</p> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lstein@cshl.org&gt;, Cold Spring Harbor Laboratory, Cold Spring Harbor, NY. This module can be used and distributed on the same terms as Perl itself.</p>
<p>Patches and bug fixes contributed by Bernhard Schmalhofer &lt;bernhard@biomax.de&gt;.</p> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Stream, Boulder::Blast, Boulder::Genbank, Boulder::Medline, Boulder::Unigene, Boulder::Omim, Boulder::SwissProt</p>
