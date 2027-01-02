---
title: "MooseX::Clone::Meta::Attribute::Trait::NoClone(3)"
name: "moosex-clone-meta-attribute-trait-noclone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-clone-meta-attribute-trait-noclone/"
description: "MooseX::Clone::Meta::Attribute::Trait::NoClone – A trait for attributes that should not be copied while cloning"
---

<p>MooseX::Clone::Meta::Attribute::Trait::NoClone – A trait for attributes that should not be copied while cloning</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(MooseX::Clone);
    has _some_special_thingy =&gt; (
        traits =&gt; [qw(NoClone)],
    );</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes certain values should not be carried over when cloning an object.</p>
<p>This attribute trait implements just that.</p> <h2>METHODS</h2>
<dl> 
<dt>clone_value</dt> 
<dd>If the &quot;init_arg&quot; param is set (that means an explicit value was given to &quot;clone&quot;) sets the attribute to that value. <p>Otherwise calls &quot;clear_value&quot; and &quot;initialize_instance_slot&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
