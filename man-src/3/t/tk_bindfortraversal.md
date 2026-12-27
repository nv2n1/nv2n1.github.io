---
title: "tk_bindForTraversal(3)"
name: "tk_bindfortraversal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_bindfortraversal/"
description: "tk_menuBar, tk_bindForTraversal – Obsolete support for menu bars"
---

<p>tk_menuBar, tk_bindForTraversal – Obsolete support for menu bars</p> <h2>SYNOPSIS</h2>
<p>tk_menuBar frame ?menu menu ...?</p><p>tk_bindForTraversal arg arg ...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>These procedures were used in Tk 3.6 and earlier releases to help manage pulldown menus and to implement keyboard traversal of menus. In Tk 4.0 and later releases they are no longer needed. Stubs for these procedures have been retained for backward compatibility, but they have no effect. You should remove calls to these procedures from your code, since eventually the procedures will go away.</p>
<p>From Tk 8.0 onwards, you should instead construct your menubar as a normal <b>menu</b> and then attach it to the <b>toplevel</b> of your choice using the <b>-menu</b> option of that widget.</p> <h2>SEE ALSO</h2>
<p>menu(3tk), toplevel(3tk)</p> <h2>KEYWORDS</h2>
<p>keyboard traversal, menu, menu bar, post</p>
