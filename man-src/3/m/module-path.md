---
title: "Module::Path(3)"
name: "module-path"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-path/"
description: "Module::Path – get the full path to a locally installed module"
---

<p>Module::Path – get the full path to a locally installed module</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Path 'module_path';
 
 $path = module_path('Test::More');
 if (defined($path)) {
   print "Test::More found at $path\n";
 } else {
   print "Danger Will Robinson!\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a single function, &quot;module_path()&quot;, which takes a module name and finds the first directory in your @INC path where the module is installed locally. It returns the full path to that file, resolving any symlinks. It is portable and only depends on core modules.</p>
<p>It works by looking in all the directories in @INC for an appropriately named file:</p>
<ul> <li>Foo::Bar becomes &quot;Foo/Bar.pm&quot;, using the correct directory path separator for your operating system.</li> <li>Iterate over @INC, ignoring any references (see &quot;require&quot; in &quot;perlfunc&quot; if you're surprised to hear that you might find references in @INC).</li> <li>For each directory in @INC, append the partial path (&quot;Foo/Bar.pm&quot;), again using the correct directory path separator. If the resulting file exists, return this path.</li> <li>If a directory in @INC is a symlink, then we resolve the path, and return a path containing the linked-to directory.</li> <li>If no file was found, return &quot;undef&quot;.</li>
</ul>
<p>I wrote this module because I couldn't find an alternative which dealt with the points listed above, and didn't pull in what seemed like too many dependencies to me.</p>
<p>The distribution for &quot;Module::Path&quot; includes the &quot;mpath&quot; script, which lets you get the path for a module from the command-line:</p>

<pre> % mpath Module::Path
</pre>
<p>The &quot;module_path()&quot; function will also cope if the module name includes &quot;.pm&quot;; this means you can pass a partial path, such as used as the keys in %INC:</p>

<pre>  module_path('Test/More.pm') eq $INC{'Test/More.pm'}
</pre>
<p>The above is the basis for one of the tests.</p> <h2>BUGS</h2>
<p>Obviously this only works where the module you're after has its own &quot;.pm&quot; file. If a file defines multiple packages, this won't work.</p>
<p>This also won't find any modules that are being loaded in some special way, for example using a code reference in @INC, as described in &quot;require&quot; in &quot;perlfunc&quot;.</p> <h2>SEE ALSO</h2>
<p>There are a number of other modules on CPAN which provide the same or similar functionality: App::whichpm, Class::Inspector, Module::Data, Module::Filename, Module::Finder, Module::Info, Module::Locate, Module::Mapper, Module::Metadata, Module::Runtime, Module::Util, and Path::ScanINC.</p>
<p>I've written a review of all such modules that I'm aware of:</p>

<p>&lt;http://neilb.org/reviews/module-path.html&gt;</p>
<p>Module::Path was written to be fast, portable, and have a low number of core-only runtime dependencies. It you only want to look up the path to a module, it's a good choice.</p>
<p>If you want more information, such as the module's version, what functions are provided, etc, then start by looking at Module::Info, Module::Metadata, and Class::Inspector.</p>
<p>The following scripts can also give you the path: perldoc, whichpm &lt;https://www.metacpan.org/module/whichpm&gt;.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Module-Path&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neilb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Neil Bowers &lt;neilb@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
