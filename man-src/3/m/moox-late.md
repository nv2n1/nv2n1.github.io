---
title: "MooX::late(3)"
name: "moox-late"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-late/"
description: "MooX::late – easily translate Moose code to Moo"
---

<p>MooX::late – easily translate Moose code to Moo</p> <h2>SYNOPSIS</h2>
<pre><code>   package Foo;
   use Moo;
   use MooX::late;
   has bar =&gt; (is =&gt; "ro", isa =&gt; "Str", default =&gt; "MacLaren's Pub");
(Examples for Moo roles in section below.)</code></pre><h2>DESCRIPTION</h2>
<p>Moo is a light-weight object oriented programming framework which aims to be compatible with Moose. It does this by detecting when Moose has been loaded, and automatically &quot;inflating&quot; its classes and roles to full Moose classes and roles. This way, Moo classes can consume Moose roles, Moose classes can extend Moo classes, and so forth.</p>
<p>However, the surface syntax of Moo differs somewhat from Moose. For example the &quot;isa&quot; option when defining attributes in Moose must be either a string or a blessed Moose::Meta::TypeConstraint object; but in Moo must be a coderef. These differences in surface syntax make porting code from Moose to Moo potentially tricky. MooX::late provides some assistance by enabling a slightly more Moosey surface syntax.</p>
<p>MooX::late does the following:</p>
<dl> 
<dt>1.</dt> 
<dd>Supports &quot;isa =&gt; $stringytype&quot;.</dd> 
<dt>2.</dt> 
<dd>Supports &quot;does =&gt; $rolename&quot; .</dd> 
<dt>3.</dt> 
<dd>Supports &quot;lazy_build =&gt; 1&quot;.</dd> 
<dt>4.</dt> 
<dd>Exports &quot;blessed&quot; and &quot;confess&quot; functions to your namespace.</dd> 
<dt>5.</dt> 
<dd>Handles native attribute traits.</dd>
</dl>
<p>Five features. It is not the aim of &quot;MooX::late&quot; to make every aspect of Moo behave exactly identically to Moose. It's just going after the low-hanging fruit. So it does five things right now, and I promise that future versions will never do more than seven.</p>
<p>Previous releases of MooX::late added support for &quot;coerce =&gt; 1&quot; and &quot;default =&gt; $nonref&quot;. These features have now been added to Moo itself, so MooX::late no longer has to deal with them.</p> <h3>Use in Moo::Roles</h3>
<p>MooX::late should work in Moo::Roles, with no particular caveats.</p>

<pre>   package MyRole;
   use Moo::Role;
   use MooX::late;
</pre>
<p>Package::Variant can be used to build the Moo equivalent of parameterized roles. MooX::late should work in roles built with Package::Variant.</p>

<pre>   use Package::Variant
      importing =&gt; [ qw( Moo::Role MooX::late ) ],
      subs      =&gt; [ qw( has with ) ];
</pre> <h3>Type constraints</h3>
<p>Type constraint strings are interpreted using Type::Parser, using the type constraints defined in Types::Standard. This provides a very slight superset of Moose's type constraint syntax and built-in type constraints.</p>
<p>Any unrecognized string that looks like it might be a class name is interpreted as a class type constraint.</p> <h3>Subclassing</h3>
<p>MooX::late is designed to be reasonably easy to subclass. There are comments in the source code explaining hooks for extensibility.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooX-late&gt;.</p> <h2>SEE ALSO</h2>
<p>&quot;MooX::late&quot; uses Types::Standard to check type constraints.</p>
<p>&quot;MooX::late&quot; uses Sub::HandlesVia to provide native attribute traits support.</p>
<p>The following modules bring additional Moose functionality to Moo, beyond what MooX::late offers:</p>
<ul> <li>MooX::Override - support override/super</li> <li>MooX::Augment - support augment/inner</li>
</ul>
<p>MooX allows you to load Moo plus multiple MooX extension modules in a single line.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2014, 2019 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
