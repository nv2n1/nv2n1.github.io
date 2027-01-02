---
title: "Tie::ToObject(3)"
name: "tie-toobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-toobject/"
description: "Tie::ToObject – Tie to an existing object."
---

<p>Tie::ToObject – Tie to an existing object.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Tie::ToObject;
        my $stolen = tied(%something);
        tie %something_else, 'Tie::ToObject', $stolen;</code></pre><h2>DESCRIPTION</h2>
<p>While &quot;tie&quot; in perldoc allows tying to an arbitrary object, the class in question must support this in it's implementation of &quot;TIEHASH&quot;, &quot;TIEARRAY&quot; or whatever.</p>
<p>This class provides a very tie constructor that simply returns the object it was given as it's first argument.</p>
<p>This way side effects of calling &quot;$object-&gt;TIEHASH&quot; are avoided.</p>
<p>This is used in Data::Visitor in order to tie a variable to an already existing object. This is also useful for cloning, when you want to clone the internal state object instead of going through the tie interface for that variable.</p> <h2>VERSION CONTROL</h2>
<p>This module is maintained using Darcs. You can get the latest version from &lt;http://nothingmuch.woobling.org/code&gt;, and use &quot;darcs send&quot; to commit changes.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>        Copyright (c) 2008 Yuval Kogman. All rights reserved
        This program is free software; you can redistribute
        it and/or modify it under the same terms as Perl itself.
</pre>
