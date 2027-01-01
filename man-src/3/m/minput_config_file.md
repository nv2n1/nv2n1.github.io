---
title: "minput_config_file(3)"
name: "minput_config_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_config_file/"
description: "minput_config_file –"
---

<p>minput_config_file –</p>

 <h2>SYNOPSIS</h2>
<pre><code>char* minput_config_file (void)</code></pre><h2>DESCRIPTION</h2>
<p>Get the name of per-user customization file. The <b>minput_config_file()</b> function returns the absolute path name of per-user customization file into which <b>minput_save_config()</b> save configurations. It is usually config.mic under the directory ${HOME}/.m17n.d (${HOME} is user's home directory). It is not assured that the file of the returned name exists nor is readable/writable. If <b>minput_save_config()</b> fails and returns -1, an application program might check the file, make it writable (if possible), and try <b>minput_save_config()</b> again.</p> <h2>RETURN VALUE</h2>  <p>This function returns a string. As the string is kept in the library, the caller must not modify nor free it.</p> <h2>SEE ALSO</h2>
<p><b>minput_save_config()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
