---
title: "HTTP::Message(3)"
name: "http-message"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-message/"
description: "HTTP::Message – HTTP style message (base class)"
---

<p>HTTP::Message – HTTP style message (base class)</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code> use parent 'HTTP::Message';</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;HTTP::Message&quot; object contains some headers and a content body. The following methods are available:</p>
<dl> 
<dt>$mess = HTTP::Message-&gt;new</dt> 
 
<dt>$mess = HTTP::Message-&gt;new( $headers )</dt> 
 
<dt>$mess = HTTP::Message-&gt;new( $headers, $content )</dt> 
<dd>This constructs a new message object. Normally you would want construct &quot;HTTP::Request&quot; or &quot;HTTP::Response&quot; objects instead. <p>The optional $header argument should be a reference to an &quot;HTTP::Headers&quot; object or a plain array reference of key/value pairs. If an &quot;HTTP::Headers&quot; object is provided then a copy of it will be embedded into the constructed message, i.e. it will not be owned and can be modified afterwards without affecting the message.</p> <p>The optional $content argument should be a string of bytes.</p> </dd> 
<dt>$mess = HTTP::Message-&gt;parse( $str )</dt> 
<dd>This constructs a new message object by parsing the given string.</dd> 
<dt>$mess-&gt;headers</dt> 
<dd>Returns the embedded &quot;HTTP::Headers&quot; object.</dd> 
<dt>$mess-&gt;headers_as_string</dt> 
 
<dt>$mess-&gt;headers_as_string( $eol )</dt> 
<dd>Call the <b>as_string()</b> method for the headers in the message. This will be the same as  <pre>    $mess-&gt;headers-&gt;as_string
    </pre> <p>but it will make your program a whole character shorter :-)</p> </dd> 
<dt>$mess-&gt;content</dt> 
 
<dt>$mess-&gt;content( $bytes )</dt> 
<dd>The <b>content()</b> method sets the raw content if an argument is given. If no argument is given the content is not touched. In either case the original raw content is returned. <p>If the &quot;undef&quot; argument is given, the content is reset to its default value, which is an empty string.</p> <p>Note that the content should be a string of bytes. Strings in perl can contain characters outside the range of a byte. The &quot;Encode&quot; module can be used to turn such strings into a string of bytes.</p> </dd> 
<dt>$mess-&gt;add_content( $bytes )</dt> 
<dd>The <b>add_content()</b> methods appends more data bytes to the end of the current content buffer.</dd> 
<dt>$mess-&gt;add_content_utf8( $string )</dt> 
<dd>The <b>add_content_utf8()</b> method appends the UTF-8 bytes representing the string to the end of the current content buffer.</dd> 
<dt>$mess-&gt;content_ref</dt> 
 
<dt>$mess-&gt;content_ref( \$bytes )</dt> 
<dd>The <b>content_ref()</b> method will return a reference to content buffer string. It can be more efficient to access the content this way if the content is huge, and it can even be used for direct manipulation of the content, for instance:  <pre>  ${$res-&gt;content_ref} =~ s/\bfoo\b/bar/g;
    </pre> <p>This example would modify the content buffer in-place.</p> <p>If an argument is passed it will setup the content to reference some external source. The <b>content()</b> and <b>add_content()</b> methods will automatically dereference scalar references passed this way. For other references <b>content()</b> will return the reference itself and <b>add_content()</b> will refuse to do anything.</p> </dd> 
