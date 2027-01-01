---
title: "PPI::Exception(3)"
name: "ppi-exception"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-exception/"
description: "PPI::Exception – The PPI exception base class"
---

<p>PPI::Exception – The PPI exception base class</p> <h2>SYNOPSIS</h2>
<pre><code>  use PPI::Exception;
  
  my $e = PPI::Exception-&gt;new( 'something happened' );
  $e-&gt;throw;
  PPI::Exception-&gt;new( message =&gt; 'something happened' )-&gt;throw;
  PPI::Exception-&gt;throw( message =&gt; 'something happened' );</code></pre><h2>DESCRIPTION</h2>
<p>All exceptions thrown from within PPI will be instances or derivations of this class.</p> <h2>METHODS</h2> <h3>new $message | message =&gt; $message, ...</h3>
<p>Constructs and returns a new &quot;PPI::Exception&quot; object.</p>
<p>A message for the exception can be passed, either as a string or as &quot;message =&gt; $message&quot;. The message is available via the &quot;message&quot; method.</p> <h3>throw</h3>
<p>If called on a &quot;PPI::Exception&quot; object, throws the object. If called on the class name, uses the arguments to construct a &quot;PPI::Exception&quot; and then throw it.</p>
<p>Each time the object is thrown, information from the Perl &lt;<b>caller</b>(0)&gt; call is saved and made available via the &quot;callers&quot; method.</p>
<p>This method never returns.</p> <h3>message</h3>
<p>Returns the exception message passed to the object's constructor, or a default message.</p> <h3>callers</h3>
<p>Returns a listref, each element of which is a listref of caller(0) information. The returned listref can be empty.</p>
