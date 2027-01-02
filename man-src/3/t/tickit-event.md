---
title: "Tickit::Event(3)"
name: "tickit-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-event/"
description: "\"Tickit::Event\" – event information structures"
---

<p>&quot;Tickit::Event&quot; – event information structures</p> <h2>DESCRIPTION</h2>
<p>When event handlers bound to Tickit::Term or Tickit::Window instances are invoked they receive an object instance to contain information about the event. Details of the event can be accessed as via accessor methods on these instances.</p> <h2>ACCESSORS</h2>
<p>The following methods are shared between &quot;Tickit::Event::Key&quot; and &quot;Tickit::Event::Mouse&quot; instances.</p> <h3>mod_is_alt</h3> <h3>mod_is_ctrl</h3> <h3>mod_is_shift</h3>
<p>Convenient shortcuts to tests on the &quot;mod&quot; bitmask to test if each of the modifiers is set.</p> <h2>Tickit::Event::Expose</h2> <h3>rb</h3>
<p>The Tickit::RenderBuffer instance containing the buffer for this redraw cycle.</p> <h3>rect</h3>
<p>A Tickit::Rect instance containing the region of the window that needs repainting.</p> <h2>Tickit::Event::Focus</h2> <h3>type</h3>
<p>This accessor has two forms of operation.</p>
<p>The new behaviour is that it returns a dualvar giving the focus event type as an integer or a string event name (&quot;in&quot; or &quot;out&quot;). This behaviour is selected if the method is invoked with any true value as an argument.</p>
<p>The legacy behaviour is that it returns a simple boolean giving the focus direction; 1 for in, 0 for out. This legacy behaviour will be removed in a later version.</p> <h3>win</h3>
<p>The child Tickit::Window instance for child-focus notify events.</p> <h2>Tickit::Event::Key</h2> <h3>type</h3>
<p>A dualvar giving the key event type as an integer or string event name (&quot;text&quot; or &quot;key&quot;).</p> <h3>str</h3>
<p>A string containing the key event string.</p> <h3>mod</h3>
<p>An integer bitmask indicating the modifier state.</p> <h2>Tickit::Event::Mouse</h2> <h3>type</h3>
<p>A dualvar giving the mouse event type as an integer or string event name (&quot;press&quot;, &quot;drag&quot;, &quot;release&quot; or &quot;wheel&quot;).</p> <h3>button</h3>
<p>An integer for non-wheel events or a dualvar for wheel events giving the wheel direction (&quot;up&quot; or &quot;down&quot;).</p> <h3>line</h3> <h3>col</h3>
<p>Integers giving the mouse position.</p> <h3>mod</h3>
<p>An integer bitmask indicating the modifier state.</p> <h2>Tickit::Event::Resize</h2> <h3>lines</h3> <h3>cols</h3>
<p>Integers giving the new size.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
