---
title: "File::Share(3)"
name: "file-share"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-share/"
description: "File::Share – Extend File::ShareDir to Local Libraries"
---

<p>File::Share – Extend File::ShareDir to Local Libraries</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Share ':all';
    my $dir = dist_dir('Foo-Bar');
    my $file = dist_file('Foo-Bar', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a dropin replacement for File::ShareDir. It supports the &quot;dist_dir&quot; and &quot;dist_file&quot; functions, except these functions have been enhanced to understand when the developer's local &quot;./share/&quot; directory should be used.</p>
<p>NOTE: module_dist and module_file are not yet supported, because (afaik) there <br/> is no well known way to populate per-module share files. This may change <br/> in the future. Please contact me if you know how to do this.</p> <h2>PROBLEM AND SOLUTION</h2>
<p>Module::Install has an &quot;install_share&quot; directive that allows you to install various files associated with a distribution. By convention, module authors always put these in a directory called &quot;share/&quot;. However, File::ShareDir can only find files after they have been installed. This can be problematic when running development tests.</p>
<p>File::Share will look for a local &quot;share&quot; directory, if it notices that the module corresponding was loaded from a development path.</p>
<p>Devel::Local gives you an easy way to use a bunch of source repositories as though their lib and bin directories had already been installed. &quot;File::Share&quot; lets you play along with that.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>File::ShareDir</dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011-2014. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
