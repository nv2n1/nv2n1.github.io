---
title: "ExtUtils::Builder::Compiler(3)"
name: "extutils-builder-compiler"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-compiler/"
description: "ExtUtils::Builder::Compiler – An interface around different compilers."
---

<p>ExtUtils::Builder::Compiler – An interface around different compilers.</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>DESCRIPTION</h2>
<p>This is an interface wrapping around different compilers. It's usually not used directly but by a portability layer like ExtUtils::Builder::Autodetect::C.</p> <h2>METHODS</h2> <h3>add_include_dirs($dirs, %options)</h3>
<p>Add dirs the the include list.</p> <h3>add_defines($defines, %options)</h3>
<p>Add defines (as a hash) to the define list.</p> <h3>compile($source, $target, %options)</h3>
<p>Compile a $source to $destination.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
