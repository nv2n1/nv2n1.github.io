---
title: "App::Prove::Plugin::ShareDirDist(3)"
name: "app-prove-plugin-sharedirdist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-plugin-sharedirdist/"
description: "App::Prove::Plugin::ShareDirDist – A prove plugin that works with File::ShareDir::Dist"
---

<p>App::Prove::Plugin::ShareDirDist – A prove plugin that works with File::ShareDir::Dist</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code> % prove -PShareDirDist -lv t</code></pre><h2>DESCRIPTION</h2>
<p>This plugin sets the override for File::ShareDir::Dist based on the current directory name, if there is a &quot;share&quot; directory. It assumes that the directory name is the same as the dist name. This may not be the case, but it happens to be the convention that I use.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>prove</dt> 
 
<dt>App::Prove</dt> 
 
<dt>Test::Harness</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Yanick Champoux (yanick)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017,2018 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
