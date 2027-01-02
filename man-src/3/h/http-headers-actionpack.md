---
title: "HTTP::Headers::ActionPack(3)"
name: "http-headers-actionpack"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack/"
description: "HTTP::Headers::ActionPack – HTTP Action, Adventure and Excitement"
---

<p>HTTP::Headers::ActionPack – HTTP Action, Adventure and Excitement</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack;
  my $pack       = HTTP::Headers::ActionPack-&gt;new;
  my $media_type = $pack-&gt;create_header( 'Content-Type' =&gt; 'application/xml;charset=UTF-8' );
  my $link       = $pack-&gt;create( 'LinkHeader' =&gt; [ '&lt;/test/tree&gt;', rel =&gt; "up" ] );
  # auto-magic header inflation
  # for multiple types
  $pack-&gt;inflate( $http_headers_instance );
  $pack-&gt;inflate( $http_request_instance );
  $pack-&gt;inflate( $plack_request_instance );</code></pre><h2>DESCRIPTION</h2>
<p>This is a module to handle the inflation and deflation of complex HTTP header types. In many cases header values are simple strings, but in some cases they are complex values with a lot of information encoded in them. The goal of this module is to make the parsing and analysis of these headers as easy as calling &quot;inflate&quot; on a compatible object (see below for a list).</p>
<p>This top-level class is basically a Factory for creating instances of the other classes in this module. It contains a number of convenience methods to help make common cases easy to write.</p> <h2>DEFAULT MAPPINGS</h2>
<p>This class provides a set of default mappings between HTTP headers and the classes which can inflate them. Here is the list of default mappings this class provides.</p>

<pre>  Link                HTTP::Headers::ActionPack::LinkList
  Content-Type        HTTP::Headers::ActionPack::MediaType
  Accept              HTTP::Headers::ActionPack::MediaTypeList
  Accept-Charset      HTTP::Headers::ActionPack::PriorityList
  Accept-Encoding     HTTP::Headers::ActionPack::PriorityList
  Accept-Language     HTTP::Headers::ActionPack::PriorityList
  Date                HTTP::Headers::ActionPack::DateHeader
  Client-Date         HTTP::Headers::ActionPack::DateHeader
  Expires             HTTP::Headers::ActionPack::DateHeader
  Last-Modified       HTTP::Headers::ActionPack::DateHeader
  If-Unmodified-Since HTTP::Headers::ActionPack::DateHeader
  If-Modified-Since   HTTP::Headers::ActionPack::DateHeader
  WWW-Authenticate    HTTP::Headers::ActionPack::WWWAuthenticate
  Authentication-Info HTTP::Headers::ActionPack::AuthenticationInfo
  Authorization       HTTP::Headers::ActionPack::Authorization
</pre>
<p>NOTE: The 'Client-Date' header is often added by LWP on HTTP::Response objects.</p> <h2>METHODS</h2>
<dl> 
<dt>new( ?%mappings )</dt> 
<dd>The constructor takes an option hash of header-name to class mappings to add too (or override) the default mappings (see above for details). Each class is expected to have a &quot;new_from_string&quot; method which can parse the string representation of the given header and return an object.</dd> 
<dt>&quot;mapping&quot;</dt> 
<dd>This returns the set of mappings in this instance.</dd> 
<dt>&quot;classes&quot;</dt> 
<dd>This returns the list of supported classes, which is by default the list of classes included in this modules, but it also will grab any additionally classes that were specified in the %mappings parameter to &quot;new&quot; (see above).</dd> 
<dt>&quot;get_content_negotiator&quot;</dt> 
<dd>Returns an instance of HTTP::Headers::ActionPack::ContentNegotiation.</dd> 
<dt>&quot;create( $class_name, $args )&quot;</dt> 
<dd>This method, given a $class_name and $args, will inflate the value using the class found in the &quot;classes&quot; list. If $args is a string it will call &quot;new_from_string&quot; on the $class_name, but if $args is an ARRAY ref, it will dereference the ARRAY and pass it to &quot;new&quot;.</dd> 
<dt>&quot;create_header( $header_name, $header_value )&quot;</dt> 
<dd>This method, given a $header_name and a $header_value will inflate the value using the class found in the mappings. If $header_value is a string it will call &quot;new_from_string&quot; on the class mapped to the $header_name, but if $header_value is an ARRAY ref, it will dereference the ARRAY and pass it to &quot;new&quot;.</dd> 
<dt>inflate( $http_headers )</dt> 
 
<dt>inflate( $http_request )</dt> 
 
<dt>inflate( $plack_request )</dt> 
 
<dt>inflate( $web_request )</dt> 
<dd>Given either a HTTP::Headers instance, a HTTP::Request instance, a Plack::Request instance, or a Web::Request instance, this method will inflate all the relevant headers and store the object in the same instance. <p>In theory this should not negatively affect anything since all the header objects overload the stringification operator, and most often the headers are treated as strings. However, this is not for certain and care should be taken.</p> </dd>
</dl> <h2>CAVEATS</h2> <h3>Plack Compatibility</h3>
<p>We have a test in the suite that checks to make sure that any inflated header objects will pass between HTTP::Request and HTTP::Response objects as well as Plack::Request and Plack::Response objects.</p>
<p>A simple survey of most of the Plack::Handler subclasses shows that most of them will end up properly stringifying these header objects before sending them out. The notable exceptions were the Apache handlers.</p>
<p>At the time of this writing, the solution for this would be for you to either stringify these objects prior to returning your Plack::Response, or to write a simple middleware component that would do that for you. In future versions we might provide just such a middleware (it would likely inflate the header objects on the request side as well).</p> <h3>Stringification</h3>
<p>As mentioned above, all the header objects overload the stringification operator, so normal usage of them should just do what you would expect (stringify in a sensible way). However this is not certain and so care should be taken when passing object headers onto another library that is expecting strings.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
