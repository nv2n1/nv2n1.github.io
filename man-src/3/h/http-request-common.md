---
title: "HTTP::Request::Common(3)"
name: "http-request-common"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-request-common/"
description: "HTTP::Request::Common – Construct common HTTP::Request objects"
---

<p>HTTP::Request::Common – Construct common HTTP::Request objects</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Request::Common;
  $ua = LWP::UserAgent-&gt;new;
  $ua-&gt;request(GET 'http://www.sn.no/');
  $ua-&gt;request(POST 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);
  $ua-&gt;request(PATCH 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);
  $ua-&gt;request(PUT 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);
  $ua-&gt;request(OPTIONS 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);
  use HTTP::Request::Common qw(DELETE QUERY);
  $ua-&gt;request(DELETE 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);
  $ua-&gt;request(QUERY 'http://somewhere/foo', foo =&gt; bar, bar =&gt; foo);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that return newly created &quot;HTTP::Request&quot; objects. These functions are usually more convenient to use than the standard &quot;HTTP::Request&quot; constructor for the most common requests.</p>
<p>Note that LWP::UserAgent has several convenience methods, including &quot;get&quot;, &quot;head&quot;, &quot;delete&quot;, &quot;post&quot; and &quot;put&quot;.</p>
<p>The following functions are provided:</p>
<dl> 
<dt>GET $url</dt> 
 
<dt>GET $url, Header =&gt; Value,...</dt> 
<dd>The &quot;GET&quot; function returns an HTTP::Request object initialized with the &quot;GET&quot; method and the specified URL. It is roughly equivalent to the following call  <pre>  HTTP::Request-&gt;new(
     GET =&gt; $url,
     HTTP::Headers-&gt;new(Header =&gt; Value,...),
  )
    </pre> <p>but is less cluttered. What is different is that a header named &quot;Content&quot; will initialize the content part of the request instead of setting a header field. Note that GET requests should normally not have a content, so this hack makes more sense for the &quot;PUT&quot;, &quot;PATCH&quot; <br/> and &quot;POST&quot; functions described below.</p> <p>The get(...) method of LWP::UserAgent exists as a shortcut for &quot;$ua-&gt;request(GET ...)&quot;.</p> </dd> 
<dt>HEAD $url</dt> 
 
<dt>HEAD $url, Header =&gt; Value,...</dt> 
<dd>Like <b>GET()</b> but the method in the request is &quot;HEAD&quot;. <p>The head(...) method of LWP::UserAgent exists as a shortcut for &quot;$ua-&gt;request(HEAD ...)&quot;.</p> </dd> 
<dt>DELETE $url</dt> 
 
<dt>DELETE $url, Header =&gt; Value,...</dt> 
<dd>Like &quot;GET&quot; but the method in the request is &quot;DELETE&quot;. This function is not exported by default.</dd> 
<dt>PATCH $url</dt> 
 
<dt>PATCH $url, Header =&gt; Value,...</dt> 
 
<dt>PATCH $url, $form_ref, Header =&gt; Value,...</dt> 
 
<dt>PATCH $url, Header =&gt; Value,..., Content =&gt; $form_ref</dt> 
 
<dt>PATCH $url, Header =&gt; Value,..., Content =&gt; $content</dt> 
<dd>The same as &quot;POST&quot; below, but the method in the request is &quot;PATCH&quot;.</dd> 
<dt>PUT $url</dt> 
 
<dt>PUT $url, Header =&gt; Value,...</dt> 
 
<dt>PUT $url, $form_ref, Header =&gt; Value,...</dt> 
 
<dt>PUT $url, Header =&gt; Value,..., Content =&gt; $form_ref</dt> 
 
<dt>PUT $url, Header =&gt; Value,..., Content =&gt; $content</dt> 
<dd>The same as &quot;POST&quot; below, but the method in the request is &quot;PUT&quot;</dd> 
<dt>OPTIONS $url</dt> 
 
<dt>OPTIONS $url, Header =&gt; Value,...</dt> 
 
<dt>OPTIONS $url, $form_ref, Header =&gt; Value,...</dt> 
 
<dt>OPTIONS $url, Header =&gt; Value,..., Content =&gt; $form_ref</dt> 
 
<dt>OPTIONS $url, Header =&gt; Value,..., Content =&gt; $content</dt> 
<dd>The same as &quot;POST&quot; below, but the method in the request is &quot;OPTIONS&quot; <p>This was added in version 6.21, so you should require that in your code:</p>  <pre> use HTTP::Request::Common 6.21;
    </pre> </dd> 
<dt>POST $url</dt> 
 
<dt>POST $url, Header =&gt; Value,...</dt> 
 
<dt>POST $url, $form_ref, Header =&gt; Value,...</dt> 
 
<dt>POST $url, Header =&gt; Value,..., Content =&gt; $form_ref</dt> 
 
