---
title: "Future::Exception(3)"
name: "future-exception"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-exception/"
description: "\"Future::Exception\" – an exception type for failed Futures"
---

<p>&quot;Future::Exception&quot; – an exception type for failed Futures</p> <h2>SYNOPSIS</h2>
<pre><code>   use Scalar::Util qw( blessed );
   use Syntax::Keyword::Try;
   try {
      my $f = ...;
      my @result = $f-&gt;result;
      ...
   }
   catch {
      if( blessed($@) and $@-&gt;isa( "Future::Exception" ) {
         print STDERR "The ", $@-&gt;category, " failed: ", $@-&gt;message, "\n";
      }
   }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;get&quot; method on a failed Future instance will throw an exception to indicate that the future failed. A failed future can contain a failure category name and other details as well as the failure message, so in this case the exception will be an instance of &quot;Future::Exception&quot; to make these values accessible.</p>
<p>Users should not depend on exact class name matches, but instead rely on inheritence, as a later version of this implementation might dynamically create subclasses whose names are derived from the Future failure category string, to assist with type matching. Note the use of &quot;-&gt;isa&quot; in the SYNOPSIS example.</p> <h2>CONSTRUCTOR</h2> <h3>from_future</h3>
<pre>   $e = Future::Exception-&gt;from_future( $f );
</pre>
<p>Constructs a new &quot;Future::Exception&quot; wrapping the given failed future.</p> <h2>ACCESSORS</h2>
<pre>   $message  = $e-&gt;message;
   $category = $e-&gt;category;
   @details  = $e-&gt;details;
</pre>
<p>Additionally, the object will stringify to return the message value, for the common use-case of printing, regexp testing, or other behaviours.</p> <h2>METHODS</h2> <h3>throw</h3>
<pre>   Future::Exception-&gt;throw( $message, $category, @details );
</pre>
<p><i>Since version 0.41.</i></p>
<p>Constructs a new exception object and throws it using die(). This method will not return, as it raises the exception directly.</p>
<p>If $message does not end in a linefeed then the calling file and line number are appended to it, in the same way die() does.</p> <h3>as_future</h3>
<pre>   $f = $e-&gt;as_future;
</pre>
<p>Returns a new &quot;Future&quot; object in a failed state matching the exception.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
