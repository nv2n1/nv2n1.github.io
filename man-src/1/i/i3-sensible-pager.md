---
title: "i3-sensible-pager(1)"
name: "i3-sensible-pager"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-sensible-pager/"
description: "i3-sensible-pager – launches $PAGER with fallbacks"
---

<p>i3-sensible-pager – launches $PAGER with fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>i3-sensible-pager [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>i3-sensible-pager is used by i3-nagbar(1) when you click on the view button.</p>
<p>It tries to start one of the following (in that order):</p>

<p>•$PAGER</p>

<p>•less</p>

<p>•most</p>

<p>•w3m</p>

<p>•i3-sensible-editor(1)</p>
<p>Please don’t complain about the order: If the user has any preference, they will have $PAGER set.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
