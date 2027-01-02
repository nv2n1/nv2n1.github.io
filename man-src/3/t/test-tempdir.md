---
title: "Test::TempDir(3)"
name: "test-tempdir"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tempdir/"
description: "Test::TempDir – (DEPRECATED) Temporary files support for testing"
---

<p>Test::TempDir – (DEPRECATED) Temporary files support for testing</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>DEPRECATION NOTICE</h2>
<p>There have been numerous issues found with this module, particularly with its use of locks (unreliable, may result in your entire $TMPDIR being deleted) and MSWin32 compatibility. As well, it uses Moose, which is nowadays considered to be heavier than necessary.</p>
<p>Test::TempDir::Tiny was written as a replacement. Please use it instead!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::TempDir;
    my $test_tempdir = temp_root();
    my ( $fh, $file ) = tempfile();
    my $directory_scratch_obj = scratch();</code></pre><h2>DESCRIPTION</h2>
<p>Test::TempDir provides temporary directory creation with testing in mind.</p>
<p>The differences between using this and using File::Temp are:</p>
<ul> <li>  <p>If &quot;t/tmp&quot; is available (writable, creatable, etc) it's preferred over $ENV{TMPDIR} etc. Otherwise a temporary directory will be used.</p> <p>This is &quot;temp_root&quot;</p> </li> <li>Lock files are used on &quot;t/tmp&quot;, to prevent race conditions when running under a parallel test harness.</li> <li>The &quot;temp_root&quot; is cleaned at the end of a test run, but not if tests failed.</li> <li>&quot;temp_root&quot; is emptied at the beginning of a test run unconditionally.</li> <li>The default policy is not to clean the individual &quot;tempfiles&quot; and &quot;tempdirs&quot; within &quot;temp_root&quot;, in order to aid in debugging of failed tests.</li>
</ul> <h2>EXPORTS</h2> <h3>&quot;temp_root&quot;</h3>
<p>The root of the temporary stuff.</p> <h3>&quot;tempfile&quot;</h3> <h3>&quot;tempdir&quot;</h3>
<p>Wrappers for the File::Temp functions of the same name.</p>
<p>The default options are changed to use &quot;temp_root&quot; for &quot;DIR&quot; and disable &quot;CLEANUP&quot;, but these are overridable.</p> <h3>&quot;scratch&quot;</h3>
<p>Loads Directory::Scratch and instantiates a new one, with the same default options as &quot;tempfile&quot; and &quot;tempdir&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>File::Temp,</li> <li>Directory::Scratch</li> <li>Path::Class</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-TempDir&gt; (or bug-Test-TempDir@rt.cpan.org &lt;mailto:bug-Test-TempDir@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2006 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
