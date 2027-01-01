---
title: "minput_open_im(3)"
name: "minput_open_im"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_open_im/"
description: "minput_open_im –"
---

<p>minput_open_im –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MInputMethod* minput_open_im (MSymbol language, MSymbol name, void * arg)</code></pre><h2>DESCRIPTION</h2>
<p>Open an input method. The <b>minput_open_im()</b> function opens an input method whose language and name match <b>language</b> and <b>name</b>, and returns a pointer to the input method object newly allocated.</p>
<p>This function at first decides a driver for the input method as described below.</p>
<p>If <b>language</b> is not <b>Mnil</b>, the driver pointed by the variable <b>minput_driver</b> is used.</p>
<p>If <b>language</b> is <b>Mnil</b> and <b>name</b> has the property <b>Minput_driver</b>, the driver pointed to by the property value is used to open the input method. If <b>name</b> has no such a property, NULL is returned.</p>
<p>Then, the member <b>MInputDriver::open_im()</b> of the driver is called. <br/>
</p>
<p><b>arg</b> is set in the member arg of the structure <b>MInputMethod</b> so that the driver can refer to it.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
