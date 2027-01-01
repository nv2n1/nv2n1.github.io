---
title: "minput_save_config(3)"
name: "minput_save_config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_save_config/"
description: "minput_save_config –"
---

<p>minput_save_config –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int minput_save_config (void)</code></pre><h2>DESCRIPTION</h2>
<p>Save configurations in per-user customization file. The <b>minput_save_config()</b> function saves the configurations done so far in the current session into the per-user customization file.</p> <h2>RETURN VALUE</h2>  <p>If the operation was successful, 1 is returned. If the per-user customization file is currently locked, 0 is returned. In that case, the caller may wait for a while and try again. If the configuration file is not writable, -1 is returned. In that case, the caller may check the name of the file by calling <b>minput_config_file()</b>, make it writable if possible, and try again.</p> <h2>SEE ALSO</h2>
<p><b>minput_config_file()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
