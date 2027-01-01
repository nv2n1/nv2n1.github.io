---
title: "POE::Filter::Block(3)"
name: "poe-filter-block"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-block/"
description: "POE::Filter::Block – translate data between streams and blocks"
---

<p>POE::Filter::Block – translate data between streams and blocks</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use warnings;
  use strict;
  use POE::Filter::Block;
  my $filter = POE::Filter::Block-&gt;new( BlockSize =&gt; 8 );
  # Prints three lines: abcdefgh, ijklmnop, qrstuvwx.
  # Bytes "y" and "z" remain in the buffer and await completion of the
  # next 8-byte block.
  $filter-&gt;get_one_start([ "abcdefghijklmnopqrstuvwxyz" ]);
  while (1) {
    my $block = $filter-&gt;get_one();
    last unless @$block;
    print $block-&gt;[0], "\n";
  }
  # Print one line: yz123456
  $filter-&gt;get_one_start([ "123456" ]);
  while (1) {
    my $block = $filter-&gt;get_one();
    last unless @$block;
    print $block-&gt;[0], "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Block translates data between serial streams and blocks. It can handle fixed-length and length-prepended blocks, and it may be extended to handle other block types.</p>
<p>Fixed-length blocks are used when Block's constructor is called with a BlockSize value. Otherwise the Block filter uses length-prepended blocks.</p>
<p>Users who specify block sizes less than one deserve what they get.</p>
<p>In variable-length mode, a LengthCodec parameter may be specified. The LengthCodec value should be a reference to a list of two functions: the length encoder, and the length decoder:</p>

<pre>  LengthCodec =&gt; [ \&amp;encoder, \&amp;decoder ]
</pre>
<p>The encoder takes a reference to a buffer and prepends the buffer's length to it. The default encoder prepends the ASCII representation of the buffer's length and a <b>chr</b>(0) byte to separate the length from the actual data:</p>

<pre>  sub _default_encoder {
    my $stuff = shift;
    substr($$stuff, 0, 0) = length($$stuff) . &quot;\0&quot;;
    return;
  }
</pre>
<p>The corresponding decoder returns the block length after removing it and the separator from the buffer. It returns nothing if no length can be determined.</p>

<pre>  sub _default_decoder {
    my $stuff = shift;
    unless ($$stuff =~ s/^(\d+)\0//s) {
      warn length($1), &quot; strange bytes removed from stream&quot;
        if $$stuff =~ s/^(\D+)//s;
      return;
    }
    return $1;
  }
</pre>
<p>This filter holds onto incomplete blocks until they are completed in a framing buffer. To control memory usage, a maximum framing buffer size is imposed. This maximum size defaults to 512 MB (512*1024*1024 octets). You may change this size limit with the &quot;MaxBuffer&quot; parameter.</p>

<pre>    MaxBuffer =&gt; 1099511627776  # One terabyte!
</pre>
<p>The size of each individual block is also limited. By default, each block may be no more then 64 MB. You may change this size limit with the &quot;MaxLength&quot; parameter.</p>

<pre>    MaxLength =&gt; 10             # small blocks
</pre>
<p>Remember that MaxBuffer needs to be larger then MaxLength. What's more, it needs to have room for the length prefix.</p>
<p>If either the &quot;MaxLength&quot; or &quot;MaxBuffer&quot; constraint is exceeded, &quot;POE::Filter::Bock&quot; will throw an exception.</p> <h2>PUBLIC FILTER METHODS</h2>
<p>POE::Filter::Block has no additional public methods.</p> <h2>SEE ALSO</h2>
<p>Please see POE::Filter for documentation regarding the base interface.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>The <b>put()</b> method doesn't verify block sizes.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The Block filter was contributed by Dieter Pearcey, with changes by Rocco Caputo.</p>
<p>Please see POE for more information about authors and contributors.</p>
