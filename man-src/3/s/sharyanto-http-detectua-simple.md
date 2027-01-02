---
title: "SHARYANTO::HTTP::DetectUA::Simple(3)"
name: "sharyanto-http-detectua-simple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-http-detectua-simple/"
description: "SHARYANTO::HTTP::DetectUA::Simple – A very simple and generic browser detection library"
---

<p>SHARYANTO::HTTP::DetectUA::Simple – A very simple and generic browser detection library</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::HTTP::DetectUA::Simple (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>SEE ALSO</h2>
<p>SHARYANTO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DESCRIPTION</h2>
<p>I needed a simple and fast routine which can detect whether HTTP client is a GUI browser (like Chrome or Firefox), a text browser (like Lynx or Links), or neither (like curl, or LWP). Hence, this module.</p> <h2>FUNCTIONS</h2> <h3>detect_http_ua_simple($env) -&gt; [status, msg, result, meta]</h3>
<p>Detect whether HTTP client is a GUI/TUI browser.</p>
<p>This function is a simple and fast routine to detect whether HTTP client is a GUI browser (like Chrome or Firefox), a text-based browser (like Lynx or Links), or neither (like curl or LWP). Extra information can be provided in the future.</p>
<p>Currently these heuristic rules are used:</p>
<ul> <li>check popular browser markers in User-Agent header (e.g. 'Chrome', 'Opera');</li> <li>check Accept header for 'image/';</li>
</ul>
<p>It is several times faster than the other equivalent Perl modules, this is because it does significantly less.</p>
<p>Arguments ('*' denotes required arguments):</p>
<dl> 
<dt>•</dt> 
<dd><b>env</b> =&gt; <i>any</i> <p>CGI-compatible environment, e.g. \%ENV or PSGI's $env.</p> </dd>
</dl>
<p>Returns an enveloped result (an array).</p>
<p>First element (status) is an integer containing HTTP status code (200 means OK, 4xx caller error, 5xx function error). Second element (msg) is a string containing error message, or 'OK' if status is 200. Third element (result) is optional, the actual result. Fourth element (meta) is called result metadata and is optional, a hash that contains extra information.</p>
<p>Return value: (hash)</p>
<ul> <li>'is_gui_browser' key will be set to true if HTTP client is a GUI browser.</li> <li>'is_text_browser' key will be set to true if HTTP client is a text/TUI browser.</li> <li>'is_browser' key will be set to true if either 'is_gui_browser' or 'is_text_browser' is set to true.</li>
</ul>
<p>See also:</p>

<p>* HTML::ParseBrowser</p><p>* HTTP::BrowserDetect</p>
<p>* HTTP::DetectUserAgent</p>
<p>* Parse::HTTP::UserAgent</p>
<p>* HTTP::headers::UserAgent</p>
