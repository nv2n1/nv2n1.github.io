---
title: "X11::XCB::Atom(3)"
name: "x11-xcb-atom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-xcb-atom/"
description: "X11::XCB::Atom – wraps an X11 atom"
---

<p>X11::XCB::Atom – wraps an X11 atom</p> <h2>METHODS</h2> <h3>exists</h3>
<p>Returns whether this atom actually exists. If the id of the atom has not been requested before, this generates a round-trip to the x server. This is very likely, as <b>id()</b> dies if the atom does not exist.</p>
