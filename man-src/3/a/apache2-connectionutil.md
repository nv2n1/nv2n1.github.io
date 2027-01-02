---
title: "Apache2::ConnectionUtil(3)"
name: "apache2-connectionutil"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-connectionutil/"
description: "Apache2::ConnectionUtil – Perl API for Apache connection utils"
---

<p>Apache2::ConnectionUtil – Perl API for Apache connection utils</p> <h2>Synopsis</h2>
<pre><code>   use Apache2::Connection     ();
   use Apache2::ConnectionUtil ();
   use Apache2::RequestRec     ();
   # grab the connection object;
   my $c = $r-&gt;connection;
   # share perl objects like $r-&gt;pnotes
   $old_val = $c-&gt;pnotes($key =&gt; $value);</code></pre><h2>Description</h2>
<p>&quot;Apache2::ConnectionUtil&quot; provides the Apache connection record object utilities API.</p> <h2>API</h2>
<p>&quot;Apache2::ConnectionUtil&quot; provides the following functions and/or methods:</p> <h3>&quot;pnotes&quot;</h3>
<p>Share Perl variables between requests over the lifetime of the connection.</p>

<pre>   $old_val  = $c-&gt;pnotes($key =&gt; $val);
   $val      = $c-&gt;pnotes($key);
   $hash_ref = $c-&gt;pnotes();
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>opt arg1: $key ( string )</dt> 
<dd>A key value</dd> 
<dt>opt arg2: $val ( SCALAR )</dt> 
<dd>Any scalar value (e.g. a reference to an array)</dd> 
<dt>ret: (3 different possible values)</dt> 
<dd>if both, $key and $val are passed the previous value for $key is returned if such existed, otherwise undef is returned. <p>if only $key is passed, the current value for the given key is returned.</p> <p>if no arguments are passed, a hash reference is returned, which can then be directly accessed without going through the pnotes() interface.</p> </dd> 
<dt>since: 2.0.3</dt> 

</dl>
<p>See (&quot;Apache2::RequestUtil::pnotes&quot;) for the details of the &quot;pnotes&quot; method usage. The usage is identical except for a few differences. First is the use of $c instead of $r as the invocant. The second is that the the data persists for the lifetime of the connection instead of the lifetime of the request. If the connection is lost, so is the data stored in &quot;pnotes&quot;.</p> <h2>See Also</h2>
<p>Apache2::Connection.</p>
<p>Apache2::RequestUtil::pnotes.</p>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
