---
title: "mface_get_prop(3)"
name: "mface_get_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mface_get_prop/"
description: "mface_get_prop –"
---

<p>mface_get_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mface_get_prop (MFace * face, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of a face property. The <b>mface_get_prop()</b> function returns the value of the face property whose key is <b>key</b> in face <b>face</b>. <b>key</b> must be one of the followings:</p>

<pre>#Mforeground, #Mbackground, #Mvideomode, #Mhline, #Mbox,
#Mfoundry, #Mfamily, #Mweight, #Mstyle, #Mstretch, #Madstyle,
#Msize, #Mfontset, #Mratio, #Mhook_func, #Mhook_arg
</pre> <h2>RETURN VALUE</h2>
<p>The actual type of the returned value depends of <b>key</b>. See documentation of the above keys. If an error is detected, it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mface_put_prop()</b>, <b>mface_put_hook()</b></p> <h2>ERRORS</h2>
<p>MERROR_FACE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
