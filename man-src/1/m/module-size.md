---
title: "module-size(1)"
name: "module-size"
section: "1"
letter: "m"
url: "/docs/linux/man/1-module-size/"
description: "module-size – Spit out estimated size of module code."
---

<p>module-size -- Spit out estimated size of module code.</p> <h2>SYNOPSIS</h2>
<pre><code>    module-size Some::Module::Name [ Other::Module ]</code></pre><h2>DESCRIPTION</h2>
<p>Reports the process size after 'use'ing a module. If more than one module name is provided, the modules are included in order, allowing you to compare (for example) the incremental effect of adding other modules to an existing application.</p> <h2>SEE ALSO</h2>
<p>Memory::Usage,</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright 2010 Dave O'Neill.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
