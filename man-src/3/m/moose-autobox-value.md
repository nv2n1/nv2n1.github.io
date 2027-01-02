---
title: "Moose::Autobox::Value(3)"
name: "moose-autobox-value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-value/"
description: "Moose::Autobox::Value – Moose::Autobox::Value - the Value role"
---

<p>Moose::Autobox::Value – Moose::Autobox::Value - the Value role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  # execute a sub on the value
  print 10-&gt;do(sub { $_ * $_ }); # prints 100</code></pre><h2>DESCRIPTION</h2>
<p>This is a role to describes a defined (non-reference) Perl value.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;meta&quot;</dt> 
 
<dt>&quot;do (\&amp;block)&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
