---
title: "HTML::HTML5::Parser::UA(3)"
name: "html-html5-parser-ua"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-parser-ua/"
description: "HTML::HTML5::Parser::UA – simple web user agent class"
---

<p>HTML::HTML5::Parser::UA – simple web user agent class</p> <h2>SYNOPSIS</h2>
<pre><code> use aliased 'HTML::HTML5::Parser::UA';
 
 my $response = UA-&gt;get($url);
 die unless $response-&gt;{success};
 
 print $response-&gt;{decoded_content};</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple wrapper around HTTP::Tiny and LWP::UserAgent to smooth out the API differences between them. It only supports bog standard &quot;get($url)&quot; requests.</p>
<p>If LWP::UserAgent is already in memory, this module will use that.</p>
<p>If LWP::UserAgent is not in memory, then this module will use HTTP::Tiny (or direct filesystem access for &quot;file://&quot; URLs).</p>
<p>If LWP::UserAgent is not in memory, and you attempt to request a URL that HTTP::Tiny cannot handle (e.g. an &quot;ftp://&quot; URL), then this module will load LWP::UserAgent and die if it cannot be loaded (e.g. is not installed).</p>
<p>HTML::HTML5::Parser::UA is used by the &quot;parse_file&quot; method of HTML::HTML5::Parser.</p> <h3>Class Method</h3>
<dl> 
<dt>&quot;get($url, $ua)&quot;</dt> 
<dd>Gets the URL and returns a hashref similar to HTTP::Tiny's hashrefs, but with an additional &quot;decoded_content&quot; key, which contains the response body, decoded into a Perl character string (not a byte string). <p>If $ua is given (it's optional), then this user agent will be used to perform the actual request. Must be undef or an LWP::UserAgent object (or a subclass) or an HTTP::Tiny object (or a subclass).</p> </dd>
</dl> <h3>Package Variable</h3>
<dl> 
<dt>$HTML::HTML5::Parser::NO_LWP</dt> 
<dd>If true, avoids using LWP::UserAgent.</dd>
</dl> <h2>MOTIVATION</h2>
<p>LWP::UserAgent is a good piece of software but it has a dependency on HTML::Parser. HTML::Parser is only used to provide one fairly esoteric feature, which this package doesn't make use of. (It's the &quot;parse_head&quot; option.)</p>
<p>Because of that, I don't especially want HTML::HTML5::Parser to have a dependency on LWP::UserAgent. Hence this module.</p> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Parser.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
