---
title: "Pandoc::Error(3)"
name: "pandoc-error"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-error/"
description: "Pandoc::Error – Pandoc document processing error"
---

<p>Pandoc::Error – Pandoc document processing error</p> <h2>SYNOPSIS</h2>
<pre><code>  use Try::Tiny;
  try {
      ...
  } catch {
      if ( blessed $_ &amp;&amp; $_-&gt;isa('Pandoc::Error') ) {
          ...
      }
  };</code></pre><h2>METHODS</h2> <h3>throw( [ %fields ] )</h3>
<p>Throw an existing error or create and throw a new error. Setting field &quot;message&quot; is recommended. The message is enriched with error location. A stack trace can be added with $Carp::Verbose or Carp::Always.</p> <h3>message</h3>
<p>The error message. Also returned on stringification.</p> <h2>SEE ALSO</h2>
<p>This class does not inherit from Throwable, Exception::Class or Class::Exception but may do so in a future version.</p>
