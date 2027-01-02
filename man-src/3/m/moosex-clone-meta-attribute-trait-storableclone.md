---
title: "MooseX::Clone::Meta::Attribute::Trait::StorableClone(3)"
name: "moosex-clone-meta-attribute-trait-storableclone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-clone-meta-attribute-trait-storableclone/"
description: "MooseX::Clone::Meta::Attribute::Trait::StorableClone – The attribute trait for deeply cloning attributes using Storable"
---

<p>MooseX::Clone::Meta::Attribute::Trait::StorableClone – The attribute trait for deeply cloning attributes using Storable</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    # see MooseX::Clone
    has foo =&gt; (
        traits =&gt; [qw(StorableClone)],
        isa =&gt; "Something",
    );
    my $clone = $object-&gt;clone; # $clone-&gt;foo will equal Storable::dclone($object-&gt;foo)</code></pre><h2>DESCRIPTION</h2>
<p>This meta attribute trait provides a &quot;clone_value&quot; method, in the spirit of &quot;get_value&quot; and &quot;set_value&quot;. This allows clone methods such as the one in MooseX::Clone to make use of this per-attribute cloning behavior.</p> <h2>DERIVATION</h2>
<p>Deriving this role for your own cloning purposes is encouraged.</p>
<p>This will allow your fine grained cloning semantics to interact with MooseX::Clone in the RightX way.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>clone_only_objects</dt> 
<dd>Whether or not Data::Visitor should be used to clone arbitrary structures. Objects found in these structures will be cloned using clone_object_value. <p>If true then non object values will be copied over in shallow cloning semantics (shared reference).</p> <p>Defaults to false (all reference will be cloned).</p> </dd> 
<dt>clone_visitor_config</dt> 
<dd>A hash ref used to construct &quot;clone_visitor&quot;. Defaults to the empty ref. <p>This can be used to alter the cloning behavior for non object values.</p> </dd> 
<dt>clone_visitor</dt> 
<dd>The Data::Visitor::Callback object that will be used to clone. <p>It has an &quot;object&quot; handler that delegates to &quot;clone_object_value&quot; and sets &quot;tied_as_objects&quot; to true in order to deeply clone tied structures while retaining magic.</p> <p>Only used if &quot;clone_only_objects&quot; is false and the value of the attribute is not an object.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>clone_value $target, $proto, %args</dt> 
<dd>Clones the value the attribute encapsulates from $proto into $target.</dd> 
<dt>clone_value_data $value, %args</dt> 
<dd>Does the actual cloning of the value data by delegating to a &quot;clone&quot; method on the object if any. <p>If the object does not support a &quot;clone&quot; method an error is thrown.</p> <p>If the value is not an object then it will not be cloned.</p> <p>In the future support for deep cloning of simple refs will be added too.</p> </dd> 
<dt>clone_object_value $object, %args</dt> 
<dd>This is the actual workhorse of &quot;clone_value_data&quot;.</dd> 
<dt>clone_any_value $value, %args</dt> 
<dd>Uses &quot;clone_visitor&quot; to clone all non object values. <p>Called from &quot;clone_value_data&quot; if the value is not an object and &quot;clone_only_objects&quot; is false.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
