---
title: "HTTP::Body(3)"
name: "http-body"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-body/"
description: "HTTP::Body – HTTP Body Parser"
---

<p>HTTP::Body – HTTP Body Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Body;
    
    sub handler : method {
        my ( $class, $r ) = @_;
        my $content_type   = $r-&gt;headers_in-&gt;get('Content-Type');
        my $content_length = $r-&gt;headers_in-&gt;get('Content-Length');
        
        my $body   = HTTP::Body-&gt;new( $content_type, $content_length );
        my $length = $content_length;
        while ( $length ) {
            $r-&gt;read( my $buffer, ( $length &lt; 8192 ) ? $length : 8192 );
            $length -= length($buffer);
            
            $body-&gt;add($buffer);
        }
        
        my $uploads     = $body-&gt;upload;     # hashref
        my $params      = $body-&gt;param;      # hashref
        my $param_order = $body-&gt;param_order # arrayref
        my $body        = $body-&gt;body;       # IO::Handle
    }</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Body parses chunks of HTTP POST data and supports application/octet-stream, application/json, application/x-www-form-urlencoded, and multipart/form-data.</p>
<p>Chunked bodies are supported by not passing a length value to <b>new()</b>.</p>
<p>It is currently used by Catalyst, Dancer, Maypole, Web::Simple and Jedi.</p> <h2>NOTES</h2>
<p>When parsing multipart bodies, temporary files are created to store any uploaded files. You must delete these temporary files yourself after processing them, or set $body-&gt;<b>cleanup</b>(1) to automatically delete them at DESTROY-time.</p>
<p>With version 1.23, we have changed the basic behavior of how temporary files are prepared for uploads. The extension of the file is no longer transferred to the temporary file, the extension will always be &quot;.upload&quot;. We have also introduced variables that make it possible to set the behavior as required.</p>
<dl> 
<dt>$HTTP::Body::MultiPart::file_temp_suffix</dt> 
<dd>This is the extension that is given to all multipart files. The default setting here is &quot;.upload&quot;. If you want the old behavior from before version 1.23, simply undefine the value here.</dd> 
<dt>$HTTP::Body::MultiPart::basename_regexp</dt> 
<dd>This is the regexp used to determine out the file extension. This is of course no longer necessary, unless you undefine &quot;HTTP::Body::MultiPart::file_temp_suffix&quot;.</dd> 
<dt>$HTTP::Body::MultiPart::file_temp_template</dt> 
<dd>This gets passed through to the File::Temp TEMPLATE parameter. There is no special default in our module.</dd> 
<dt>%HTTP::Body::MultiPart::file_temp_parameters</dt> 
<dd>In this hash you can add up custom settings for the File::Temp invokation. Those override every other setting.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Takes content type and content length as parameters, returns a HTTP::Body object.</dd> 
<dt>add</dt> 
<dd>Add string to internal buffer. Will call spin unless done. returns length before adding self.</dd> 
<dt>body</dt> 
<dd>accessor for the body.</dd> 
<dt>chunked</dt> 
<dd>Returns 1 if the request is chunked.</dd> 
<dt>cleanup</dt> 
<dd>Set to 1 to enable automatic deletion of temporary files at DESTROY-time.</dd> 
<dt>content_length</dt> 
<dd>Returns the content-length for the body data if known. Returns -1 if the request is chunked.</dd> 
<dt>content_type</dt> 
<dd>Returns the content-type of the body data.</dd> 
<dt>init</dt> 
<dd>return self.</dd> 
<dt>length</dt> 
<dd>Returns the total length of data we expect to read if known. In the case of a chunked request, returns the amount of data read so far.</dd> 
<dt>trailing_headers</dt> 
<dd>If a chunked request body had trailing headers, trailing_headers will return an HTTP::Headers object populated with those headers.</dd> 
<dt>spin</dt> 
<dd>Abstract method to spin the io handle.</dd> 
<dt>state</dt> 
<dd>Returns the current state of the parser.</dd> 
<dt>param</dt> 
<dd>Get/set body parameters.</dd> 
<dt>upload</dt> 
<dd>Get/set file uploads.</dd> 
<dt>part_data</dt> 
<dd>Just like 'param' but gives you a hash of the full data associated with the part in a multipart type POST/PUT. Example:  <pre>    {
      data =&gt; &quot;test&quot;,
      done =&gt; 1,
      headers =&gt; {
        &quot;Content-Disposition&quot; =&gt; &quot;form-data; name=\&quot;arg2\&quot;&quot;,
        &quot;Content-Type&quot; =&gt; &quot;text/plain&quot;
      },
      name =&gt; &quot;arg2&quot;,
      size =&gt; 4
    }
    </pre> </dd> 
<dt>tmpdir</dt> 
<dd>Specify a different path for temporary files. Defaults to the system temporary path.</dd> 
<dt>param_order</dt> 
<dd>Returns the array ref of the param keys in the order how they appeared on the body</dd>
</dl> <h2>SUPPORT</h2>
<p>Since its original creation this module has been taken over by the Catalyst development team. If you need general support using this module:</p>
<p>IRC:</p>

<pre>    Join #catalyst on irc.perl.org.
</pre>
<p>Mailing Lists:</p>

<pre>    http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst
</pre>
<p>If you want to contribute patches, these will be your primary contact points:</p>
<p>IRC:</p>

<pre>    Join #catalyst-dev on irc.perl.org.
</pre>
<p>Mailing Lists:</p>

<pre>    http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst-dev
</pre> <h2>AUTHOR</h2>
<p>Christian Hansen, &quot;chansen@cpan.org&quot;</p>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;</p>
<p>Andy Grundman, &quot;andy@hybridized.org&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Simon Elliott &quot;cpan@papercreatures.com&quot;</p>
<p>Kent Fredric &quot;kentnl@cpan.org&quot;</p>
<p>Christian Walde &quot;walde.christian@gmail.com&quot;</p>
<p>Torsten Raudssus &quot;torsten@raudssus.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
