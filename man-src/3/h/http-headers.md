---
title: "HTTP::Headers(3)"
name: "http-headers"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers/"
description: "HTTP::Headers – Class encapsulating HTTP Message headers"
---

<p>HTTP::Headers – Class encapsulating HTTP Message headers</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code> require HTTP::Headers;
 $h = HTTP::Headers-&gt;new;
 $h-&gt;header('Content-Type' =&gt; 'text/plain');  # set
 $ct = $h-&gt;header('Content-Type');            # get
 $h-&gt;remove_header('Content-Type');           # delete</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;HTTP::Headers&quot; class encapsulates HTTP-style message headers. The headers consist of attribute-value pairs also called fields, which may be repeated, and which are printed in a particular order. The field names are cases insensitive.</p>
<p>Instances of this class are usually created as member variables of the &quot;HTTP::Request&quot; and &quot;HTTP::Response&quot; classes, internal to the library.</p>
<p>The following methods are available:</p>
<dl> 
<dt>$h = HTTP::Headers-&gt;new</dt> 
<dd>Constructs a new &quot;HTTP::Headers&quot; object. You might pass some initial attribute-value pairs as parameters to the constructor. <i>E.g.</i>:  <pre> $h = HTTP::Headers-&gt;new(
       Date         =&gt; 'Thu, 03 Feb 1994 00:00:00 GMT',
       Content_Type =&gt; 'text/html; version=3.2',
       Content_Base =&gt; 'http://www.perl.org/');
    </pre> <p>The constructor arguments are passed to the &quot;header&quot; method which is described below.</p> </dd> 
<dt>$h-&gt;clone</dt> 
<dd>Returns a copy of this &quot;HTTP::Headers&quot; object.</dd> 
<dt>$h-&gt;header( $field )</dt> 
 
<dt>$h-&gt;header( $field =&gt; $value )</dt> 
 
