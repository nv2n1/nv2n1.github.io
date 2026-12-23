---
title: "LWP::Protocol(3)"
name: "lwp-protocol"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol/"
description: "LWP::Protocol – Base class for LWP protocols"
---

<p>LWP::Protocol – Base class for LWP protocols</p> <h2>SYNOPSIS</h2>
<pre><code> package LWP::Protocol::foo;
 use parent qw(LWP::Protocol);</code></pre><h2>DESCRIPTION</h2>
<p>This class is used as the base class for all protocol implementations supported by the LWP library.</p>
<p>When creating an instance of this class using LWP::Protocol::create($url), and you get an initialized subclass appropriate for that access method. In other words, the &quot;create&quot; in LWP::Protocol function calls the constructor for one of its subclasses.</p>
<p>All derived &quot;LWP::Protocol&quot; classes need to override the request() method which is used to service a request. The overridden method can make use of the collect() method to collect together chunks of data as it is received.</p> <h2>METHODS</h2>
<p>The following methods and functions are provided:</p> <h3>new</h3>
<pre>    my $prot = LWP::Protocol-&gt;new();
</pre>
<p>The LWP::Protocol constructor is inherited by subclasses. As this is a virtual base class this method should <b>not</b> be called directly.</p> <h3>create</h3>
<pre>    my $prot = LWP::Protocol::create($scheme)
</pre>
<p>Create an object of the class implementing the protocol to handle the given scheme. This is a function, not a method. It is more an object factory than a constructor. This is the function user agents should use to access protocols.</p> <h3>implementor</h3>
<pre>    my $class = LWP::Protocol::implementor($scheme, [$class])
</pre>
<p>Get and/or set implementor class for a scheme. Returns '' if the specified scheme is not supported.</p> <h3>request</h3>
<pre>    $response = $protocol-&gt;request($request, $proxy, undef);
    $response = $protocol-&gt;request($request, $proxy, '/tmp/sss');
    $response = $protocol-&gt;request($request, $proxy, \&amp;callback, 1024);
    $response = $protocol-&gt;request($request, $proxy, $fh);
</pre>
<p>Dispatches a request over the protocol, and returns a response object. This method needs to be overridden in subclasses. Refer to LWP::UserAgent for description of the arguments.</p> <h3>collect</h3>
<pre>    my $res = $prot-&gt;collect(undef, $response, $collector); # stored in $response
    my $res = $prot-&gt;collect($filename, $response, $collector);
    my $res = $prot-&gt;collect(sub { ... }, $response, $collector);
</pre>
<p>Collect the content of a request, and process it appropriately into a scalar, file, or by calling a callback. If the first parameter is undefined, then the content is stored within the $response. If it's a simple scalar, then it's interpreted as a file name and the content is written to this file. If it's a code reference, then content is passed to this routine. If it is a filehandle, or similar, such as a File::Temp object, content will be written to it.</p>
<p>The collector is a routine that will be called and which is responsible for returning pieces (as ref to scalar) of the content to process. The $collector signals &quot;EOF&quot; by returning a reference to an empty string.</p>
<p>The return value is the HTTP::Response object reference.</p>
<p><b>Note:</b> We will only use the callback or file argument if &quot;$response-&gt;is_success()&quot;. This avoids sending content data for redirects and authentication responses to the callback which would be confusing.</p> <h3>collect_once</h3>
<pre>    $prot-&gt;collect_once($arg, $response, $content)
</pre>
<p>Can be called when the whole response content is available as content. This will invoke &quot;collect&quot; in LWP::Protocol with a collector callback that returns a reference to $content the first time and an empty string the next.</p> <h2>SEE ALSO</h2>
<p>Inspect the <i>LWP/Protocol/file.pm</i> and <i>LWP/Protocol/http.pm</i> files for examples of usage.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1995-2001 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
