---
title: "Future::IO::ImplBase(3)"
name: "future-io-implbase"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-io-implbase/"
description: "\"Future::IO::ImplBase\" – base class for \"Future::IO\" implementations"
---

<p>&quot;Future::IO::ImplBase&quot; – base class for &quot;Future::IO&quot; implementations</p> <h2>DESCRIPTION</h2>
<p>This package provides a few utility methods that may help writing actual Future::IO implementation classes. It is entirely optional; implementations are not required to use it.</p> <h2>CLASS METHODS</h2> <h3>APPLY</h3>
<pre>   __PACKAGE__-&gt;APPLY;
</pre>
<p>Attempts to set the value of the $Future::IO::IMPL variable to the name of the calling package.</p> <h2>DEFAULT METHODS</h2>
<p>These methods are provided based on lower-level functionality that the implementing class should provide.</p> <h3>accept</h3>
<p>Implemented by wrapping &quot;ready_for_read&quot;, as &quot;sysread&quot; uses.</p> <h3>alarm</h3>
<p>Implemented by wrapping &quot;sleep&quot;.</p> <h3>connect</h3>
<p>Implemented by wrapping &quot;ready_for_write&quot;, as &quot;syswrite&quot; uses.</p> <h3>sysread</h3>
<p>Requires a lower-level method</p>

<pre>   $f = $class-&gt;ready_for_read( $fh );
</pre>
<p>which should return a Future that completes when the given filehandle may be ready for reading.</p> <h3>syswrite</h3>
<p>Requires a lower-level method</p>

<pre>   $f = $class-&gt;ready_for_write( $fh );
</pre>
<p>which should return a Future that completes when the given filehandle may be ready for writing.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
