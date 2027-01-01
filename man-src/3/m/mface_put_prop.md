---
title: "mface_put_prop(3)"
name: "mface_put_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mface_put_prop/"
description: "mface_put_prop –"
---

<p>mface_put_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mface_put_prop (MFace * face, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Set a value of a face property. The <b>mface_put_prop()</b> function assigns <b>val</b> to the property whose key is <b>key</b> in face <b>face</b>. <b>key</b> must be one the followings:</p>

<pre>#Mforeground, #Mbackground, #Mvideomode, #Mhline, #Mbox,
#Mfoundry, #Mfamily, #Mweight, #Mstyle, #Mstretch, #Madstyle,
#Msize, #Mfontset, #Mratio, #Mhook_func, #Mhook_arg
</pre><p><br/>
<br/> Among them, font related properties (<b>Mfoundry</b> through <b>Msize</b>) are used as the default values when a font in the fontset of <b>face</b> does not specify those values.</p><p>The actual type of the returned value depends of <b>key</b>. See documentation of the above keys.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mface_put_prop()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mface_get_prop()</b></p> <h2>ERRORS</h2>
<p>MERROR_FACE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
