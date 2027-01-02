---
title: "PDL::Graphics::TriD::ButtonControl(3)"
name: "pdl-graphics-trid-buttoncontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-buttoncontrol/"
description: "PDL::Graphics::TriD::ButtonControl – default event handler subroutines"
---

<p>PDL::Graphics::TriD::ButtonControl – default event handler subroutines</p> <h2>FUNCTIONS</h2> <h3><b>new()</b></h3>
<p>Bless an oject into the class ButtonControl, expects the associated Window object to be supplied as an argument.</p>
<p>The ButtonControl class is a base class which all TriD event controllers should inherit from. By itself it does not do much. It defines ButtonPress and ButtonRelease functions which are expected by the Event loop.</p> <h3>mouse_moved</h3>
<p>A do-nothing function to prevent errors if not defined in a subclass</p> <h3>ButtonRelease</h3>
<p>A do nothing function to prevent errors if not defined in a subclass</p> <h3>ButtonPress</h3>
<p>Activates the viewport the mouse is inside when pressed</p> <h3>set_wh</h3>
<p>Define the width and Height of the window for button control</p>
