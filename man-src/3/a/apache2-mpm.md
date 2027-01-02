---
title: "Apache2::MPM(3)"
name: "apache2-mpm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-mpm/"
description: "Apache2::MPM – Perl API for accessing Apache MPM information"
---

<p>Apache2::MPM – Perl API for accessing Apache MPM information</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::MPM ();
  
  # check whether Apache MPM is threaded
  if (Apache2::MPM-&gt;is_threaded) { do_something() }
  
  # which mpm is used
  my $mpm = lc Apache2::MPM-&gt;show;
  
  # query mpm properties
  use Apache2::Const -compile =&gt; qw(:mpmq);
  if (Apache2::MPM-&gt;query(Apache2::Const::MPMQ_STATIC)) { ... }</code></pre><h2>Description</h2>
<p>&quot;Apache2::MPM&quot; provides the Perl API for accessing Apache MPM information.</p> <h2>API</h2>
<p>&quot;Apache2::MPM&quot; provides the following functions and/or methods:</p> <h3>&quot;query&quot;</h3>
<p>Query various attributes of the MPM</p>

<pre>  my $query = Apache2::MPM-&gt;query($const);
</pre>
<dl> 
<dt>obj: $class ( &quot;Apache2::MPM class&quot; )</dt> 
<dd>the class name</dd> 
<dt>arg1: $const ( &quot;Apache2::Const :mpmq group constant&quot; )</dt> 
<dd>The MPM attribute to query.</dd> 
<dt>ret: $query ( boolean )</dt> 
<dd>the result of the query</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example to test whether the mpm is static:</p>

<pre>  use Apache2::Const -compile =&gt; qw(MPMQ_STATIC);
  if (Apache2::MPM-&gt;query(Apache2::Const::MPMQ_STATIC)) { ... }
</pre> <h3>&quot;is_threaded&quot;</h3>
<p>Check whether the running Apache MPM is threaded.</p>

<pre>  my $is_threaded = Apache2::MPM-&gt;is_threaded;
</pre>
<dl> 
<dt>obj: $class ( &quot;Apache2::MPM class&quot; )</dt> 
<dd>the class name</dd> 
<dt>ret: $is_threaded ( boolean )</dt> 
<dd>threaded or not</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Note that this functionality is just a shortcut for:</p>

<pre>  use Apache2::Const -compile =&gt; qw(MPMQ_IS_THREADED);
  my $is_threaded = Apache2::MPM-&gt;query(Apache2::Const::MPMQ_IS_THREADED);
</pre> <h3>&quot;show&quot;</h3>
<p>What mpm is used</p>

<pre>  my $mpm = Apache2::MPM-&gt;show();
</pre>
<dl> 
<dt>obj: $class ( &quot;Apache2::MPM class&quot; )</dt> 
<dd>the class name</dd> 
<dt>ret: $mpm ( string )</dt> 
<dd>the name of the MPM. e.g., &quot;Prefork&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
