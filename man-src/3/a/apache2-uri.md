---
title: "Apache2::URI(3)"
name: "apache2-uri"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-uri/"
description: "Apache2::URI – Perl API for manipulating URIs"
---

<p>Apache2::URI – Perl API for manipulating URIs</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::URI ();
  
  $hostport = $r-&gt;construct_server();
  $hostport = $r-&gt;construct_server($hostname);
  $hostport = $r-&gt;construct_server($hostname, $port);
  $hostport = $r-&gt;construct_server($hostname, $port, $pool);
  
  $url = $r-&gt;construct_url();
  $url = $r-&gt;construct_url($rel_uri);
  $url = $r-&gt;construct_url($rel_uri, $pool);
  
  $parsed_uri = $r-&gt;parse_uri($uri);
  
  $parsed_uri = $r-&gt;parsed_uri();
  
  $url = join '%20', qw(one two three);
  Apache2::URI::unescape_url($url);</code></pre><h2>Description</h2>
<p>While &quot;APR::URI&quot; provides a generic API to dissect, adjust and put together any given URI string, &quot;Apache2::URI&quot; provides an API specific to Apache, by taking the information directly from the $r object. Therefore when manipulating the URI of the current HTTP request usually methods from both classes are used.</p> <h2>API</h2>
<p>&quot;Apache2::URI&quot; provides the following functions and methods:</p> <h3>&quot;construct_server&quot;</h3>
<p>Construct a string made of hostname and port</p>

<pre>  $hostport = $r-&gt;construct_server();
  $hostport = $r-&gt;construct_server($hostname);
  $hostport = $r-&gt;construct_server($hostname, $port);
  $hostport = $r-&gt;construct_server($hostname, $port, $pool);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request object</dd> 
<dt>opt arg1: $hostname ( string )</dt> 
<dd>The hostname of the server. <p>If that argument is not passed, &quot;$r-&gt;get_server_name&quot; is used.</p> </dd> 
<dt>opt arg2: $port ( string )</dt> 
<dd>The port the server is running on. <p>If that argument is not passed, &quot;$r-&gt;get_server_port&quot; is used.</p> </dd> 
<dt>opt arg3: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to allocate the string from. <p>If that argument is not passed, &quot;$r-&gt;pool&quot; is used.</p> </dd> 
<dt>ret: $hostport ( string )</dt> 
<dd>The server's hostport string</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<ul> <li>Assuming that:  <pre>  $r-&gt;get_server_name == &quot;localhost&quot;;
  $r-&gt;get_server_port == 8001;
    </pre> <p>The code:</p>  <pre>  $hostport = $r-&gt;construct_server();
    </pre> <p>returns a string:</p>  <pre>  localhost:8001
    </pre> </li> <li>The following code sets the values explicitly:  <pre>  $hostport = $r-&gt;construct_server(&quot;my.example.com&quot;, 8888);
    </pre> <p>and it returns a string:</p>  <pre>  my.example.com:8888
    </pre> </li>
</ul> <h3>&quot;construct_url&quot;</h3>
<p>Build a fully qualified URL from the uri and information in the request rec:</p>

<pre>  $url = $r-&gt;construct_url();
  $url = $r-&gt;construct_url($rel_uri);
  $url = $r-&gt;construct_url($rel_uri, $pool);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request object</dd> 
<dt>opt arg1: $rel_uri ( string )</dt> 
<dd>The path to the requested file (it may include a concatenation of <i>path</i>, <i>query</i> and <i>fragment</i> components). <p>If that argument is not passed, &quot;$r-&gt;uri&quot; is used.</p> </dd> 
<dt>opt arg2: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to allocate the URL from <p>If that argument is not passed, &quot;$r-&gt;pool&quot; is used.</p> </dd> 
<dt>ret: $url ( string )</dt> 
<dd>A fully qualified URL</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<ul> <li>Assuming that the request was  <pre>  http://localhost.localdomain:8529/test?args
    </pre> <p>The code:</p>  <pre>  my $url = $r-&gt;construct_url;
    </pre> <p>returns the string:</p>  <pre>  http://localhost.localdomain:8529/test
    </pre> <p>notice that the query (args) component is not in the string. You need to append it manually if it's needed.</p> </li> <li>Assuming that the request was  <pre>  http://localhost.localdomain:8529/test?args
    </pre> <p>The code:</p>  <pre>  my $rel_uri = &quot;/foo/bar?tar&quot;;
  my $url = $r-&gt;construct_url($rel_uri);
    </pre> <p>returns the string:</p>  <pre>  http://localhost.localdomain:8529/foo/bar?tar
    </pre> </li>
</ul> <h3>&quot;parse_uri&quot;</h3>
<p>Break apart URI (affecting the current request's uri components)</p>

<pre>  $r-&gt;parse_uri($uri);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request object</dd> 
<dt>arg1: $uri ( string )</dt> 
<dd>The uri to break apart</dd> 
<dt>ret: no return value</dt> 
 
<dt>warning:</dt> 
<dd>This method has several side-effects explained below</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method call has the following side-effects:</p>
<dl> 
<dt>1.</dt> 
<dd>sets &quot;$r-&gt;args&quot; to the rest after '?' if such exists in the passed $uri, otherwise sets it to &quot;undef&quot;.</dd> 
<dt>2.</dt> 
<dd>sets &quot;$r-&gt;uri&quot; to the passed $uri without the &quot;$r-&gt;args&quot; part.</dd> 
<dt>3.</dt> 
<dd>sets &quot;$r-&gt;hostname&quot; (if not set already) using the (&quot;scheme://host:port&quot;) parts of the passed $uri.</dd>
</dl> <h3>&quot;parsed_uri&quot;</h3>
<p>Get the current request's parsed uri object</p>

<pre>  my $uri = $r-&gt;parsed_uri();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request object</dd> 
<dt>ret: $uri ( &quot;APR::URI object&quot; )</dt> 
<dd>The parsed uri</dd> 
<dt>since: 2.0.00</dt> 
<dd>This object is suitable for using with &quot;APR::URI::rpath&quot;</dd>
</dl> <h3>&quot;unescape_url&quot;</h3>
<p>Unescape URLs</p>

<pre>  Apache2::URI::unescape_url($url);
</pre>
<dl> 
<dt>obj: $url ( string )</dt> 
<dd>The URL to unescape</dd> 
<dt>ret: no return value</dt> 
<dd>The argument $url is now unescaped</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>

<pre>  my $url = join '%20', qw(one two three);
  Apache2::URI::unescape_url($url);
</pre>
<p>$url now contains the string:</p>

<pre>  &quot;one two three&quot;;
</pre> <h2>See Also</h2>
<p>&quot;APR::URI&quot;, mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
