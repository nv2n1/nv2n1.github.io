---
title: "WWW::Noss::Home(3)"
name: "www-noss-home"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-home/"
description: "WWW::Noss::Home – Find user's home directory"
---

<p>WWW::Noss::Home – Find user's home directory</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::Home qw(home);
  my $home = home;
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::Home</b> is a module that provides the home() subroutine for locating the running user's home directory. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not exported automatically.</p>
<dl> 
<dt>$home = <b>home()</b></dt> 
<dd>Returns the path to the running user's home directory. Dies on failure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>noss</p>
