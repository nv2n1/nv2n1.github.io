---
title: "ExtUtils::Builder::Linker(3)"
name: "extutils-builder-linker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-linker/"
description: "ExtUtils::Builder::Linker – An interface around different linkers."
---

<p>ExtUtils::Builder::Linker – An interface around different linkers.</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>METHODS</h2> <h3>new</h3>
<dl> 
<dt>type</dt> 
<dd>This must be either &quot;executable&quot;, &quot;shared-library&quot;, &quot;loadable-object&quot; or &quot;static-library&quot;.</dd> 
<dt>libraries</dt> 
 
<dt>library_dirs</dt> 
 
<dt>export</dt> 

</dl> <h3>add_library_dirs</h3> <h3>add_libraries</h3> <h3>link($source, $target, %options)</h3> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
