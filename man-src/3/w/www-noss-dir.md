---
title: "WWW::Noss::Dir(3)"
name: "www-noss-dir"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-dir/"
description: "WWW::Noss::Dir – dir subroutine"
---

<p>WWW::Noss::Dir – dir subroutine</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::Dir qw(dir);
  my @files = dir('/');
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::Dir</b> is a module that provides the dir(), subroutine, which returns a list of files present in the given directory. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not exported automatically.</p>
<dl> 
<dt>@files = dir($dir, [ %param ])</dt> 
<dd>Returns a list of files present in the directory $dir. %param is an optional argument of additional parameters. <p>The following are valid fields in %param:</p> </dd>
</dl> <dl> 
<dt>hidden</dt> 
<dd>Boolean determining whether to include hidden files or not. Defaults to false.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>noss</p>