<dt>$mess-&gt;content_charset</dt> 
<dd>This returns the charset used by the content in the message. The charset is either found as the charset attribute of the &quot;Content-Type&quot; header or by guessing. <p>See &lt;http://www.w3.org/TR/REC-html40/charset.html#spec-char-encoding&gt; for details about how charset is determined.</p> </dd> 
<dt>$mess-&gt;decoded_content( %options )</dt> 
<dd>Returns the content with any &quot;Content-Encoding&quot; undone and, for textual content (&quot;Content-Type&quot; values starting with &quot;text/&quot;, exactly matching &quot;application/xml&quot;, or ending with &quot;+xml&quot;), the raw content's character set decoded into Perl's Unicode string format. Note that this does not currently &lt;https://github.com/libwww-perl/HTTP-Message/pull/99&gt; attempt to decode declared character sets for any other content types like &quot;application/json&quot; or &quot;application/javascript&quot;. If the &quot;Content-Encoding&quot; or &quot;charset&quot; of the message is unknown, this method will fail by returning &quot;undef&quot;. <p>The following options can be specified.</p> </dd>
</dl> <dl> 
<dt>&quot;charset&quot;</dt> 
<dd>This overrides the charset parameter for text content. The value &quot;none&quot; can used to suppress decoding of the charset.</dd> 
<dt>&quot;default_charset&quot;</dt> 
<dd>This overrides the default charset guessed by <b>content_charset()</b> or if that fails &quot;ISO-8859-1&quot;.</dd> 
<dt>&quot;alt_charset&quot;</dt> 
<dd>If decoding fails because the charset specified in the Content-Type header isn't recognized by Perl's Encode module, then try decoding using this charset instead of failing. The &quot;alt_charset&quot; might be specified as &quot;none&quot; to simply return the string without any decoding of charset as alternative.</dd> 
<dt>&quot;charset_strict&quot;</dt> 
<dd>Abort decoding if malformed characters is found in the content. By default you get the substitution character (&quot;\x{FFFD}&quot;) in place of malformed characters.</dd> 
<dt>&quot;raise_error&quot;</dt> 
<dd>If TRUE then raise an exception if not able to decode content. Reason might be that the specified &quot;Content-Encoding&quot; or &quot;charset&quot; is not supported. If this option is FALSE, then <b>decoded_content()</b> will return &quot;undef&quot; on errors, but will still set $@.</dd> 
<dt>&quot;ref&quot;</dt> 
<dd>If TRUE then a reference to decoded content is returned. This might be more efficient in cases where the decoded content is identical to the raw content as no data copying is required in this case.</dd>
</dl> 
<dl> 
<dt>$mess-&gt;decodable</dt> 
 
