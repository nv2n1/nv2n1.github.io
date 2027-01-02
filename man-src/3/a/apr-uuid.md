---
title: "APR::UUID(3)"
name: "apr-uuid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-uuid/"
description: "APR::UUID – Perl API for manipulating APR UUIDs"
---

<p>APR::UUID – Perl API for manipulating APR UUIDs</p> <h2>Synopsis</h2>
<pre><code>  use APR::UUID ();
  
  # get a random UUID and format it as a string
  my $uuid = APR::UUID-&gt;new-&gt;format;
  # $uuid = e.g. 'd48889bb-d11d-b211-8567-ec81968c93c6';
  
  # same as the object returned by APR::UUID-&gt;new
  my $uuid_parsed = APR::UUID-&gt;parse($uuid);</code></pre><h2>Description</h2>
<p>&quot;APR::UUID&quot; is used to get and manipulate random UUIDs.</p>
<p>It allows you to &quot;create&quot; random UUIDs, which when &quot;formatted&quot; returns a string like:</p>

<pre>  'd48889bb-d11d-b211-8567-ec81968c93c6';
</pre>
<p>which can be parsed back into the &quot;APR::UUID&quot; object with parse().</p> <h2>API</h2>
<p>&quot;APR::UUID&quot; provides the following functions and/or methods:</p> <h3>&quot;format&quot;</h3>
<p>Convert an &quot;APR::UUID object&quot; object into a string presentation:</p>

<pre>  my $uuid_str = $uuid-&gt;format;
</pre>
<dl> 
<dt>obj: $uuid ( &quot;APR::UUID object&quot; )</dt> 
 
<dt>ret: $uuid_str</dt> 
<dd>returns a string representation of the object (.e.g 'd48889bb-d11d-b211-8567-ec81968c93c6').</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;new&quot;</h3>
<p>Create a &quot;APR::UUID object&quot; using the random engine:</p>

<pre>  my $uuid = APR::UUID-&gt;new;
</pre>
<dl> 
<dt>class: &quot;APR::UUID&quot; ( &quot;APR::UUID class&quot; )</dt> 
 
<dt>ret: $uuid ( &quot;APR::UUID object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;DESTROY&quot;</h3>
<pre>  $uuid-&gt;DESTROY;
</pre>
<dl> 
<dt>obj: &quot;APR::UUID&quot; ( &quot;APR::UUID object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Do not call this method, it's designed to be only called by Perl when the variable goes out of scope. If you call it yourself you will get a segfault when perl will call DESTROY on its own.</p> <h3>&quot;parse&quot;</h3>
<p>Convert a UUID string into an &quot;APR::UUID object&quot; object:</p>

<pre>  $uuid = APR::UUID-&gt;parse($uuid_str)
</pre>
<dl> 
<dt>arg1: $uuid_str (string)</dt> 
<dd>UUID string (.e.g 'd48889bb-d11d-b211-8567-ec81968c93c6')</dd> 
<dt>ret: $uuid ( &quot;APR::UUID object&quot; )</dt> 
<dd>The new object.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
