---
title: "Type::Tiny::Manual::Contributing(3)"
name: "type-tiny-manual-contributing"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-contributing/"
description: "Type::Tiny::Manual::Contributing – contributing to Type::Tiny development."
---

<p>Type::Tiny::Manual::Contributing – contributing to Type::Tiny development.</p> <h2>MANUAL</h2> <h3>Reporting bugs</h3>
<p>Bug reports (including wishlist items) can be submitted to GitHub.</p>
<p>&lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p>
<p>Test cases written using Test::More are always appreciated.</p> <h3>Fixing bugs</h3>
<p>If something doesn't work as documented, or causes unexpected crashes, and you know how to fix it, then either attach a patch to the bug report (see above) or as a pull request to the project on GitHub.</p>
<p>&lt;https://github.com/tobyink/p5-type-tiny&gt;.</p>
<p>Please try to follow the coding style used in the rest of the project. (Tab indents, spaces for alignment, British English spellings, pod at the end of code but the start of test cases, etc.)</p>
<p>&lt;https://github.com/tobyink/misc-development-tools/blob/master/bin/my-perltidy&gt;</p> <h3>Adding Test Cases</h3>
<p>New test cases for the Type::Tiny test suite are always welcome. The coveralls page for Type::Tiny should reveal what parts of the code are most needing good test cases. Any files with below 95% coverage are highest priority.</p>
<p>&lt;https://coveralls.io/github/tobyink/p5-type-tiny&gt;.</p>
<p>Type::Tiny is now also on Codecov which does coverage accounting slightly differently, giving some stricter targets to aim for.</p>
<p>&lt;https://codecov.io/gh/tobyink/p5-type-tiny&gt;</p> <h3>Type::Tiny::XS</h3>
<p>I'm not really a C programmer, nor am I that familiar with Perl's internals, so help with Type::Tiny::XS is always appreciated. There are some type constraints in Types::Standard, Types::Common::String, and Types::Common::Numeric which don't have XS implementations.</p> <h3>Writing Type Libraries</h3>
<p>Though I'm unlikely to bundle many more type libraries in this distribution, uploading your own type libraries to CPAN will strengthen the Type::Tiny ecosystem.</p> <h3>Donate</h3>
<p>If you or your organization uses Type::Tiny and you wish to contribute financially, you should be able to find links to donate on the Type::Tiny website at &lt;https://typetiny.toby.ink/&gt;.</p>
<p>Please note that I am not suggesting that you must do this in order for me to continue working on Type::Tiny and related modules.</p> <h2>NEXT STEPS</h2>
<p>You've reached the end of the manual!</p>
<p>But each class, type library, and other package includes more detailed documentation.</p> <h2>SEE ALSO</h2>
<p>&lt;https://toby.ink/open-source/contributing/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
