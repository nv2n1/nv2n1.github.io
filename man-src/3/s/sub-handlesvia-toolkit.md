---
title: "Sub::HandlesVia::Toolkit(3)"
name: "sub-handlesvia-toolkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-toolkit/"
description: "Sub::HandlesVia::Toolkit – integration with OO frameworks for Sub::HandlesVia"
---

<p>Sub::HandlesVia::Toolkit – integration with OO frameworks for Sub::HandlesVia</p> <h2>DESCRIPTION</h2>
<p><b>This module is part of Sub::HandlesVia's internal API.</b> It is mostly of interest to people extending Sub::HandlesVia.</p>
<p>Detect what subclass of Sub::HandlesVia::Toolkit is suitable for a class:</p>

<pre>  my $toolkit = Sub::HandlesVia-&gt;detect_toolkit($class);
</pre>
<p>Extract handles_via information from a &quot;has&quot; attribute spec hash:</p>

<pre>  my $shvdata = $toolkit-&gt;clean_spec($class, $attrname, \%spec);
</pre>
<p>This not only returns the data that Sub::HandlesVia needs, it also cleans %spec so that it can be passed to a Moose-like &quot;has&quot; function without it complaining about unrecognized options.</p>

<pre>  $toolkit-&gt;install_delegations($shvdata) if $shvdata;
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
