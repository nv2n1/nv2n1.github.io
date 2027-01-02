---
title: "Path::Router::Shell(3)"
name: "path-router-shell"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-router-shell/"
description: "Path::Router::Shell – An interactive shell for testing router configurations"
---

<p>Path::Router::Shell – An interactive shell for testing router configurations</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use strict;
  use warnings;
  use My::App::Router;
  use Path::Router::Shell;
  Path::Router::Shell-&gt;new(router =&gt; My::App::Router-&gt;new)-&gt;shell;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tool for helping test the routing in your applications, so you simply write a small script like showing in the SYNOPSIS and then you can use it to test new routes or debug routing issues, etc etc etc.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (router =</b> $router)&gt;</dt> 
 
<dt><b>router</b></dt> 
 
<dt><b>shell</b></dt> 
 
<dt><b>meta</b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
