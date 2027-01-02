---
title: "Moose::Autobox::String(3)"
name: "moose-autobox-string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-string/"
description: "Moose::Autobox::String – the String role"
---

<p>Moose::Autobox::String – the String role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  "Hello World"-&gt;uc; # HELLO WORLD</code></pre><h2>DESCRIPTION</h2>
<p>This is a role to describes a String value.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;chomp&quot;</dt> 
 
<dt>&quot;chop&quot;</dt> 
 
<dt>&quot;index&quot;</dt> 
 
<dt>&quot;lc&quot;</dt> 
 
<dt>&quot;lcfirst&quot;</dt> 
 
<dt>&quot;length&quot;</dt> 
 
<dt>&quot;reverse&quot;</dt> 
 
<dt>&quot;rindex&quot;</dt> 
 
<dt>&quot;uc&quot;</dt> 
 
<dt>&quot;ucfirst&quot;</dt> 
 
<dt>&quot;split&quot;</dt> 
<dd> <pre>  $string-&gt;split($pattern);
    </pre> </dd> 
<dt>&quot;words&quot;</dt> 
<dd>This is equivalent to splitting on space.</dd> 
<dt>&quot;lines&quot;</dt> 
<dd>This is equivalent to splitting on newlines.</dd> 
<dt>&quot;meta&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
