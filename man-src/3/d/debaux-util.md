---
title: "DebAux::Util(3)"
name: "debaux-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debaux-util/"
description: "DebAux::Util – utility functions for scripts of the debaux suite"
---

<p>DebAux::Util – utility functions for scripts of the debaux suite</p> <h2>SYNOPSIS</h2>
<pre><code>  use DebAux::Util;
  DebAux::Util::mkdir ('/path/to/a/directory');
  DebAux::Util::remove ('/path/to/a/directory');
  DebAux::Util::architecture ();</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides utility functions for scripts of the debaux suite.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>mkdir <i>directory</i></dt> 
<dd>Creates <i>directory</i> and any missing parent directories.</dd> 
<dt>remove <i>directory</i></dt> 
<dd>Removes recursively <i>directory</i> in the way <i>rm -rf</i> would do.</dd> 
<dt>architecture</dt> 
<dd>Returns current architecture.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;</p> <h2>LICENSE</h2>
<p>DebAux::Util comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to redistribute and modify it under the terms of the GNU General Public License.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001,2005,2010 Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;.</p>
