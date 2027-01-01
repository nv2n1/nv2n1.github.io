---
title: "minput_reset_ic(3)"
name: "minput_reset_ic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_reset_ic/"
description: "minput_reset_ic –"
---

<p>minput_reset_ic –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void minput_reset_ic (MInputContext * ic)</code></pre><h2>DESCRIPTION</h2>
<p>Reset an input context. The <b>minput_reset_ic()</b> function resets input context <b>ic</b> by calling a callback function corresponding to <b>Minput_reset</b>. It resets the status of <b>ic</b> to its initial one. As the current preedit text is deleted without commitment, if necessary, call <b>minput_filter()</b> with the arg <b>key</b> <b>Mnil</b> to force the input method to commit the preedit in advance.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
