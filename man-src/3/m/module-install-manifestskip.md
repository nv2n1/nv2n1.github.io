---
title: "Module::Install::ManifestSkip(3)"
name: "module-install-manifestskip"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-manifestskip/"
description: "Module::Install::ManifestSkip – Generate a MANIFEST.SKIP file"
---

<p>Module::Install::ManifestSkip – Generate a MANIFEST.SKIP file</p> <h2>SYNOPSIS</h2>
<pre><code>    use inc::Module::Install;
    all_from 'lib/Foo.pm';
    manifest_skip;
    WriteAll;</code></pre><h2>DESCRIPTION</h2>
<p>This module generates a &quot;MANIFEST.SKIP&quot; file for you (using Module::Manifest::Skip) that contains the common files that people do not want in their &quot;MANIFEST&quot; files. The SKIP file is generated each time that you (the module author) run &quot;Makefile.PL&quot;.</p>
<p>You can add your own custom entries at the top of the &quot;MANIFEST&quot; file. Just put a blank line after your entries, and they will be left alone.</p>
<p>This module also adds 'MANIFEST' to the clean_files() list so that &quot;make clean&quot; will remove your &quot;MANIFEST&quot;.</p> <h2>OPTIONS</h2>
<p>if you don't plan on adding anything to the stock MANIFEST.SKIP and just want &quot;make clean&quot; to delete it, say this:</p>

<pre>    manifest_skip 'clean';
</pre> <h2>THEORY</h2>
<p>one school of thought for release management is that you never commit your &quot;MANIFEST&quot; file. You just generate it using &quot;make manifest&quot;, right before releasing a module, and then delete it afterwards.</p>
<p>This is good because you never forget to add new files to your &quot;MANIFEST&quot;. The only problems are that you always need to generate a &quot;MANIFEST.SKIP&quot; file, and you need to add &quot;MANIFEST&quot; to your clean_files, or delete it by hand. This module does these things for you.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2014. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
