---
title: "Types::UUID(3)"
name: "types-uuid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-uuid/"
description: "Types::UUID – type constraints for UUIDs"
---

<p>Types::UUID – type constraints for UUIDs</p> <h2>SYNOPSIS</h2>
<pre><code>   package FroobleStick;
   
   use Moo;
   use Types::UUID;
   
   has identifier =&gt; (
      is      =&gt; 'lazy',
      isa     =&gt; Uuid,
      coerce  =&gt; 1,
      builder =&gt; Uuid-&gt;generator,
   );</code></pre><h2>DESCRIPTION</h2>
<p>Types::UUID is a type constraint library suitable for use with Moo/Moose attributes, Kavorka sub signatures, and so forth.</p> <h3>Type</h3>
<p>Currently the module only provides one type constraint, which is exported by default.</p>
<dl> 
<dt>&quot;Uuid&quot;</dt> 
<dd>A valid UUID string, as judged by the is_uuid_string() function provided by UUID::Tiny. <p>This constraint has coercions from &quot;Undef&quot; (generates a new UUID), &quot;Str&quot; (fixes slightly broken-looking UUIDs, adding missing dashes; also accepts base-64-encoded UUIDs) and URI objects using the &quot;urn:uuid:&quot; URI scheme.</p> </dd>
</dl> <h3>Methods</h3>
<p>The &quot;Uuid&quot; type constraint is actually blessed into a subclass of Type::Tiny, and provides an aditional method:</p>
<dl> 
<dt>&quot;Uuid-&gt;generate&quot;</dt> 
<dd>Generates a new UUID. &quot;Uuid-&gt;coerce(undef)&quot; would also work, but looks a little odd.</dd> 
<dt>&quot;Uuid-&gt;generator&quot;</dt> 
<dd>Returns a coderef which generates a new UUID. For an example usage, see the &quot;SYNOPSIS&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Types-UUID&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual, UUID::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
