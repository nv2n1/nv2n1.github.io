---
title: "Moose::Autobox::Number(3)"
name: "moose-autobox-number"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-number/"
description: "Moose::Autobox::Number – Moose::Autobox::Number - the Number role"
---

<p>Moose::Autobox::Number – Moose::Autobox::Number - the Number role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>DESCRIPTION</h2>
<p>This is a role to describes a Numeric value.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;to&quot;</dt> 
<dd>Takes another number as argument and produces an array ranging from the number the method is called on to the number given as argument. In some situations, this method intentionally behaves different from the range operator in perl:  <pre>  $foo = [ 5 .. 1 ]; # $foo is []
  $foo = 5-&gt;to(1);   # $foo is [ 5, 4, 3, 2, 1 ]
    </pre> </dd> 
<dt>&quot;meta&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
