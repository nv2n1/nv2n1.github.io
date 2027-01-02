---
title: "Moose::Autobox::Scalar(3)"
name: "moose-autobox-scalar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-scalar/"
description: "Moose::Autobox::Scalar – the Scalar role"
---

<p>Moose::Autobox::Scalar – the Scalar role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>DESCRIPTION</h2>
<p>This is a role to describes a Scalar value, which is defined as the combination (union sort of) of a String and a Number.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;meta&quot;</dt> 
 
<dt>&quot;print&quot;</dt> 
 
<dt>&quot;say&quot;</dt> 
 
<dt>&quot;flatten&quot;</dt> 
<dd>Flattening a scalar just returns the scalar. This means that you can say:  <pre>  my @array = $input-&gt;flatten;
  # Given $input of 5, @array is (5);
  # Given $input of [ 5, 2, 0], @array is (5, 2, 0)
    </pre> </dd> 
<dt>&quot;first&quot;</dt> 
<dd>As per flatten.</dd> 
<dt>&quot;last&quot;</dt> 
<dd>As per flatten.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
