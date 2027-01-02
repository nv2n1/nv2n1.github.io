---
title: "Mason::Compilation(3)"
name: "mason-compilation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-compilation/"
description: "Mason::Compilation – Performs compilation of a single component"
---

<p>Mason::Compilation – Performs compilation of a single component</p> <h2>DESCRIPTION</h2>
<p>A new &quot;Mason::Compilation&quot; object is created by Mason::Interp to compile each component.</p>
<p>This class has no public API at this time.</p> <h2>MODIFIABLE METHODS</h2>
<p>These methods are not intended to be called externally, but may be useful to modify with method modifiers in plugins and subclasses. Their APIs will be kept as stable as possible.</p>
<dl> 
<dt>bad_attribute_names ()</dt> 
<dd>A list of attribute names that should not be used because they are reserved for built-in attributes or methods: &quot;args&quot;, &quot;m&quot;, &quot;cmeta&quot;, &quot;render&quot;, &quot;main&quot;, etc.</dd> 
<dt>bad_method_names ()</dt> 
<dd>A list of method names that should not be used because they are reserved for built-in attributes: &quot;args&quot;, &quot;m&quot;, &quot;cmeta&quot;, etc. Not as extensive as bad_attribute_names above because methods like &quot;render&quot; and &quot;main&quot; can be overridden but make no sense as attributes.</dd> 
<dt>compile ()</dt> 
<dd>The top-level method called to compile the component. Returns the generated component class.</dd> 
<dt>named_block_types ()</dt> 
<dd>An arrayref of valid named block types: &quot;after&quot;, &quot;filter&quot;, &quot;method&quot;, etc. Add to this list if you want to create your own named blocks (i.e. blocks that take a name argument).</dd> 
<dt>output_class_footer ()</dt> 
<dd>Perl code to be added at the bottom of the class. Empty by default.</dd> 
<dt>output_class_header ()</dt> 
<dd>Perl code to be added at the top of the class, just after initialization of Moose, $m and other required pieces. By default it consults the class_header parameter.  <pre>    # Add to the top of every component class:
    #   use Modern::Perl;
    #   use JSON::XS qw(encode_json decode_json);
    #
    override 'output_class_header' =&gt; sub {
        return join( &quot;\n&quot;,
            super(),
            'use Modern::Perl;',
            'use JSON::XS qw(encode_json decode_json);' );
    };
    </pre> </dd> 
<dt>process_perl_code ($coderef)</dt> 
<dd>This method is called on each distinct piece of Perl code in the component. <i></i><i>$coderef</i><i></i> is a reference to a string containing the code; the method can modify the code as desired. See Mason::Plugin::DollarDot for a sample usage.</dd> 
<dt>unnamed_block_types ()</dt> 
<dd>An arrayref of valid unnamed block types: &quot;args&quot;, &quot;class&quot;, &quot;init&quot;, etc. Add to this list if you want to create your own unnamed blocks.</dd> 
<dt>valid_flags ()</dt> 
<dd>An arrayref of valid flags: contains only &quot;extends&quot; at time of writing. Add to this list if you want to create your own flags.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
