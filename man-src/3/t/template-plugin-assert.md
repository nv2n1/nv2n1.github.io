---
title: "Template::Plugin::Assert(3)"
name: "template-plugin-assert"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-assert/"
description: "Template::Plugin::Assert – trap undefined values"
---

<p>Template::Plugin::Assert – trap undefined values</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE assert %]
    # throws error if any undefined values are returned
    [% object.assert.method %]
    [% hash.assert.key %]
    [% list.assert.item %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin defines the &quot;assert&quot; virtual method that can be used to automatically throw errors when undefined values are used.</p>
<p>For example, consider this dotop:</p>

<pre>    [% user.name %]
</pre>
<p>If &quot;user.name&quot; is an undefined value then TT will silently ignore the fact and print nothing. If you &quot;USE&quot; the &quot;assert&quot; plugin then you can add the &quot;assert&quot; vmethod between the &quot;user&quot; and &quot;name&quot; elements, like so:</p>

<pre>    [% user.assert.name %]
</pre>
<p>Now, if &quot;user.name&quot; is an undefined value, an exception will be thrown:</p>

<pre>    assert error - undefined value for name
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
