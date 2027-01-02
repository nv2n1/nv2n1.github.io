---
title: "WWW::Noss::Lynx(3)"
name: "www-noss-lynx"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-lynx/"
description: "WWW::Noss::Lynx – lynx interface"
---

<p>WWW::Noss::Lynx – lynx interface</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::Lynx qw(lynx_dump);
  my $dump = lynx_dump($html_file);
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::Lynx</b> is a module that provides an interface to the <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1) command for formatting HTML. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not exported automatically.</p>
<dl> 
<dt>$dump = lynx_dump($html, [ %param ])</dt> 
<dd>Dumps the HTML file $html using <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1)'s &quot;-dump&quot; option. Returns the formatted text. Dies on failure. <p>%param is an optional hash argument for providing additional parameters to lynx_dump(). The follow are a list of valid fields:</p> </dd>
</dl> <dl> 
<dt>width</dt> 
<dd>Line width to use for formatted text dump. Defaults to 80.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), noss</p>
