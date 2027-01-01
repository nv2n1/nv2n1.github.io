---
title: "MooX::HandlesVia(3)"
name: "moox-handlesvia"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-handlesvia/"
description: "MooX::HandlesVia – NativeTrait-like behavior for Moo."
---

<p>MooX::HandlesVia – NativeTrait-like behavior for Moo.</p> <h2>VERSION</h2>
<p>version 0.001009</p> <h2>SYNOPSIS</h2>
<pre><code>  {
    package Hashy;
    use Moo;
    use MooX::HandlesVia;
    has hash =&gt; (
      is =&gt; 'rw',
      handles_via =&gt; 'Hash',
      handles =&gt; {
        get_val =&gt; 'get',
        set_val =&gt; 'set',
        all_keys =&gt; 'keys'
      }
    );
  }
  my $h = Hashy-&gt;new(hash =&gt; { a =&gt; 1, b =&gt; 2});
  $h-&gt;get_val('b'); # 2
  $h-&gt;set_val('a', 'BAR'); # sets a to BAR
  my @keys = $h-&gt;all_keys; # returns a, b</code></pre><h2>DESCRIPTION</h2>
<p>MooX::HandlesVia is an extension of Moo's 'handles' attribute functionality. It provides a means of proxying functionality from an external class to the given attribute. This is most commonly used as a way to emulate 'Native Trait' behavior that has become commonplace in Moose code, for which there was no Moo alternative.</p> <h2>SHORTCOMINGS</h2>
<p>Due to current Moo implementation details there are some deficiencies in how MooX::HandlesVia in comparison to what you would expect from Moose native traits.</p>
<ul> <li>methods delegated via the Moo 'handles' interface are passed the attribue value directly. and there is no way to access the parent class. This means if an attribute is updated any triggers or type coercions <b>WILL NOT</b> fire.</li> <li>Moo attribute method delegations are passed the attribute value. This is fine for references (objects, arrays, hashrefs..) it means simple scalar types are <b>READ ONLY</b>. This unfortunately means Number, String, Counter, Bool cannot modify the attributes value, rendering them largely useless.</li>
</ul>
<p>If these are issues for you, consider Sub::HandlesVia, which uses a different architecture, respecting triggers and coercions, and allowing read-write access to non-reference values. It should be possible to use Sub::HandlesVia as a drop-in replacement for MooX::HandlesVia.</p> <h2>PROVIDED INTERFACE/FUNCTIONS</h2>
<dl> 
<dt><b>process_has(@_)</b></dt> 
<dd>MooX::HandlesVia preprocesses arguments passed to <b>has()</b> attribute declarations via the process_has function. In a given Moo class, If 'handles_via' is set to a ClassName string, and 'handles' is set with a hashref mapping of desired moo class methods that should map to ClassName methods, <b>process_has()</b> will create the appropriate binding to create the mapping IF ClassName provides that named method.  <pre>  has options =&gt; (
    is =&gt; 'rw',
    handles_via =&gt; 'Array',
    handles =&gt; {
      mixup =&gt; 'shuffle',
      unique_options =&gt; 'uniq',
      all_options =&gt; 'elements'
    }
  );
    </pre> </dd>
</dl>
<p>The following handles_via keywords are reserved as shorthand for mapping to Data::Perl:</p>
<ul> <li><b>Hash</b> maps to Data::Perl::Collection::Hash::MooseLike</li> <li><b>Array</b> maps to Data::Perl::Collection::Array::MooseLike</li> <li><b>String</b> maps to Data::Perl::String::MooseLike</li> <li><b>Number</b> maps to Data::Perl::Number::MooseLike</li> <li><b>Bool</b> maps to Data::Perl::Bool::MooseLike</li> <li><b>Code</b> maps to Data::Perl::Code</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Moo</li> <li>MooX::late</li> <li>Sub::HandlesVia</li>
</ul> <h2>ORIGINAL AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
