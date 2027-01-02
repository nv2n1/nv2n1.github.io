---
title: "CGI::Test::Page::HTML(3)"
name: "cgi-test-page-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-page-html/"
description: "CGI::Test::Page::HTML – A HTML page reply"
---

<p>CGI::Test::Page::HTML – A HTML page reply</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Page::Real</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an HTTP reply containing &quot;text/html&quot; data. When testing CGI scripts, this is usually what one gets back.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Page::Real, with the following addition:</p>
<dl> 
<dt>&quot;tree&quot;</dt> 
<dd>Returns the root of the HTML tree of the page content, as an HTML::Element node.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Page::Real</b>(3), <b>HTML::Element</b>(3).</p>
