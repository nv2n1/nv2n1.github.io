---
title: "CGI::Test::Page::Real(3)"
name: "cgi-test-page-real"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-page-real/"
description: "CGI::Test::Page::Real – Abstract representation of a real page"
---

<p>CGI::Test::Page::Real – Abstract representation of a real page</p> <h2>SYNOPSIS</h2>
<pre><code> # Inherits from CGI::Test::Page
 # $page holds a CGI::Test::Page::Real object
 use CGI::Test;
 ok 1, $page-&gt;raw_content =~ /test is ok/;
 ok 2, $page-&gt;uri-&gt;scheme eq "http";
 ok 3, $page-&gt;content_type !~ /html/;</code></pre><h2>DESCRIPTION</h2>
<p>This class is the representation of a real page, i.e. something physically returned by the server and which is not an error.</p> <h2>INTERFACE</h2>
<p>The interface is the same as the one described in CGI::Test::Page, with the following additions:</p>
<dl> 
<dt>&quot;raw_content&quot;</dt> 
<dd>Returns the raw content of the page, as a string.</dd> 
<dt>&quot;raw_content_ref&quot;</dt> 
<dd>Returns a reference to the raw content of the page, to avoid making yet another copy.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>The URI object, identifying the page we requested.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Page</b>(3), <b>CGI::Test::Page::HTML</b>(3), <b>CGI::Test::Page::Other</b>(3), <b>CGI::Test::Page::Text</b>(3), <b><a href="/docs/linux/man/3-uri/">URI</a></b>(3).</p>
