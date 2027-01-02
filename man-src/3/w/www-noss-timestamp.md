---
title: "WWW::Noss::Timestamp(3)"
name: "www-noss-timestamp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-timestamp/"
description: "WWW::Noss::Timestamp – Parse timestamps"
---

<p>WWW::Noss::Timestamp – Parse timestamps</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::Timestamp;
  my $epoch = WWW::Noss::Timestamp-&gt;rfc3339(
    '2025-07-12T00:23:00Z'
  );
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::Timestamp</b> is a module that provides methods for parsing various timestamp formats used by RSS and Atom feeds. This is a private module, please consult the <b>noss</b>(1) manual for user documentation.</p> <h2>METHODS</h2>
<p>Each method is invoked as a class method. Methods will return the timestamp's seconds since the Unix epoch or &quot;undef&quot; on failure.</p>
<dl> 
<dt>$epoch = WWW::Noss::Timestamp-&gt;mail($str)</dt> 
<dd>Parse RFC2822/822 timestamps, used by RSS feeds. This is a lenient parser that is capable of parsing some non-standard timestamps.</dd> 
<dt>$epoch = WWW::Noss::Timestamp-&gt;rfc3339($str)</dt> 
<dd>Parse RFC3339 timestamps, used by Atom feeds.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>noss</p>
