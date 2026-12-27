---
title: "lower(3)"
name: "lower"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lower/"
description: "lower – Change a window's position in the stacking order"
---

<p>lower – Change a window's position in the stacking order</p> <h2>SYNOPSIS</h2>
<p>lower window ?belowThis?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>If the <i>belowThis</i> argument is omitted then the command lowers <i>window</i> so that it is below all of its siblings in the stacking order (it will be obscured by any siblings that overlap it and will not obscure any siblings). If <i>belowThis</i> is specified then it must be the path name of a window that is either a sibling of <i>window</i> or the descendant of a sibling of <i>window</i>. In this case the <b>lower</b> command will insert <i>window</i> into the stacking order just below <i>belowThis</i> (or the ancestor of <i>belowThis</i> that is a sibling of <i>window</i>); this could end up either raising or lowering <i>window</i>.</p>
<p>All <b>toplevel</b> windows may be restacked with respect to each other, whatever their relative path names, but the window manager is not obligated to strictly honor requests to restack.</p> <h2>SEE ALSO</h2>
<p>raise</p> <h2>KEYWORDS</h2>
<p>lower, obscure, stacking order</p>
