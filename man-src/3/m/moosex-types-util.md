---
title: "MooseX::Types::Util(3)"
name: "moosex-types-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-util/"
description: "MooseX::Types::Util – Common utility functions for the distribution"
---

<p>MooseX::Types::Util – Common utility functions for the distribution</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>DESCRIPTION</h2>
<p>This package the exportable functions that many parts in MooseX::Types might need.</p> <h2>FUNCTIONS</h2> <h3>filter_tags</h3>
<p>Takes a list and returns two references. The first is a hash reference containing the tags as keys and the number of their appearance as values. The second is an array reference containing all other elements.</p> <h3>has_available_type_export</h3>
<pre>  TypeConstraint | Undef = has_available_type_export($package, $name);
</pre>
<p>This function allows you to introspect if a given type export is available <i>at this point in time</i>. This means that the $package must have imported a type constraint with the name $name, and it must be still in its symbol table.</p>
<p>Two arguments are expected:</p>
<dl> 
<dt>$package</dt> 
<dd>The name of the package to introspect.</dd> 
<dt>$name</dt> 
<dd>The name of the type export to introspect.</dd>
</dl>
<p><b>Note</b> that the $name is the <i>exported</i> name of the type, not the declared one. This means that if you use Sub::Exporters functionality to rename an import like this:</p>

<pre>  use MyTypes Str =&gt; { -as =&gt; 'MyStr' };
</pre>
<p>you would have to introspect this type like this:</p>

<pre>  has_available_type_export $package, 'MyStr';
</pre>
<p>The return value will be either the type constraint that belongs to the export or an undefined value.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::Moose, Exporter</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
