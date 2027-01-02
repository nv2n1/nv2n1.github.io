---
title: "Test::MockFile::DirHandle(3)"
name: "test-mockfile-dirhandle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile-dirhandle/"
description: "Test::MockFile::DirHandle – Provides a class object for Test::MockFile to give out for opendir calls."
---

<p>Test::MockFile::DirHandle – Provides a class object for Test::MockFile to give out for opendir calls.</p> <h2>VERSION</h2>
<p>Version 0.039</p> <h2>SYNOPSIS</h2>
<p>This is a helper class for Test::MockFile its only purpose is to provide a object to recognize that a the passed handle is a mocked handle. Test::MockFile has to mock the other calls since there is no tie for opendir handles.</p><pre><code>    # This is what Test::MockFile does. You really shouldn't be doing it directly.
    use Test::MockFile::DirHandle;
    my $handle = Test::MockFile::DirHandle-&gt;new("/fake/path", [qw/. .. a bbb ccc dd/]);</code></pre><h2>EXPORT</h2>
<p>No exports are provided by this module.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Args: ($class, $dir, $files_array_ref)</p>
<p>Returns a blessed object for Test::MockFile::DirHandle. There are no error conditions handled here.</p>
<p><b>NOTE:</b> the permanent directory contents are stored in a hash in Test::MockFile. However when opendir is called, a copy is stored here. This is because through experimentation, we've determined that adding files in a dir during a opendir/readdir does not affect the return of readdir.</p>
<p>See Test::MockFile.</p> <h2>AUTHOR</h2>
<p>Todd Rinaldo, &quot;&lt;toddr at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &lt;https://github.com/cpanel/Test-MockFile&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::MockFile::DirHandle
</pre>
<p>You can also look for information at:</p>
<ul> <li>CPAN Ratings <p>&lt;https://cpanratings.perl.org/d/Test-MockFile&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/Test-MockFile&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 cPanel L.L.C.</p>
<p>All rights reserved.</p>
<p>&lt;http://cpanel.net&gt;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
