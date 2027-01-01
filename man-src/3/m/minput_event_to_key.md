---
title: "minput_event_to_key(3)"
name: "minput_event_to_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_event_to_key/"
description: "minput_event_to_key –"
---

<p>minput_event_to_key –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol minput_event_to_key (MFrame * frame, void * event)</code></pre><h2>DESCRIPTION</h2>
<p>Convert an event to an input key. The <b>minput_event_to_key()</b> function returns the input key corresponding to event <b>event</b> on <b>frame</b> by a window system dependent manner.</p>
<p>In the m17n-X library, <b>event</b> must be a pointer to the structure XKeyEvent, and it is handled as below.</p>
<p>At first, the keysym name of <b>event</b> is acquired by the function XKeysymToString. Then, the name is modified as below.</p>
<p>If the name is one of 'a' .. 'z' and <b>event</b> has a Shift modifier, the name is converted to 'A' .. 'Z' respectively, and the Shift modifier is cleared.</p>
<p>If the name is one byte length and <b>event</b> has a Control modifier, the byte is bitwise anded by 0x1F and the Control modifier is cleared.</p>
<p>If <b>event</b> still has modifiers, the name is preceded by 'S-' (Shift), 'C-' (Control), 'M-' (Meta), 'A-' (Alt), 'G-' (AltGr), 's-' (Super), and 'H-' (Hyper) in this order.</p>
<p>For instance, if the keysym name is 'a' and the event has Shift, Meta, and Hyper modifiers, the resulting name is 'M-H-A'.</p>
<p>At last, a symbol who has the name is returned.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
