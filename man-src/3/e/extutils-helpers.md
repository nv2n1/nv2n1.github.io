---
title: "ExtUtils::Helpers(3)"
name: "extutils-helpers"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-helpers/"
description: "ExtUtils::Helpers – Various portability utilities for module builders"
---

<p>ExtUtils::Helpers – Various portability utilities for module builders</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::Helpers qw/make_executable split_like_shell/;
 unshift @ARGV, split_like_shell($ENV{PROGRAM_OPTS});
 write_script_to('Build');
 make_executable('Build');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides various portable helper functions for module building modules.</p> <h2>FUNCTIONS</h2> <h3>make_executable($filename)</h3>
<p>This makes a perl script executable.</p> <h3>split_like_shell($string)</h3>
<p>This function splits a string the same way as the local platform does.</p> <h3>detildefy($path)</h3>
<p>This function substitutes a tilde at the start of a path with the users homedir in an appropriate manner.</p> <h3>man1_pagename($filename, $ext = $Config{man1ext})</h3>
<p>Returns the man page filename for a script.</p> <h3>man3_pagename($filename, $basedir = 'lib', $ext = $Config{man3ext})</h3>
<p>Returns the man page filename for a Perl library.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Olivier Mengué and Christian Walde made &quot;make_executable&quot; work on Windows.</p> <h2>AUTHORS</h2>
<ul> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ken Williams, Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
