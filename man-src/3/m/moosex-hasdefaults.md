---
title: "MooseX::HasDefaults(3)"
name: "moosex-hasdefaults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-hasdefaults/"
description: "MooseX::HasDefaults – default \"is\" to \"ro\" or \"rw\" for all attributes"
---

<p>MooseX::HasDefaults – default &quot;is&quot; to &quot;ro&quot; or &quot;rw&quot; for all attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Person;
    use Moose;
    use MooseX::HasDefaults::RO;
    has name =&gt; (
        isa =&gt; 'Str',
    );
    has age =&gt; (
        is  =&gt; 'rw',
        isa =&gt; 'Int',
        documentation =&gt; "Changes most years",
    );</code></pre><h2>DESCRIPTION</h2>
<p>The module MooseX::HasDefaults::RO defaults &quot;is&quot; to &quot;ro&quot;.</p>
<p>The module MooseX::HasDefaults::RW defaults &quot;is&quot; to &quot;rw&quot;.</p>
<p>If you pass a specific value to any &quot;has&quot;'s &quot;is&quot;, that overrides the default. If you do not want an accessor, pass &quot;is =&gt; undef&quot;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;sartak@gmail.com&quot;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>MooseX::AttributeDefaults</dt> 
<dd>This requires its users to be MOP savvy, and is a bit too much typing for the common case of defaulting &quot;is&quot;.</dd> 
<dt>MooseX::Attributes::Curried</dt> 
<dd>This solves a similar need by letting users create sugar functions. But people like &quot;has&quot;.</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 Infinity Interactive</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
