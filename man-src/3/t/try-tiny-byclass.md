---
title: "Try::Tiny::ByClass(3)"
name: "try-tiny-byclass"
section: "3"
letter: "t"
url: "/docs/linux/man/3-try-tiny-byclass/"
description: "Try::Tiny::ByClass – selectively catch exceptions by class name"
---

<p>Try::Tiny::ByClass – selectively catch exceptions by class name</p> <h2>SYNOPSIS</h2>
<pre><code>  use Try::Tiny::ByClass;
  
  try {
        die $exception_object;
  } catch_case [
    'Some::Class' =&gt; sub {
      # handle Some::Class exceptions
    },
    'Exception::DivByZero' =&gt; sub {
      # handle Exception::DivByZero exceptions
    },
  ], finally {
    # always do this
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple wrapper around &quot;Try::Tiny&quot;, which see. It re-exports &quot;try&quot;, &quot;catch&quot;, and &quot;finally&quot;.</p>
<p>In addition, it provides a way to catch only some exceptions by filtering on the class (including superclasses and consumed roles) of an exception object.</p> <h3>Functions</h3>
<dl> 
<dt>catch_case ($;@)</dt> 
<dd>Intended to be used instead of &quot;catch&quot; in the second argument position of &quot;try&quot;. <p>Instead of a block it takes a reference to an array of &quot;CLASS =&gt; CODEREF&quot; pairs, which it passes on to &quot;dispatch&quot; in &quot;Dispatch::Class&quot;.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Try::Tiny, Dispatch::Class</p> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
