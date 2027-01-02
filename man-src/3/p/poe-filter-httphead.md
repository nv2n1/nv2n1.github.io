---
title: "POE::Filter::HTTPHead(3)"
name: "poe-filter-httphead"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-httphead/"
description: "POE::Filter::HTTPHead – filter data as HTTP::Response objects"
---

<p>POE::Filter::HTTPHead – filter data as HTTP::Response objects</p> <h2>VERSION</h2>
<p>version 0.949</p> <h2>SYNOPSYS</h2>
<pre>  $filter = POE::Filter::HTTPHead-&gt;new();
  $arrayref_of_response_objects =
    $filter-&gt;get($arrayref_of_raw_chunks_from_driver);
  $arrayref_of_leftovers = $filter-&gt;get_pending();
</pre> <h2>DESCRIPTION</h2>
<p>The HTTPHead filter turns stream data that has the appropriate format into a HTTP::Response object. In an all-POE world, this would sit on the other end of a connection as POE::Filter::HTTPD</p> <h3>new</h3>
<p>Creates a new filter to parse HTTP headers. Takes no parameters, and returns a shiny new POE::Filter::HTTPHead object.</p> <h2>METHODS</h2>
<p>See POE::Filter for documentation of the public API.</p> <h3>get_pending</h3>
<p>Returns unparsed data pending in this filter's input buffer. It's used by POE::Wheel objects to seamlessly switch between filters.</p>
<p>Details may be found in the POE::Filter documentation.</p>
