---
title: "POE::Filter::HTTPChunk(3)"
name: "poe-filter-httpchunk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-httpchunk/"
description: "POE::Filter::HTTPChunk – Non-blocking incremental HTTP chunk parser."
---

<p><br/>
my $TEXT = qr/[^[:cntrl:]]/o; my $qdtext = qr/[^[:cntrl:]\&quot;]/o; #&lt;any TEXT except &lt;&quot;&gt;&gt; my $quoted_pair = qr/\\[[:ascii:]]/o; my $quoted_string = qr/\&quot;(?:$qdtext|$quoted_pair)\&quot;/o; my $separators = &quot;[^()&lt;&gt;@,;:\\&quot;\/\[\]\?={} \t&quot;; my $notoken = qr/(?:[[:cntrl:]$separators]/o;</p><p>my $chunk_ext_name = $token; my $chunk_ext_val = qr/(?:$token|$quoted_string)/o;</p>
<p>my $chunk_extension = qr/(?:;$chunk_ext_name(?:$chunk_ext_val)?)/o;</p>
<p>sub put { <br/> die &quot;not implemented yet&quot;; }</p> <h2>NAME</h2>
<p>POE::Filter::HTTPChunk - Non-blocking incremental HTTP chunk parser.</p> <h2>VERSION</h2>
<p>version 0.949</p> <h2>SYNOPSIS</h2>
<pre><code>  # Not a complete program.
  use POE::Filter::HTTPChunk;
  use POE::Wheel::ReadWrite;
  sub setup_io {
    $_[HEAP]-&gt;{io_wheel} = POE::Wheel::ReadWrite-&gt;new(
      Filter =&gt; POE::Filter::HTTPChunk-&gt;new(),
      # See POE::Wheel::ReadWrite for other required parameters.
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This filter parses HTTP chunks from a data stream. It's used by POE::Component::Client::HTTP to do the bulk of the low-level HTTP parsing.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>&quot;new&quot; takes no parameters and returns a shiny new POE::Filter::HTTPChunk object ready to use.</p> <h2>METHODS</h2>
<p>POE::Filter::HTTPChunk supports the following methods. Most of them adhere to the standard POE::Filter API. The documentation for POE::Filter explains the API in more detail.</p> <h3>get_one_start ARRAYREF</h3>
<p>Accept an arrayref containing zero or more raw data chunks. They are added to the filter's input buffer. The filter will attempt to parse that data when <b>get_one()</b> is called.</p>

<pre>  $filter_httpchunk-&gt;get_one_start(\@stream_data);
</pre> <h3>get_one</h3>
<p>Parse a single HTTP chunk from the filter's input buffer. Data is entered into the buffer by the <b>get_one_start()</b> method. Returns an arrayref containing zero or one parsed HTTP chunk.</p>

<pre>  $ret_arrayref = $filter_httpchunk-&gt;get_one();
</pre> <h3>get_pending</h3>
<p>Returns an arrayref of stream data currently pending parsing. It's used to seamlessly transfer unparsed data between an old and a new filter when a wheel's filter is changed.</p>

<pre>  $pending_arrayref = $filter_httpchunk-&gt;get_pending();
</pre> <h2>SEE ALSO</h2>
<p>POE::Filter, POE.</p> <h2>BUGS</h2>
<p>None are known at this time.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>POE::Filter::HTTPChunk is...</p>
<ul> <li>Copyright 2005-2006 Martijn van Beers</li> <li>Copyright 2006 Rocco Caputo</li>
</ul>
<p>All rights are reserved. POE::Filter::HTTPChunk is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CONTACT</h2>
<p>Rocco may be contacted by e-mail via &lt;mailto:rcaputo@cpan.org&gt;, and Martijn may be contacted by email via &lt;mailto:martijn@cpan.org&gt;.</p>
<p>The preferred way to report bugs or requests is through RT though. See &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=POE-Component-Client-HTTP&gt; or mail &lt;mailto:bug-POE-Component-Client-HTTP@rt.cpan.org&gt;</p>
<p>For questions, try the POE mailing list (poe@perl.org)</p>