<dt>$h-&gt;header( $f1 =&gt; $v1, $f2 =&gt; $v2, ... )</dt> 
<dd>Get or set the value of one or more header fields. The header field name ($field) is not case sensitive. To make the life easier for perl users who wants to avoid quoting before the =&gt; operator, you can use '_' as a replacement for '-' in header names. <p>The <b>header()</b> method accepts multiple ($field =&gt; $value) pairs, which means that you can update several fields with a single invocation.</p> <p>The $value argument may be a plain string or a reference to an array of strings for a multi-valued field. If the $value is provided as &quot;undef&quot; then the field is removed. If the $value is not given, then that header field will remain unchanged. In addition to being a string, $value may be something that stringifies.</p> <p>The old value (or values) of the last of the header fields is returned. If no such field exists &quot;undef&quot; will be returned.</p> <p>A multi-valued field will be returned as separate values in list context and will be concatenated with &quot;, &quot; as separator in scalar context. The HTTP spec (RFC 2616) promises that joining multiple values in this way will not change the semantic of a header field, but in practice there are cases like old-style Netscape cookies (see HTTP::Cookies) where &quot;,&quot; is used as part of the syntax of a single field value.</p> <p>Examples:</p>  <pre> $header-&gt;header(MIME_Version =&gt; '1.0',
                 User_Agent   =&gt; 'My-Web-Client/0.01');
 $header-&gt;header(Accept =&gt; &quot;text/html, text/plain, image/*&quot;);
 $header-&gt;header(Accept =&gt; [qw(text/html text/plain image/*)]);
 @accepts = $header-&gt;header('Accept');  # get multiple values
 $accepts = $header-&gt;header('Accept');  # get values as a single string
    </pre> </dd> 
<dt>$h-&gt;push_header( $field =&gt; $value )</dt> 
 
<dt>$h-&gt;push_header( $f1 =&gt; $v1, $f2 =&gt; $v2, ... )</dt> 
<dd>Add a new field value for the specified header field. Previous values for the same field are retained. <p>As for the <b>header()</b> method, the field name ($field) is not case sensitive and '_' can be used as a replacement for '-'.</p> <p>The $value argument may be a scalar or a reference to a list of scalars.</p>  <pre> $header-&gt;push_header(Accept =&gt; 'image/jpeg');
 $header-&gt;push_header(Accept =&gt; [map &quot;image/$_&quot;, qw(gif png tiff)]);
    </pre> </dd> 
<dt>$h-&gt;init_header( $field =&gt; $value )</dt> 
<dd>Set the specified header to the given value, but only if no previous value for that field is set. <p>The header field name ($field) is not case sensitive and '_' can be used as a replacement for '-'.</p> <p>The $value argument may be a scalar or a reference to a list of scalars.</p> </dd> 
<dt>$h-&gt;remove_header( $field, ... )</dt> 
<dd>This function removes the header fields with the specified names. <p>The header field names ($field) are not case sensitive and '_' can be used as a replacement for '-'.</p> <p>The return value is the values of the fields removed. In scalar context the number of fields removed is returned.</p> <p>Note that if you pass in multiple field names then it is generally not possible to tell which of the returned values belonged to which field.</p> </dd> 
<dt>$h-&gt;remove_content_headers</dt> 
<dd>This will remove all the header fields used to describe the content of a message. All header field names prefixed with &quot;Content-&quot; fall into this category, as well as &quot;Allow&quot;, &quot;Expires&quot; and &quot;Last-Modified&quot;. RFC 2616 denotes these fields as <i>Entity Header</i> <i>Fields</i>. <p>The return value is a new &quot;HTTP::Headers&quot; object that contains the removed headers only.</p> </dd> 
<dt>$h-&gt;clear</dt> 
<dd>This will remove all header fields.</dd> 
<dt>$h-&gt;header_field_names</dt> 
<dd>Returns the list of distinct names for the fields present in the header. The field names have case as suggested by HTTP spec, and the names are returned in the recommended &quot;Good Practice&quot; order. <p>In scalar context return the number of distinct field names.</p> </dd> 
<dt>$h-&gt;scan( \&amp;process_header_field )</dt> 
<dd>Apply a subroutine to each header field in turn. The callback routine is called with two parameters; the name of the field and a single value (a string). If a header field is multi-valued, then the routine is called once for each value. The field name passed to the callback routine has case as suggested by HTTP spec, and the headers will be visited in the recommended &quot;Good Practice&quot; order. <p>Any return values of the callback routine are ignored. The loop can be broken by raising an exception (&quot;die&quot;), but the caller of <b>scan()</b> would have to trap the exception itself.</p> </dd> 
<dt>$h-&gt;<b>flatten()</b></dt> 
<dd>Returns the list of pairs of keys and values.</dd> 
<dt>$h-&gt;as_string</dt> 
 
<dt>$h-&gt;as_string( $eol )</dt> 
<dd>Return the header fields as a formatted MIME header. Since it internally uses the &quot;scan&quot; method to build the string, the result will use case as suggested by HTTP spec, and it will follow recommended &quot;Good Practice&quot; of ordering the header fields. Long header values are not folded. <p>The optional $eol parameter specifies the line ending sequence to use. The default is &quot;\n&quot;. Embedded &quot;\n&quot; characters in header field values will be substituted with this line ending sequence.</p> </dd>
</dl> <h2>CONVENIENCE METHODS</h2>
<p>The most frequently used headers can also be accessed through the following convenience methods. Most of these methods can both be used to read and to set the value of a header. The header value is set if you pass an argument to the method. The old header value is always returned. If the given header did not exist then &quot;undef&quot; is returned.</p>
<p>Methods that deal with dates/times always convert their value to system time (seconds since Jan 1, 1970) and they also expect this kind of value when the header value is set.</p>
<dl> 
<dt>$h-&gt;date</dt> 
<dd>This header represents the date and time at which the message was originated. <i>E.g.</i>:  <pre>  $h-&gt;date(time);  # set current date
    </pre> </dd> 
<dt>$h-&gt;expires</dt> 
<dd>This header gives the date and time after which the entity should be considered stale.</dd> 
<dt>$h-&gt;if_modified_since</dt> 
 
<dt>$h-&gt;if_unmodified_since</dt> 
<dd>These header fields are used to make a request conditional. If the requested resource has (or has not) been modified since the time specified in this field, then the server will return a &quot;304 Not Modified&quot; response instead of the document itself.</dd> 
<dt>$h-&gt;last_modified</dt> 
<dd>This header indicates the date and time at which the resource was last modified. <i>E.g.</i>:  <pre>  # check if document is more than 1 hour old
  if (my $last_mod = $h-&gt;last_modified) {
      if ($last_mod &lt; time - 60*60) {
          ...
      }
  }
    </pre> </dd> 
<dt>$h-&gt;content_type</dt> 
<dd>The Content-Type header field indicates the media type of the message content. <i>E.g.</i>:  <pre>  $h-&gt;content_type('text/html');
    </pre> <p>The value returned will be converted to lower case, and potential parameters will be chopped off and returned as a separate value if in an array context. If there is no such header field, then the empty string is returned. This makes it safe to do the following:</p>  <pre>  if ($h-&gt;content_type eq 'text/html') {
     # we enter this place even if the real header value happens to
     # be 'TEXT/HTML; version=3.0'
     ...
  }
    </pre> </dd> 
<dt>$h-&gt;content_type_charset</dt> 
<dd>Returns the upper-cased charset specified in the Content-Type header. In list context return the lower-cased bare content type followed by the upper-cased charset. Both values will be &quot;undef&quot; if not specified in the header.</dd> 
<dt>$h-&gt;content_is_text</dt> 
<dd>Returns TRUE if the Content-Type header field indicate that the content is textual.</dd> 
<dt>$h-&gt;content_is_html</dt> 
<dd>Returns TRUE if the Content-Type header field indicate that the content is some kind of HTML (including XHTML). This method can't be used to set Content-Type.</dd> 
<dt>$h-&gt;content_is_xhtml</dt> 
<dd>Returns TRUE if the Content-Type header field indicate that the content is XHTML. This method can't be used to set Content-Type.</dd> 
<dt>$h-&gt;content_is_xml</dt> 
<dd>Returns TRUE if the Content-Type header field indicate that the content is XML. This method can't be used to set Content-Type.</dd> 
<dt>$h-&gt;content_encoding</dt> 
<dd>The Content-Encoding header field is used as a modifier to the media type. When present, its value indicates what additional encoding mechanism has been applied to the resource.</dd> 
<dt>$h-&gt;content_length</dt> 
<dd>A decimal number indicating the size in bytes of the message content.</dd> 
<dt>$h-&gt;content_language</dt> 
<dd>The natural language(s) of the intended audience for the message content. The value is one or more language tags as defined by RFC 1766. Eg. &quot;no&quot; for some kind of Norwegian and &quot;en-US&quot; for English the way it is written in the US.</dd> 
<dt>$h-&gt;title</dt> 
<dd>The title of the document. In libwww-perl this header will be initialized automatically from the &lt;TITLE&gt;...&lt;/TITLE&gt; element of HTML documents. <i>This header is no longer part of the HTTP</i> <i>standard.</i></dd> 
<dt>$h-&gt;user_agent</dt> 
<dd>This header field is used in request messages and contains information about the user agent originating the request. <i>E.g.</i>:  <pre>  $h-&gt;user_agent('Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 6.0)');
    </pre> </dd> 
<dt>$h-&gt;server</dt> 
<dd>The server header field contains information about the software being used by the originating server program handling the request.</dd> 
<dt>$h-&gt;from</dt> 
<dd>This header should contain an Internet e-mail address for the human user who controls the requesting user agent. The address should be machine-usable, as defined by RFC822. E.g.:  <pre>  $h-&gt;from('King Kong &lt;king@kong.com&gt;');
    </pre> <p><i>This header is no longer part of the HTTP standard.</i></p> </dd> 
<dt>$h-&gt;referer</dt> 
<dd>Used to specify the address (URI) of the document from which the requested resource address was obtained. <p>The &quot;Free On-line Dictionary of Computing&quot; as this to say about the word <i>referer</i>:</p>  <pre>     &lt;World-Wide Web&gt; A misspelling of &quot;referrer&quot; which
     somehow made it into the {HTTP} standard.  A given {web
     page}'s referer (sic) is the {URL} of whatever web page
     contains the link that the user followed to the current
     page.  Most browsers pass this information as part of a
     request.
     (1998-10-19)
    </pre> <p>By popular demand &quot;referrer&quot; exists as an alias for this method so you can avoid this misspelling in your programs and still send the right thing on the wire.</p> <p>When setting the referrer, this method removes the fragment from the given URI if it is present, as mandated by RFC2616. Note that the removal does <i>not</i> happen automatically if using the <b>header()</b>, <b>push_header()</b> or <b>init_header()</b> methods to set the referrer.</p> </dd> 
<dt>$h-&gt;www_authenticate</dt> 
<dd>This header must be included as part of a &quot;401 Unauthorized&quot; response. The field value consist of a challenge that indicates the authentication scheme and parameters applicable to the requested URI.</dd> 
<dt>$h-&gt;proxy_authenticate</dt> 
<dd>This header must be included in a &quot;407 Proxy Authentication Required&quot; response.</dd> 
<dt>$h-&gt;authorization</dt> 
 
<dt>$h-&gt;proxy_authorization</dt> 
<dd>A user agent that wishes to authenticate itself with a server or a proxy, may do so by including these headers.</dd> 
<dt>$h-&gt;authorization_basic</dt> 
<dd>This method is used to get or set an authorization header that use the &quot;Basic Authentication Scheme&quot;. In array context it will return two values; the user name and the password. In scalar context it will return <i>&quot;uname:password&quot;</i> as a single string value. <p>When used to set the header value, it expects two arguments. <i>E.g.</i>:</p>  <pre>  $h-&gt;authorization_basic($uname, $password);
    </pre> <p>The method will croak if the $uname contains a colon ':'.</p> </dd> 
<dt>$h-&gt;proxy_authorization_basic</dt> 
<dd>Same as <b>authorization_basic()</b> but will set the &quot;Proxy-Authorization&quot; header instead.</dd>
</dl> <h2>NON-CANONICALIZED FIELD NAMES</h2>
<p>The header field name spelling is normally canonicalized including the '_' to '-' translation. There are some application where this is not appropriate. Prefixing field names with ':' allow you to force a specific spelling. For example if you really want a header field name to show up as &quot;foo_bar&quot; instead of &quot;Foo-Bar&quot;, you might set it like this:</p>

<pre>  $h-&gt;header(&quot;:foo_bar&quot; =&gt; 1);
</pre>
<p>These field names are returned with the ':' intact for $h-&gt;header_field_names and the $h-&gt;scan callback, but the colons do not show in $h-&gt;as_string.</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
