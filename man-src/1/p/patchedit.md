---
title: "patchedit(1)"
name: "patchedit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patchedit/"
description: "patchedit – Edit headers of a patch according to DEP3"
---

<p>patchedit – Edit headers of a patch according to DEP3</p> <h2>SYNOPSIS</h2>
<pre><code>patchedit [command] patchfile</code></pre><h2>DESCRIPTION</h2>
<p><b>patchedit</b> is a helper script for managing patch headers according to &lt;http://dep.debian.net/deps/dep3/&gt;.</p> <h2>COMMANDS</h2>
<dl> 
<dt><i>edit</i> (default)</dt> 
<dd>Opens <i>patchfile</i> in EDITOR (or VISUAL or sensible-editor) and</dd>
</dl> <ul> <li>checks all headers</li> <li>marks problems</li> <li>adds missing required headers with proposals for their values</li>
</ul> <p>If no command is given, <i>edit</i> is chosen automatically.</p> <dl> 
<dt><i>check</i></dt> 
<dd>Does a non-interactive check if the headers conform to DEP3. Prints the results (missing required headers, wrong values, ...) to stdout.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>patchfile</i> (required)</dt> 
<dd>The patch to work on.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f|--fix</b></dt> 
<dd>Tries to fix problems in the headers when editing/checking patches.</dd> 
<dt><b>-o|--optional</b></dt> 
<dd>Also add/print missing optional headers.</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Help output.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>patchedit</b> respects DEBEMAIL (or EMAIL) and DEBFULLNAME (for new Author or Reviewed-by headers).</p> <h2>NOTE</h2>
<p>This script is not pkg-perl specific. It should go into <i>devscripts</i> eventually.</p> <h2>TODO</h2>
<pre> * preserve the extra fields
 * preserve the order of the fields
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, Jozef Kutej &lt;jkutej@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
