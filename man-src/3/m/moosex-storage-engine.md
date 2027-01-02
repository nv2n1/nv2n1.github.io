---
title: "MooseX::Storage::Engine(3)"
name: "moosex-storage-engine"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-engine/"
description: "MooseX::Storage::Engine – The meta-engine to handle collapsing and expanding objects"
---

<p>MooseX::Storage::Engine – The meta-engine to handle collapsing and expanding objects</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>DESCRIPTION</h2>
<p>There really aren't any major user serviceable parts here. However the typical use case is adding new non-Moose classes to the type registry for serialization. Here is an example of this for DateTime objects. This assumes a &quot;DateTime&quot; type has been registered.</p>

<pre>    MooseX::Storage::Engine-&gt;add_custom_type_handler(
        'DateTime' =&gt; (
            expand   =&gt; sub { DateTime::Format::ISO8601-&gt;new-&gt;parser_datetime(shift) },
            collapse =&gt; sub { (shift)-&gt;iso8601 },
        )
    );
</pre> <h2>METHODS</h2> <h3>Accessors</h3>
<dl> 
<dt><b>class</b></dt> 
 
<dt><b>object</b></dt> 
 
<dt><b>storage</b></dt> 
 
<dt><b>seen</b></dt> 

</dl> <h3>API</h3>
<dl> 
<dt><b>expand_object</b></dt> 
 
<dt><b>collapse_object</b></dt> 

</dl> <h3>...</h3>
<dl> 
<dt><b>collapse_attribute</b></dt> 
 
<dt><b>collapse_attribute_value</b></dt> 
 
<dt><b>expand_attribute</b></dt> 
 
<dt><b>expand_attribute_value</b></dt> 
 
<dt><b>check_for_cycle_in_collapse</b></dt> 
 
<dt><b>check_for_cycle_in_expansion</b></dt> 
 
<dt><b>map_attributes</b></dt> 

</dl> <h3>Type Constraint Handlers</h3>
<dl> 
<dt><b>find_type_handler ($type)</b></dt> 
 
<dt><b>find_type_handler_for ($name)</b></dt> 
 
<dt><b>add_custom_type_handler ($name, </b><b>%handlers</b><b>)</b></dt> 
 
<dt><b>remove_custom_type_handler ($name)</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
