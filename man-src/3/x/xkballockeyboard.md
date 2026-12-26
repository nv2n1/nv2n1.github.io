---
title: "xkballockeyboard(3)"
name: "xkballockeyboard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballockeyboard/"
description: "XkbAllocKeyboard – Creates a keyboard description from scratch"
---

<p>XkbAllocKeyboard – Creates a keyboard description from scratch</p> <h2>SYNOPSIS</h2>
<pre><code>XkbDescRec XkbAllocKeyboard (void);</code></pre><h2>DESCRIPTION</h2>
<p>Applications seldom need to directly allocate a keyboard description; calling <i>XkbGetKeyboard</i> usually suffices. In the event you need to create a keyboard description from scratch, however, use <i>XkbAllocKeyboard</i> rather than directly calling <i>malloc.</i></p>
<p>If <i>XkbAllocKeyboard</i> fails to allocate the keyboard description, it returns NULL. Otherwise, it returns a pointer to an empty keyboard description structure. The <i>device_spec</i> field will have been initialized to XkbUseCoreKbd. You may then either fill in the structure components or use Xkb functions to obtain values for the structure components from a keyboard device.</p> <h2>SEE ALSO</h2>
<p><b>malloc</b>(3F), <b>XkbUseCoreKbd</b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyboard/">XkbGetKeyboard</a></b>(3)</p>
