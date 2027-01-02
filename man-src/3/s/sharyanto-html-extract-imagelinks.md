---
title: "SHARYANTO::HTML::Extract::ImageLinks(3)"
name: "sharyanto-html-extract-imagelinks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-html-extract-imagelinks/"
description: "SHARYANTO::HTML::Extract::ImageLinks – Extract image links from HTML document"
---

<p>SHARYANTO::HTML::Extract::ImageLinks – Extract image links from HTML document</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::HTML::Extract::ImageLinks (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>SEE ALSO</h2>
<p>SHARYANTO</p> <h2>FUNCTIONS</h2> <h3>extract_image_links(%args) -&gt; [status, msg, result, meta]</h3>
<p>Extract image links from HTML document.</p>
<p>Either specify either url, html.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>base</b> =&gt; <i>str</i> <p>base URL for images.</p> </li> <li><b>html</b>* =&gt; <i>str</i> <p>HTML document to extract from.</p> </li>
</ul>
<p>Returns an enveloped result (an array).</p>
<p>First element (status) is an integer containing HTTP status code (200 means OK, 4xx caller error, 5xx function error). Second element (msg) is a string containing error message, or 'OK' if status is 200. Third element (result) is optional, the actual result. Fourth element (meta) is called result metadata and is optional, a hash that contains extra information.</p>
<p>Return value: (any)</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
