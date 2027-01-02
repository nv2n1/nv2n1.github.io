---
title: "APR::URI(3)"
name: "apr-uri"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-uri/"
description: "APR::URI – Perl API for URI manipulations"
---

<p>APR::URI – Perl API for URI manipulations</p> <h2>Synopsis</h2>
<pre><code>  use APR::URI ();
  
  my $url = 'http://user:pass@example.com:80/foo?bar#item5';
  
  # parse and break the url into components
  my $parsed = APR::URI-&gt;parse($r-&gt;pool, $url);
  print $parsed-&gt;scheme;
  print $parsed-&gt;user;
  print $parsed-&gt;password;
  print $parsed-&gt;hostname;
  print $parsed-&gt;port;
  print $parsed-&gt;path;
  print $parsed-&gt;rpath;
  print $parsed-&gt;query;
  print $parsed-&gt;fragment;
  
  # reconstruct the url, after changing some components and completely
  # removing other
  $parsed-&gt;scheme($new_scheme);
  $parsed-&gt;user(undef);
  $parsed-&gt;password(undef);
  $parsed-&gt;hostname($new_hostname);
  $parsed-&gt;port($new_port);
  $parsed-&gt;path($new_path);
  $parsed-&gt;query(undef);
  $parsed-&gt;fragment(undef);
  print $parsed-&gt;unparse;
  
  # get the password field too (by default it's not revealed)
  use APR::Const -compile =&gt; qw(URI_UNP_REVEALPASSWORD);
  print $parsed-&gt;unparse(APR::Const::URI_UNP_REVEALPASSWORD);
  
  # what the default port for the ftp protocol?
  my $ftp_port = APR::URI::port_of_scheme("ftp");</code></pre><h2>Description</h2>
<p>&quot;APR::URI&quot; allows you to parse URI strings, manipulate each of the URI elements and deparse them back into URIs.</p>
<p>All &quot;APR::URI&quot; object accessors accept a string or an &quot;undef&quot; value as an argument. Same goes for return value. It's important to distinguish between an empty string and &quot;undef&quot;. For example let's say your code was:</p>

<pre>  my $uri = 'http://example.com/foo?bar#item5';
  my $parsed = APR::URI-&gt;parse($r-&gt;pool, $uri);
</pre>
<p>Now you no longer want to the query and fragment components in the final url. If you do:</p>

<pre>  $parsed-&gt;fragment('');
  $parsed-&gt;query('');
</pre>
<p>followed by:</p>

<pre>  my $new_uri = parsed-&gt;unparse;
</pre>
<p>the resulting URI will be:</p>

<pre>  http://example.com/foo?#
</pre>
<p>which is probably not something that you've expected. In order to get rid of the separators, you must completely unset the fields you don't want to see. So, if you do:</p>

<pre>  $parsed-&gt;fragment(undef);
  $parsed-&gt;query(undef);
</pre>
<p>followed by:</p>

<pre>  my $new_uri = parsed-&gt;unparse;
</pre>
<p>the resulting URI will be:</p>

<pre>   http://example.com/foo
</pre>
<p>As mentioned earlier the same goes for return values, so continuing this example:</p>

<pre>  my $new_fragment = $parsed-&gt;fragment();
  my $new_query    = $parsed-&gt;query();
</pre>
<p>Both values now contain &quot;undef&quot;, therefore you must be careful when using the return values, when you use them, as you may get warnings.</p>
<p>Also make sure you read through &quot;the unparse() section&quot; as various optional flags affect how the deparsed URI is rendered.</p> <h2>API</h2>
<p>&quot;APR::URI&quot; provides the following functions and/or methods:</p> <h3>&quot;fragment&quot;</h3>
<p>Get/set trailing &quot;#fragment&quot; string</p>

