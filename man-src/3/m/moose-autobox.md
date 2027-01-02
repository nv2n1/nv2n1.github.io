---
title: "Moose::Autobox(3)"
name: "moose-autobox"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-autobox/"
description: "Moose::Autobox – Autoboxed wrappers for Native Perl datatypes"
---

<p>Moose::Autobox – Autoboxed wrappers for Native Perl datatypes</p> <h2>VERSION</h2>
<p>version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Autobox;
  print 'Print squares from 1 to 10 : ';
  print [ 1 .. 10 ]-&gt;map(sub { $_ * $_ })-&gt;join(', ');</code></pre><h2>DESCRIPTION</h2>
<p>Moose::Autobox provides an implementation of SCALAR, ARRAY, HASH &amp; CODE for use with autobox. It does this using a hierarchy of roles in a manner similar to what Perl 6 <i>might</i> do. This module, like Class::MOP and Moose, was inspired by my work on the Perl 6 Object Space, and the 'core types' implemented there.</p> <h3>A quick word about autobox</h3>
<p>The autobox module provides the ability for calling 'methods' on normal Perl values like Scalars, Arrays, Hashes and Code references. This gives the illusion that Perl's types are first-class objects. However, this is only an illusion, albeit a very nice one. I created this module because autobox itself does not actually provide an implementation for the Perl types but instead only provides the 'hooks' for others to add implementation too.</p> <h3>Is this for real? or just play?</h3>
<p>Several people are using this module in serious applications and it seems to be quite stable. The underlying technologies of autobox and Moose::Role are also considered stable. There is some performance hit, but as I am fond of saying, nothing in life is free. Note that this hit only applies to the <i>use</i> of methods on native Perl values, not the mere act of loading this module in your namespace.</p>
<p>If you have any questions regarding this module, either email me, or stop by #moose on irc.perl.org and ask around.</p> <h3>Adding additional methods</h3>
<p><b>Moose::Autobox</b> asks autobox to use the <b>Moose::Autobox::*</b> namespace prefix so as to avoid stepping on the toes of other autobox modules. This means that if you want to add methods to a particular perl type (i.e. - monkeypatch), then you must do this:</p>

<pre>  sub Moose::Autobox::SCALAR::bar { 42 }
</pre>
<p>instead of this:</p>

<pre>  sub SCALAR::bar { 42 }
</pre>
<p>as you would with vanilla autobox.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;mixin_additional_role ($type, $role)&quot;</dt> 
<dd>This will mixin an additional $role into a certain $type. The types can be SCALAR, ARRAY, HASH or CODE. <p>This can be used to add additional methods to the types, see the <i>examples/units/</i> directory for some examples.</p> </dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>More docs</dt> 
 
<dt>More tests</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Moose-Autobox&gt; (or bug-Moose-Autobox@rt.cpan.org &lt;mailto:bug-Moose-Autobox@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Anders Nor Berle &lt;berle@cpan.org&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Steffen Schwigon &lt;ss5@renormalist.net&gt;</li> <li>Michael Swearingen &lt;mswearingen@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Todd Hepler &lt;thepler@employees.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Mike Whitaker &lt;mike@altrion.org&gt;</li> <li>Nigel Gregoire &lt;nigelgregoire@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
