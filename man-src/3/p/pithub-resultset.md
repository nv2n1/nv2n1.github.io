---
title: "Pithub::ResultSet(3)"
name: "pithub-resultset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-resultset/"
description: "Pithub::ResultSet – Iterate over the results"
---

<p>Pithub::ResultSet – Iterate over the results</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pithub::ResultSet ();
  see L&lt;Pithub::Result&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Iterate over items in the result-set.</p> <h2>METHODS</h2> <h3><b>new ($content)</b></h3>
<p>Constructor</p> <h3><b>getLength</b></h3>
<p>Get length of result-set.</p> <h3><b>getNext</b></h3>
<p>Get next item in the result-set.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>Array::Iterator</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt; perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Code derived from Array::Iterator, stripped down to only what is required</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
