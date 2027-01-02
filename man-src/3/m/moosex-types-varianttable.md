---
title: "MooseX::Types::VariantTable(3)"
name: "moosex-types-varianttable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-varianttable/"
description: "MooseX::Types::VariantTable – Type constraint based variant table"
---

<p>MooseX::Types::VariantTable – Type constraint based variant table</p> <h2>SYNOPSIS</h2>
<pre><code>    # see also MooseX::Types::VariantTable::Declare for a way to
    # declare variant table based methods
        use MooseX::Types::VariantTable;
    my $dispatch_table = MooseX::Types::VariantTable-&gt;new(
        variants =&gt; [
            { type =&gt; "Foo", value =&gt; \&amp;foo_handler },
            { type =&gt; "Bar", value =&gt; \&amp;bar_handler },
            { type =&gt; "Item", value =&gt; \&amp;fallback },
        ],
    );
    # look up the correct handler for $thingy based on the type constraints it passes
    my $entry = $dispatch_table-&gt;find_variant($thingy);
    # or use the 'dispatch' convenience method if the entries are code refs
    $dispatch_table-&gt;dispatch( $thingy, @args );</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a simple dispatch table based on Moose type constraints.</p>
<p>Subtypes will be checked before their parents, meaning that the order of the declaration does not matter.</p>
<p>This object is used internally by Moose::Meta::Method::VariantTable and MooseX::Types::VariantTable::Declare to provide primitive multi sub support.</p> <h2>ATTRIBUTES</h2> <h3>ambigious_match_callback</h3>
<p>A code reference that'll be executed when find_variant found more than one matching variant for a value. It defaults to something that simply croaks with an error message like this:</p>

<pre>  Ambiguous match %s
</pre>
<p>where %s contains a list of stringified types that matched.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
 
<dt>add_variant $type, $value</dt> 
<dd>Registers $type, such that $value will be returned by &quot;find_variant&quot; for items passing $type. <p>Subtyping is respected in the table.</p> </dd> 
<dt>find_variant $value</dt> 
<dd>Returns the registered value for the most specific type that $value passes.</dd> 
<dt>dispatch $value, @args</dt> 
<dd>A convenience method for when the registered values are code references. <p>Calls &quot;find_variant&quot; and if the result is a code reference, it will &quot;goto&quot; this code reference with the value and any additional arguments.</p> </dd> 
<dt>has_type $type</dt> 
<dd>Returns true if an entry for $type is registered.</dd> 
<dt>has_parent $type</dt> 
<dd>Returns true if a parent type of $type is registered.</dd>
</dl> <h2>TODO</h2>
<p>The meta method composes in multiple inheritence but not yet with roles due to extensibility issues with the role application code.</p>
<p>When Moose::Meta::Role can pluggably merge methods variant table methods can gain role composition.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>        Copyright (c) 2008 Yuval Kogman. All rights reserved
        This program is free software; you can redistribute
        it and/or modify it under the same terms as Perl itself.
</pre>
