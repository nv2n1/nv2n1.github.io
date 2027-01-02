---
title: "HTML::Widget::Accessor(3)"
name: "html-widget-accessor"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-accessor/"
description: "HTML::Widget::Accessor – Accessor Class"
---

<p>HTML::Widget::Accessor – Accessor Class</p> <h2>SYNOPSIS</h2>
<pre><code>    use base 'HTML::Widget::Accessor';</code></pre><h2>DESCRIPTION</h2>
<p>Accessor Class.</p> <h2>METHODS</h2> <h3>attributes</h3> <h3>attrs</h3>
<p>Arguments: %attributes</p>
<p>Arguments: \%attributes</p>
<p>Return Value: $self</p>
<p>Arguments: none</p>
<p>Return Value: \%attributes</p>
<p>Accepts either a list of key/value pairs, or a hash-ref.</p>

<pre>    $w-&gt;attributes( $key =&gt; $value );
    $w-&gt;attributes( { $key =&gt; $value } );
</pre>
<p>Returns the object reference, to allow method chaining.</p>
<p>As of v1.10, passing a hash-ref no longer deletes current attributes, instead the attributes are added to the current attributes hash.</p>
<p>This means the attributes hash-ref can no longer be emptied using &quot;$w-&quot;attributes( { } );&gt;. Instead, you may use &quot;%{ $w-&quot;attributes } = ();&gt;.</p>
<p>As a special case, if no arguments are passed, the return value is a hash-ref of attributes instead of the object reference. This provides backwards compatibility to support:</p>

<pre>    $w-&gt;attributes-&gt;{key} = $value;
</pre>
<p>&quot;attrs&quot; is an alias for &quot;attributes&quot;.</p> <h3>mk_attr_accessors</h3>
<p>Arguments: @names</p>
<p>Return Value: @names</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
