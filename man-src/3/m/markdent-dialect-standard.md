---
title: "Markdent::Dialect::Standard(3)"
name: "markdent-dialect-standard"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-dialect-standard/"
description: "Markdent::Dialect::Standard – Markdown as defined by John Gruber"
---

<p>Markdent::Dialect::Standard – Markdown as defined by John Gruber</p> <h2>SYNOPSIS</h2>
<pre><code>  use Markdent::Parser;
  my $parser = Markdent::Parser-&gt;new( handler =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Standard&quot; dialect is plain Markdown as defined by John Gruber (&lt;http://daringfireball.net/projects/markdown/&gt;) and as implemented by Dingus (&lt;http://daringfireball.net/projects/markdown/dingus&gt;).</p>
<p>This is the default dialect, so you do not need to ask for it explicitly.</p> <h3>DEVIATIONS</h3>
<p>The Standard dialect as implemented by Markdent differs from Dingus in a few ways:</p>
<ul> <li>HTML attribute quote delimiters are not preserved, so a single quote may be converted into a double quote.</li> <li>Whitespace on an empty line in a code block is preserved by Markdent, but not by Dingus.</li> <li>Markdent will not generate bad HTML from Markdown markup. Markdent does not allow unbalanced markup events to propagate, and will turn unbalanced events into plain text. <p>Here is an example:</p>  <pre>  *em **strong* wtf**
    </pre> <p>Dingus turns this into:</p>  <pre>  &lt;p&gt;&lt;em&gt;em &lt;strong&gt;strong&lt;/em&gt; wtf&lt;/strong&gt;&lt;/p&gt;
    </pre> <p>Markdent's HTML output for the same:</p>  <pre>  &lt;p&gt;&lt;em&gt;em **strong&lt;/em&gt; wtf**&lt;/p&gt;
    </pre> <p>Note that with inline HTML, Markdent echoes it more or less as-is, so you can still produce bad HTML with Markdent.</p> </li>
</ul> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 Dave Rolsky, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
