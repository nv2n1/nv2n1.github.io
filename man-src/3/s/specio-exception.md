---
title: "Specio::Exception(3)"
name: "specio-exception"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-exception/"
description: "Specio::Exception – An exception class for type constraint failures"
---

<p>Specio::Exception – An exception class for type constraint failures</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  use Try::Tiny;
  try {
      $type-&gt;validate_or_die($value);
  }
  catch {
      if ( $_-&gt;isa('Specio::Exception') ) {
          print $_-&gt;message, "\n";
          print $_-&gt;type-&gt;name, "\n";
          print $_-&gt;value, "\n";
      }
  };</code></pre><h2>DESCRIPTION</h2>
<p>This exception class is thrown by Specio when a type check fails. It emulates the Throwable::Error API, but doesn't use that module to avoid adding a dependency on Moo.</p> <h2>API</h2>
<p>This class provides the following methods:</p> <h3>$exception-&gt;message</h3>
<p>The error message associated with the exception.</p> <h3>$exception-&gt;stack_trace</h3>
<p>A Devel::StackTrace object for the exception.</p> <h3>$exception-&gt;type</h3>
<p>The type constraint object against which the value failed.</p> <h3>$exception-&gt;value</h3>
<p>The value that failed the type check.</p> <h3>$exception-&gt;as_string</h3>
<p>The exception as a string. This includes the method and the stack trace.</p> <h2>OVERLOADING</h2>
<p>This class overloads stringification to call the &quot;as_string&quot; method.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
