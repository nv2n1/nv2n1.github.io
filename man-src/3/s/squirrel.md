---
title: "Squirrel(3)"
name: "squirrel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-squirrel/"
description: "Squirrel – Use Mouse, unless Moose is already loaded. (DEPRECATED)"
---

<p>Squirrel – Use Mouse, unless Moose is already loaded. (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Squirrel;
    has goggles =&gt; (
        is =&gt; "rw", 
    );</code></pre><h2>DEPRECATION</h2>
<p>&quot;Squirrel&quot; is deprecated. &quot;Any::Moose&quot; provides the same functionality, but better. :)</p> <h2>DESCRIPTION</h2>
<p>Moose and Squirrel are THE BEST FRIENDS, but if Moose isn't there Squirrel will hang out with Mouse as well.</p>
<p>When your own code doesn't actually care whether or not you use Moose or Mouse you can use either, and let your users decide for you.</p>
<p>This lets you run with minimal dependencies and have a faster startup, but if Moose is already in use you get all the benefits of using that (transformability, introspection, more opportunities for code reuse, etc).</p> <h2>SEE ALSO</h2>
<p>Any::Moose</p>