<pre>  $oldval = $parsed-&gt;fragment($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;hostinfo&quot;</h3>
<p>Get/set combined &quot;[user[:password]@]host[:port]&quot;</p>

<pre>  $oldval = $parsed-&gt;hostinfo($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The &quot;hostinfo&quot; value is set automatically when parse() is called.</p>
<p>It's not updated if any of the individual fields is modified.</p>
<p>It's not used when unparse() is called.</p> <h3>&quot;hostname&quot;</h3>
<p>Get/set hostname</p>

<pre>  $oldval = $parsed-&gt;hostname($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;password&quot;</h3>
<p>Get/set password (as in http://user:password@host:port/)</p>

<pre>  $oldval = $parsed-&gt;password($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;parse&quot;</h3>
<p>Parse the URI string into URI components</p>

<pre>  $parsed = APR::URI-&gt;parse($pool, $uri);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object or class&quot; )</dt> 
 
<dt>arg1: $pool ( string ) ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>arg2: $uri ( string )</dt> 
<dd>The URI to parse</dd> 
<dt>ret: $parsed ( &quot;APR::URI object or class&quot; )</dt> 
<dd>The parsed URI object</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>After parsing, if a component existed but was an empty string (e.g. empty query <i>http://hostname/path?</i>) -- the corresponding accessor will return an empty string. If a component didn't exist (e.g. no query part <i>http://hostname/path</i>) -- the corresponding accessor will return &quot;undef&quot;.</p> <h3>&quot;path&quot;</h3>
<p>Get/set the request path</p>

<pre>  $oldval = $parsed-&gt;path($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
<dd>&quot;/&quot; if only &quot;scheme://host&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;rpath&quot;</h3>
<p>Gets the &quot;path&quot; minus the &quot;path_info&quot;</p>

<pre>  $rpath =  $parsed-&gt;rpath();
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
<dd>The path minus the <i>path_info</i></dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;port&quot;</h3>
<p>Get/set port number</p>

<pre>  $oldval = $parsed-&gt;port($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( number or string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
<dd>If the port component didn't appear in the parsed URI, APR internally calls port_of_scheme() to find out the port number for the given scheme().</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;port_of_scheme&quot;</h3>
<p>Return the default port for a given scheme. The recognized schemes are http, ftp, https, gopher, wais, nntp, snews and prospero.</p>

<pre>  $port = APR::URI::port_of_scheme($scheme);
</pre>
<dl> 
<dt>obj: $scheme ( string )</dt> 
<dd>The scheme string</dd> 
<dt>ret: $port (integer)</dt> 
<dd>The default port for this scheme</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;query&quot;</h3>
<p>Get/set the query string (the part starting after '?' and all the way till the end or the '#fragment' part if the latter exists).</p>

<pre>  $oldval = $parsed-&gt;query($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;scheme&quot;</h3>
<p>Get/set the protocol scheme (&quot;http&quot;, &quot;ftp&quot;, ...)</p>

<pre>  $oldval = $parsed-&gt;scheme($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;user&quot;</h3>
<p>Get/set user name (as in http://user:password@host:port/)</p>

<pre>  $oldval = $parsed-&gt;user($newval);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $newval ( string or undef )</dt> 
 
<dt>ret: $oldval ( string or undef )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;unparse&quot;</h3>
<p>Unparse the URI components back into a URI string</p>

<pre>  $new_uri = $parsed-&gt;unparse();
  $new_uri = $parsed-&gt;unparse($flags);
</pre>
<dl> 
<dt>obj: $parsed ( &quot;APR::URI object&quot; )</dt> 
 
<dt>opt arg1: $flags ( the APR::Const :uri constants )</dt> 
<dd>By default the constant &quot;APR::Const::URI_UNP_OMITPASSWORD&quot; is passed. <p>If you need to pass more than one flag use unary &quot;|&quot;, e.g.:</p>  <pre>  $flags = APR::Const::URI_UNP_OMITUSER|APR::Const::URI_UNP_OMITPASSWORD;
    </pre> <p>The valid &quot;flags&quot; constants are listed next</p> </dd> 
<dt>ret: $new_uri ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Valid &quot;flags&quot; constants:</p>
<p>To import all URI constants you could do:</p>

<pre>  use APR::Const -compile =&gt; qw(:uri);
</pre>
<p>but there is a significant amount of them, most irrelevant to this method. Therefore you probably don't want to do that. Instead specify explicitly the ones that you need. All the relevant to this method constants start with &quot;APR::URI_UNP_&quot;.</p>
<p>And the available constants are:</p>
<dl> 
<dt>&quot;APR::Const::URI_UNP_OMITSITEPART&quot;</dt> 
<dd>Don't show &quot;scheme&quot;, &quot;user&quot;, &quot;password&quot;, &quot;hostname&quot; and &quot;port&quot; components (i.e. if you want only the relative URI)</dd> 
<dt>&quot;APR::Const::URI_UNP_OMITUSER&quot;</dt> 
<dd>Hide the &quot;user&quot; component</dd> 
<dt>&quot;APR::Const::URI_UNP_OMITPASSWORD&quot;</dt> 
<dd>Hide the &quot;password&quot; component (the default)</dd> 
<dt>&quot;APR::Const::URI_UNP_REVEALPASSWORD&quot;</dt> 
<dd>Reveal the &quot;password&quot; component</dd> 
<dt>&quot;APR::Const::URI_UNP_OMITPATHINFO&quot;</dt> 
<dd>Don't show &quot;path&quot;, &quot;query&quot; and &quot;fragment&quot; components</dd> 
<dt>&quot;APR::Const::URI_UNP_OMITQUERY&quot;</dt> 
<dd>Don't show &quot;query&quot; and &quot;fragment&quot; components</dd>
</dl>
<p>Notice that some flags overlap.</p>
<p>If the optional $flags argument is passed and contains no &quot;APR::Const::URI_UNP_OMITPASSWORD&quot; and no &quot;APR::Const::URI_UNP_REVEALPASSWORD&quot; -- the &quot;password&quot; part will be rendered as a literal &quot;XXXXXXXX&quot; string.</p>
<p>If the &quot;port&quot; number matches the port_of_scheme(), the unparsed URI won't include it and there is no flag to force that &quot;port&quot; to appear. If the &quot;port&quot; number is non-standard it will show up in the unparsed string.</p>
<p>Examples:</p>
<p>Starting with the parsed URL:</p>

<pre>  use APR::URI ();
  my $url = 'http://user:pass@example.com:80/foo?bar#item5';
  my $parsed = APR::URI-&gt;parse($r-&gt;pool, $url);
</pre>
<p>deparse it back including and excluding parts, using different values for the optional &quot;flags&quot; argument:</p>
<ul> <li>Show all but the &quot;password&quot; fields:  <pre>  print $parsed-&gt;unparse;
    </pre> <p>Prints:</p>  <pre>  http://user@example.com/foo?bar#item5
    </pre> <p>Notice that the &quot;port&quot; field is gone too, since it was a default &quot;port&quot; for &quot;scheme&quot; &quot;http://&quot;.</p> </li> <li>Include the &quot;password&quot; field (by default it's not revealed)  <pre>  use APR::Const -compile =&gt; qw(URI_UNP_REVEALPASSWORD);
  print $parsed-&gt;unparse(APR::Const::URI_UNP_REVEALPASSWORD);
    </pre> <p>Prints:</p>  <pre>  http://user:pass@example.com/foo?bar#item5
    </pre> </li> <li>Show all fields but the last three, &quot;path&quot;, &quot;query&quot; and &quot;fragment&quot;:  <pre>  use APR::Const -compile =&gt; qw(URI_UNP_REVEALPASSWORD
                                APR::Const::URI_UNP_OMITPATHINFO);
  print $parsed-&gt;unparse(
      APR::Const::URI_UNP_REVEALPASSWORD|URI_UNP_OMITPATHINFO);
    </pre> <p>Prints:</p>  <pre>  http://user:pass@example.com
    </pre> </li>
</ul> <h2>See Also</h2>
<p>&quot;Apache2::URI&quot;, mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