<dt><b>HTTP::Message::decodable()</b></dt> 
<dd>This returns the encoding identifiers that <b>decoded_content()</b> can process. In scalar context returns a comma separated string of identifiers. <p>This value is suitable for initializing the &quot;Accept-Encoding&quot; request header field.</p> </dd> 
<dt>$mess-&gt;decode</dt> 
<dd>This method tries to replace the content of the message with the decoded version and removes the &quot;Content-Encoding&quot; header. Returns TRUE if successful and FALSE if not. <p>If the message does not have a &quot;Content-Encoding&quot; header this method does nothing and returns TRUE.</p> <p>Note that the content of the message is still bytes after this method has been called and you still need to call <b>decoded_content()</b> if you want to process its content as a string.</p> </dd> 
<dt>$mess-&gt;encode( $encoding, ... )</dt> 
<dd>Apply the given encodings to the content of the message. Returns TRUE if successful. The &quot;identity&quot; (non-)encoding is always supported; other currently supported encodings, subject to availability of required additional modules, are &quot;gzip&quot;, &quot;deflate&quot;, &quot;x-bzip2&quot;, &quot;base64&quot; and &quot;br&quot;. <p>A successful call to this function will set the &quot;Content-Encoding&quot; header.</p> <p>Note that &quot;multipart/*&quot; or &quot;message/*&quot; messages can't be encoded and this method will croak if you try.</p> </dd> 
<dt>$mess-&gt;parts</dt> 
 
<dt>$mess-&gt;parts( @parts )</dt> 
 
<dt>$mess-&gt;parts( \@parts )</dt> 
<dd>Messages can be composite, i.e. contain other messages. The composite messages have a content type of &quot;multipart/*&quot; or &quot;message/*&quot;. This method give access to the contained messages. <p>The argumentless form will return a list of &quot;HTTP::Message&quot; objects. If the content type of $msg is not &quot;multipart/*&quot; or &quot;message/*&quot; then this will return the empty list. In scalar context only the first object is returned. The returned message parts should be regarded as read-only (future versions of this library might make it possible to modify the parent by modifying the parts).</p> <p>If the content type of $msg is &quot;message/*&quot; then there will only be one part returned.</p> <p>If the content type is &quot;message/http&quot;, then the return value will be either an &quot;HTTP::Request&quot; or an &quot;HTTP::Response&quot; object.</p> <p>If a @parts argument is given, then the content of the message will be modified. The array reference form is provided so that an empty list can be provided. The @parts array should contain &quot;HTTP::Message&quot; objects. The @parts objects are owned by $mess after this call and should not be modified or made part of other messages.</p> <p>When updating the message with this method and the old content type of $mess is not &quot;multipart/*&quot; or &quot;message/*&quot;, then the content type is set to &quot;multipart/mixed&quot; and all other content headers are cleared.</p> <p>This method will croak if the content type is &quot;message/*&quot; and more than one part is provided.</p> </dd> 
<dt>$mess-&gt;add_part( $part )</dt> 
<dd>This will add a part to a message. The $part argument should be another &quot;HTTP::Message&quot; object. If the previous content type of $mess is not &quot;multipart/*&quot; then the old content (together with all content headers) will be made part #1 and the content type made &quot;multipart/mixed&quot; before the new part is added. The $part object is owned by $mess after this call and should not be modified or made part of other messages. <p>There is no return value.</p> </dd> 
<dt>$mess-&gt;clear</dt> 
<dd>Will clear the headers and set the content to the empty string. There is no return value</dd> 
<dt>$mess-&gt;protocol</dt> 
 
<dt>$mess-&gt;protocol( $proto )</dt> 
<dd>Sets the HTTP protocol used for the message. The <b>protocol()</b> is a string like &quot;HTTP/1.0&quot; or &quot;HTTP/1.1&quot;.</dd> 
<dt>$mess-&gt;clone</dt> 
<dd>Returns a copy of the message object.</dd> 
<dt>$mess-&gt;as_string</dt> 
 
<dt>$mess-&gt;as_string( $eol )</dt> 
<dd>Returns the message formatted as a single string. <p>The optional $eol parameter specifies the line ending sequence to use. The default is &quot;\n&quot;. If no $eol is given then as_string will ensure that the returned string is newline terminated (even when the message content is not). No extra newline is appended if an explicit $eol is passed.</p> </dd> 
<dt>$mess-&gt;dump( %opt )</dt> 
<dd>Returns the message formatted as a string. In void context print the string. <p>This differs from &quot;$mess-&gt;as_string&quot; in that it escapes the bytes of the content so that it's safe to print them and it limits how much content to print. The escapes syntax used is the same as for Perl's double quoted strings. If there is no content the string &quot;(no content)&quot; is shown in its place.</p> <p>Options to influence the output can be passed as key/value pairs. The following options are recognized:</p> </dd>
</dl> <dl> 
<dt>maxlength =&gt; $num</dt> 
<dd>How much of the content to show. The default is 512. Set this to 0 for unlimited. <p>If the content is longer then the string is chopped at the limit and the string &quot;...\n(### more bytes not shown)&quot; appended.</p> </dd> 
<dt>no_content =&gt; $str</dt> 
<dd>Replaces the &quot;(no content)&quot; marker.</dd> 
<dt>prefix =&gt; $str</dt> 
<dd>A string that will be prefixed to each line of the dump.</dd>
</dl> 
<p>All methods unknown to &quot;HTTP::Message&quot; itself are delegated to the &quot;HTTP::Headers&quot; object that is part of every message. This allows convenient access to these methods. Refer to HTTP::Headers for details of these methods:</p>

<pre>    $mess-&gt;header( $field =&gt; $val )
    $mess-&gt;push_header( $field =&gt; $val )
    $mess-&gt;init_header( $field =&gt; $val )
    $mess-&gt;remove_header( $field )
    $mess-&gt;remove_content_headers
    $mess-&gt;header_field_names
    $mess-&gt;scan( \&amp;doit )
    $mess-&gt;date
    $mess-&gt;expires
    $mess-&gt;if_modified_since
    $mess-&gt;if_unmodified_since
    $mess-&gt;last_modified
    $mess-&gt;content_type
    $mess-&gt;content_encoding
    $mess-&gt;content_length
    $mess-&gt;content_language
    $mess-&gt;title
    $mess-&gt;user_agent
    $mess-&gt;server
    $mess-&gt;from
    $mess-&gt;referer
    $mess-&gt;www_authenticate
    $mess-&gt;authorization
    $mess-&gt;proxy_authorization
    $mess-&gt;authorization_basic
    $mess-&gt;proxy_authorization_basic
</pre> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
