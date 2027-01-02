---
title: "Web::Machine::Util::ContentNegotiation(3)"
name: "web-machine-util-contentnegotiation"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-util-contentnegotiation/"
description: "Web::Machine::Util::ContentNegotiation – Module to handle content negotiation"
---

<p>Web::Machine::Util::ContentNegotiation – Module to handle content negotiation</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use Web::Machine::Util::ContentNegotiation;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a set of functions used in content negotiation.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;choose_media_type ( $provided, $header )&quot;</dt> 
<dd>Given an ARRAY ref of media type strings and an HTTP header, this will return the matching HTTP::Headers::ActionPack::MediaType instance.</dd> 
<dt>&quot;match_acceptable_media_type ( $to_match, $accepted )&quot;</dt> 
<dd>Given a media type string to match and an ARRAY ref of media type objects, this will return the first matching one.</dd> 
<dt>&quot;choose_language ( $provided, $header )&quot;</dt> 
<dd>Given a list of language codes and an HTTP header value, this will attempt to negotiate the best language match.</dd> 
<dt>&quot;choose_charset ( $provided, $header )&quot;</dt> 
<dd>Given a list of charset name and an HTTP header value, this will attempt to negotiate the best charset match.</dd> 
<dt>&quot;choose_encoding ( $provided, $header )&quot;</dt> 
<dd>Given a list of encoding name and an HTTP header value, this will attempt to negotiate the best encoding match.</dd>
</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
