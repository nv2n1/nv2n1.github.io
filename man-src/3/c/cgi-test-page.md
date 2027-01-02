---
title: "CGI::Test::Page(3)"
name: "cgi-test-page"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-test-page/"
description: "CGI::Test::Page – Abstract represention of an HTTP reply content"
---

<p>CGI::Test::Page – Abstract represention of an HTTP reply content</p> <h2>SYNOPSIS</h2>
<pre><code> # Deferred class, only heirs can be created
 # $page holds a CGI::Test::Page object
 use CGI::Test;
 ok 1, $page-&gt;is_ok;
 ok 2, $page-&gt;user ne '';    # authenticated access
 my $ctype = $page-&gt;content_type;
 ok 3, $ctype eq "text/plain";
 $page-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CGI::Test::Page&quot; class is deferred. It is an abstract representation of an HTTP reply content, which would be displayed on a browser, as a page. It does not necessarily hold HTML content.</p>
<p>Here is an outline of the class hierarchy tree, with the leading &quot;CGI::Test::&quot; string stripped for readability, and a trailing &quot;*&quot; indicating deferred clases:</p>

<pre>    Page*
      Page::Error
      Page::Real*
        Page::HTML
        Page::Other
        Page::Text
</pre>
<p>Those classes are constructed as needed by &quot;CGI::Test&quot;. You must always call <i>delete</i> on them to break the circular references if you care about reclaiming unused memory.</p> <h2>INTERFACE</h2>
<p>This is the interface defined at the &quot;CGI::Test::Page&quot; level. Each subclass may add further specific features, but the following is available to the whole hierarchy:</p>
<dl> 
<dt>&quot;content_type&quot;</dt> 
<dd>The MIME content type, along with parameters, as it appeared in the headers. For instance, it can be:  <pre>        text/html; charset=ISO-8859-1
    </pre> <p>Don't assume it to be just &quot;text/html&quot; though. Use something like:</p>  <pre>        ok 1, $page-&gt;content_type =~ m|^text/html\b|;
    </pre> <p>in your regression tests, which will match whether there are parameters following the content type or not.</p> </dd> 
<dt>&quot;delete&quot;</dt> 
<dd>Breaks circular references to allow proper reclaiming of unused memory. Must be the last thing to call on the object before forgetting about it.</dd> 
<dt>&quot;error_code&quot;</dt> 
<dd>The error code. Will be 0 to mean OK, but otherwise HTTP error codes are used, as described by HTTP::Status.</dd> 
<dt>&quot;forms&quot;</dt> 
<dd>Returns a list reference containing all the CGI forms on the page, as &quot;CGI::Test::Form&quot; objects. Will be an empty list for anything but &quot;CGI::Test::Page::HTML&quot;, naturally.</dd> 
<dt>&quot;form_count&quot;</dt> 
<dd>The amount of forms held in the &quot;forms&quot; list.</dd> 
<dt>&quot;is_error&quot;</dt> 
<dd>Returns <i>true</i> when the page indicates an HTTP error.</dd> 
<dt>&quot;is_ok&quot;</dt> 
<dd>Returns <i>true</i> when the page is not the result of an HTTP error.</dd> 
<dt>&quot;server&quot;</dt> 
<dd>Returns the server object that returned the page. Currently, this is the &quot;CGI::Test&quot; object, but it might change one day. In any case, this is the place where GET/POST requests may be addresed.</dd> 
<dt>&quot;user&quot;</dt> 
<dd>The authenticated user that requested this page, or &quot;undef&quot; if no authentication was made.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author is Raphael Manfredi.</p>
<p>Steven Hilton was long time maintainer of this module.</p>
<p>Current maintainer is Alexander Tokarev <i>&lt;tokarev@cpan.org&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>CGI::Test::Page::Error</b>(3), <b>CGI::Test::Page::Real</b>(3).</p>
