---
title: "i3-sensible-editor(1)"
name: "i3-sensible-editor"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-sensible-editor/"
description: "i3-sensible-editor – launches $EDITOR with fallbacks"
---

<p>i3-sensible-editor – launches $EDITOR with fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>i3-sensible-editor [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>i3-sensible-editor is used by i3-nagbar(1) when you click on the edit button.</p>
<p>It tries to start one of the following (in that order):</p>

<p>•$VISUAL</p>

<p>•$EDITOR</p>

<p>•nano</p>

<p>•nvim</p>

<p>•vim</p>

<p>•vi</p>

<p>•emacs</p>

<p>•pico</p>

<p>•qe</p>

<p>•mg</p>

<p>•jed</p>

<p>•gedit</p>

<p>•mcedit</p>

<p>•gvim</p>
<p>Please don’t complain about the order: If the user has any preference, they will have $VISUAL or $EDITOR set.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
