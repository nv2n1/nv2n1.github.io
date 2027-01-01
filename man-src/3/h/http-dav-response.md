---
title: "HTTP::DAV::Response(3)"
name: "http-dav-response"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-dav-response/"
description: "HTTP::DAV::Response – represents a WebDAV HTTP Response (ala HTTP::Response)"
---

<p>HTTP::DAV::Response – represents a WebDAV HTTP Response (ala HTTP::Response)</p> <h2>SYNOPSIS</h2>
<pre><code>require HTTP::DAV::Response;</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::DAV::Response class encapsulates HTTP style responses. A response consists of a response line, some headers, and (potentially empty) content.</p>
<p>HTTP::DAV::Response is a subclass of &quot;HTTP::Response&quot; and therefore inherits its methods. (HTTP::Response in turn inherits it's methods from &quot;HTTP::Message&quot;).</p>
<p>Therefore, this class actually inherits a rich library of functions. You are more likely wanting to read the &quot;HTTP::Response&quot; class as opposed to this class.</p>
<p>Instances of this class are usually created by a &quot;HTTP::DAV::Resource&quot; object after it has performed some request (such as get, lock, delete, etc). You use the object to analyse the success or otherwise of the request.</p>
<p>HTTP::DAV::Response was created to handle two extra functions that normal HTTP Responses don't require:</p>

<pre> - WebDAV responses have 6 extra error codes: 102, 207, 422, 423, 424 and 507. Older versions of the LWP's C&lt;HTTP::Status&gt; class did not have these extra codes. These were added.
 - WebDAV responses can actually contain more than one response (and often DO contain more than one) in the form of a &quot;Multistatus&quot;. These multistatus responses come in the form of an XML document. HTTP::DAV::Response can accurately parse these XML responses and emulate the normal of the C&lt;HTTP::Response&gt;.
</pre>
<p>HTTP::DAV::Response transparently implements these extra features without the user having to be aware, so you really should be reading the &quot;HTTP::Response&quot; documentation for most of the things you want to do (have I already said that?).</p>
<p>There are only a handful of custom functions that HTTP::DAV::Response returns and those are to handle multistatus requests, messages() and codes().</p>
<p>The six extra status codes that DAV servers can be returned in an HTTP Response are: <br/> 102 =&gt; &quot;Processing. Server has accepted the request, but has not yet completed it&quot;, <br/> 207 =&gt; &quot;Multistatus&quot;, <br/> 422 =&gt; &quot;Unprocessable Entity. Bad client XML sent?&quot;, <br/> 423 =&gt; &quot;Locked. The source or destination resource is locked&quot;, <br/> 424 =&gt; &quot;Failed Dependency&quot;, <br/> 507 =&gt; &quot;Insufficient Storage. The server is unable to store the request&quot;,</p>
<p>See &quot;HTTP::Status&quot; for the rest.</p> <h2>HANDLING A MULTISTATUS</h2>
<p>So, many DAV requests may return a multistatus (&quot;207 multistatus&quot;) instead of, say, &quot;200 OK&quot; or &quot;403 Forbidden&quot;.</p>
<p>The HTTP::DAV::Response object stores each &quot;response&quot; sent back in the multistatus. You access them by array number.</p>
<p>The following code snippet shows what you will normally want to do:</p>
<p>... $response = $resource-&gt;<b>lock()</b>;</p>
<p>if ( $response-&gt;<b>is_multistatus()</b> ) {</p>

<pre>   foreach $num ( 0 .. $response-&gt;response_count() ) {
      ($err_code,$mesg,$url,$desc) = 
         $response-&gt;response_bynum($num);
      print &quot;$mesg ($err_code) for $url\n&quot;;
   }
}
</pre>
<p>Would produce something like this: <br/> Failed Dependency (424) for /test/directory <br/> Locked (423) for /test/directory/file3</p>
<p>This says that we couldn't lock /test/directory because file3 which exists inside is already locked by somebody else.</p> <h2>METHODS</h2>
<dl> 
<dt><b>is_multistatus</b></dt> 
<dd>This function takes no arguments and returns a 1 or a 0. <p>For example: if ($response-&gt;<b>is_multistatus()</b> ) { }</p> <p>If the HTTP reply had &quot;207 Multistatus&quot; in the header then that indicates that there are multiple status messages in the XML content that was returned.</p> <p>In this event, you may be interested in knowing what the individual messages were. To do this you would then use &quot;messages&quot;.</p> </dd> 
<dt><b>response_count</b></dt> 
<dd>Takes no arguments and returns &quot;the number of error responses -1&quot; that we got. Why -1? Because usually you will want to use this like an array operator: <p>foreach $num ( 0 .. $response-&gt;<b>response_count()</b> ) { <br/> print $response-&gt;<b>message_bynum()</b>; }</p> </dd> 
<dt><b>response_bynum</b></dt> 
<dd>Takes one argument, the &quot;response number&quot; that you're interested in. And returns an array of details:  <pre>   ($code,$message,$url,$description) = response_bynum(2);
    </pre> <p>where <br/> $code - is the HTTP error code (e.g. 403, 423, etc). <br/> $message - is the associated message for that error code. <br/> $url - is the url that this error applies to (recall that there can be multiple responses within one response and they all relate to one URL) <br/> $description - is server's attempt at an english description of what happened.</p> </dd> 
<dt><b>code_bynum</b></dt> 
<dd>Takes one argument, the &quot;response number&quot; that you're interested in, and returns it's code. E.g:  <pre>  $code = $response-&gt;code_bynum(1);
    </pre> <p>See response_bynum()</p> </dd> 
<dt><b>message_bynum</b></dt> 
<dd>Takes one argument, the &quot;response number&quot; that you're interested in, and returns it's message. E.g:  <pre>  $code = $response-&gt;message_bynum(1);
    </pre> <p>See response_bynum()</p> </dd> 
<dt><b>url_bynum</b></dt> 
<dd>Takes one argument, the &quot;response number&quot; that you're interested in, and returns it's url. E.g:  <pre>  $code = $response-&gt;message_bynum(1);
    </pre> <p>See response_bynum()</p> </dd> 
<dt><b>description_bynum</b></dt> 
<dd>Takes one argument, the &quot;response number&quot; that you're interested in, and returns it's description. E.g:  <pre>  $code = $response-&gt;message_description(1);
    </pre> <p>See response_bynum()</p> </dd> 
<dt><b>messages</b></dt> 
<dd>Takes no arguments and returns all of the messages returned in a multistatus response. If called in a scalar context then all of the messages will be returned joined together by newlines. If called in an array context the messages will be returned as an array. <p>$messages = $response-&gt;<b>messages()</b>; e.g. $messages eq &quot;Forbidden\nLocked&quot;;</p> <p>@messages = $response-&gt;<b>messages()</b>; e.g. @messages eq [&quot;Forbidden&quot;, &quot;Locked&quot;];</p> <p>This routine is a variant on the standard &quot;HTTP::Response&quot; message().</p> </dd>
</dl>
