---
title: "Data::DPath::Path(3)"
name: "data-dpath-path"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dpath-path/"
description: "Data::DPath::Path – Abstraction for a DPath"
---

<p>Data::DPath::Path – Abstraction for a DPath</p> <h2>ABOUT</h2>
<p>Take a string description, parse it, provide frontend methods.</p> <h2>PUBLIC METHODS</h2> <h3>new ( %args )</h3>
<p>Constructor; creates instance.</p>
<p>Args:</p>
<dl> 
<dt>give_references</dt> 
<dd>Default 0. If set to true value then results are references to the matched points in the data structure.</dd>
</dl> <h3>match( $data )</h3>
<p>Returns an array of all values in $data that match the Path object.</p> <h3>matchr( $data )</h3>
<p>Returns an array ref of all values in $data that match the Path object.</p> <h2>INTERNAL METHODS</h2> <h3>op_match( $self, $data )</h3>
<p>This sub/method is bound as the overloading function for &quot;~~&quot;.</p> <h3>quoted</h3>
<p>Checks whether a path part starts with quotes.</p> <h3>unquote</h3>
<p>Removes surrounding quotes.</p> <h3>unescape</h3>
<p>Converts backslashed characters into their non-backslashed form.</p> <h3>_build__steps</h3>
<p>This method is essentially the DPath parser as it tokenizes the path into single steps whose later execution is the base functionality of the whole DPath module.</p> <h3>path</h3>
<p>Attribute / accessor.</p> <h3>_steps</h3>
<p>Attribute / accessor.</p> <h3>give_references</h3>
<p>Attribute / accessor.</p> <h2>aliased classes</h2>
<p>That's just to make Pod::Coverage happy which does not handle aliased modules.</p> <h3>Context</h3> <h3>Point</h3> <h3>Step</h3> <h2>AUTHOR</h2>
<p>Steffen Schwigon &lt;ss5@renormalist.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Steffen Schwigon.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
