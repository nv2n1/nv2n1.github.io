---
title: "Moose::Autobox::Hash(3)"
name: "moose-autobox-hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox-hash/"
description: "Moose::Autobox::Hash – the Hash role"
---

<p>Moose::Autobox::Hash – the Hash role</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  print { one =&gt; 1, two =&gt; 2 }-&gt;keys-&gt;join(', '); # prints 'one, two'</code></pre><h2>DESCRIPTION</h2>
<p>This is a role to describes a Hash value.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;delete&quot;</dt> 
 
<dt>&quot;merge&quot;</dt> 
<dd>Takes a hashref and returns a new hashref with right precedence shallow merging.</dd> 
<dt>&quot;hslice&quot;</dt> 
<dd>Slices a hash but returns the keys and values as a new hashref.</dd> 
<dt>&quot;flatten&quot;</dt> 

</dl> <h3>Indexed implementation</h3>
<dl> 
<dt>&quot;at&quot;</dt> 
 
<dt>&quot;put&quot;</dt> 
 
<dt>&quot;exists&quot;</dt> 
 
<dt>&quot;keys&quot;</dt> 
 
<dt>&quot;values&quot;</dt> 
 
<dt>&quot;kv&quot;</dt> 
 
<dt>&quot;slice&quot;</dt> 
 
<dt>&quot;each&quot;</dt> 
 
<dt>&quot;each_key&quot;</dt> 
 
<dt>&quot;each_value&quot;</dt> 
 
<dt>&quot;each_n_values&quot;</dt> 
 
<dt>&quot;meta&quot;</dt> 
 
<dt>&quot;print&quot;</dt> 
 
<dt>&quot;say&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