<dt>POST $url, Header =&gt; Value,..., Content =&gt; $content</dt> 
<dd>&quot;OPTIONS&quot;, &quot;POST&quot;, &quot;PATCH&quot;, &quot;PUT&quot; and &quot;QUERY&quot; all work with the same parameters.  <pre>  %data = ( title =&gt; 'something', body =&gt; something else' );
  $ua = LWP::UserAgent-&gt;new();
  $request = HTTP::Request::Common::POST( $url, [ %data ] );
  $response = $ua-&gt;request($request);
    </pre> <p>They take a second optional array or hash reference parameter $form_ref. The content can also be specified directly using the &quot;Content&quot; pseudo-header, and you may also provide the $form_ref this way.</p> <p>The &quot;Content&quot; pseudo-header steals a bit of the header field namespace as there is no way to directly specify a header that is actually called &quot;Content&quot;. If you really need this you must update the request returned in a separate statement.</p> <p>The $form_ref argument can be used to pass key/value pairs for the form content. By default we will initialize a request using the &quot;application/x-www-form-urlencoded&quot; content type. This means that you can emulate an HTML &lt;form&gt; POSTing like this:</p>  <pre>  POST 'http://www.perl.org/survey.cgi',
       [ name   =&gt; 'Gisle Aas',
         email  =&gt; 'gisle@aas.no',
         gender =&gt; 'M',
         born   =&gt; '1964',
         perc   =&gt; '3%',
       ];
    </pre> <p>This will create an HTTP::Request object that looks like this:</p>  <pre>  POST http://www.perl.org/survey.cgi
  Content-Length: 66
  Content-Type: application/x-www-form-urlencoded
  name=Gisle%20Aas&amp;email=gisle%40aas.no&amp;gender=M&amp;born=1964&amp;perc=3%25
    </pre> <p>Multivalued form fields can be specified by either repeating the field name or by passing the value as an array reference.</p> <p>The POST method also supports the &quot;multipart/form-data&quot; content used for <i>Form-based File Upload</i> as specified in RFC 1867. You trigger this content format by specifying a content type of 'form-data' as one of the request headers. If one of the values in the $form_ref is an array reference, then it is treated as a file part specification with the following interpretation:</p>  <pre>  [ $file, $filename, Header =&gt; Value... ]
  [ undef, $filename, Header =&gt; Value,..., Content =&gt; $content ]
    </pre> <p>The first value in the array ($file) is the name of a file to open. This file will be read and its content placed in the request. The routine will croak if the file can't be opened. Use an &quot;undef&quot; as $file value if you want to specify the content directly with a &quot;Content&quot; header. The $filename is the filename to report in the request. If this value is undefined, then the basename of the $file will be used. You can specify an empty string as $filename if you want to suppress sending the filename when you provide a $file value.</p> <p>If a $file is provided by no &quot;Content-Type&quot; header, then &quot;Content-Type&quot; and &quot;Content-Encoding&quot; will be filled in automatically with the values returned by LWP::MediaTypes::guess_media_type()</p> <p>Sending my <i>~/.profile</i> to the survey used as example above can be achieved by this:</p>  <pre>  POST 'http://www.perl.org/survey.cgi',
       Content_Type =&gt; 'form-data',
       Content      =&gt; [ name  =&gt; 'Gisle Aas',
                         email =&gt; 'gisle@aas.no',
                         gender =&gt; 'M',
                         born   =&gt; '1964',
                         init   =&gt; [&quot;$ENV{HOME}/.profile&quot;],
                       ]
    </pre> <p>This will create an HTTP::Request object that almost looks this (the boundary and the content of your <i>~/.profile</i> is likely to be different):</p>  <pre>  POST http://www.perl.org/survey.cgi
  Content-Length: 388
  Content-Type: multipart/form-data; boundary=&quot;6G+f&quot;
  --6G+f
  Content-Disposition: form-data; name=&quot;name&quot;
  Gisle Aas
  --6G+f
  Content-Disposition: form-data; name=&quot;email&quot;
  gisle@aas.no
  --6G+f
  Content-Disposition: form-data; name=&quot;gender&quot;
  M
  --6G+f
  Content-Disposition: form-data; name=&quot;born&quot;
  1964
  --6G+f
  Content-Disposition: form-data; name=&quot;init&quot;; filename=&quot;.profile&quot;
  Content-Type: text/plain
  PATH=/local/perl/bin:$PATH
  export PATH
  --6G+f--
    </pre> <p>If you set the $DYNAMIC_FILE_UPLOAD variable (exportable) to some TRUE value, then you get back a request object with a subroutine closure as the content attribute. This subroutine will read the content of any files on demand and return it in suitable chunks. This allow you to upload arbitrary big files without using lots of memory. You can even upload infinite files like <i>/dev/audio</i> if you wish; however, if the file is not a plain file, there will be no &quot;Content-Length&quot; header defined for the request. Not all servers (or server applications) like this. Also, if the file(s) change in size between the time the &quot;Content-Length&quot; is calculated and the time that the last chunk is delivered, the subroutine will &quot;croak&quot;.</p> <p>The post(...) method of LWP::UserAgent exists as a shortcut for &quot;$ua-&gt;request(POST ...)&quot;.</p> </dd> 
<dt>QUERY $url</dt> 
 
<dt>QUERY $url, Header =&gt; Value,...</dt> 
 
<dt>QUERY $url, $form_ref, Header =&gt; Value,...</dt> 
 
<dt>QUERY $url, Header =&gt; Value,..., Content =&gt; $form_ref</dt> 
 
<dt>QUERY $url, Header =&gt; Value,..., Content =&gt; $content</dt> 
<dd>The same as &quot;POST&quot; above, but the method in the request is &quot;QUERY&quot;, the safe, idempotent method with content defined by RFC 10008 &lt;https://www.rfc-editor.org/rfc/rfc10008.html&gt;. This function is not exported by default. <p>This was added in version 7.04, so you should require that in your code:</p>  <pre> use HTTP::Request::Common 7.04 qw(QUERY);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Request, LWP::UserAgent</p>
<p>Also, there are some examples in &quot;EXAMPLES&quot; in HTTP::Request that you might find useful. For example, batch requests are explained there.</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
