---
title: "List::Util::XS(3)"
name: "list-util-xs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-util-xs/"
description: "List::Util::XS – Indicate if List::Util was compiled with a C compiler"
---

<p>List::Util::XS – Indicate if List::Util was compiled with a C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>    use List::Util::XS 1.20;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;List::Util::XS&quot; can be used as a dependency to ensure List::Util was installed using a C compiler and that the XS version is installed.</p>
<p>During installation $List::Util::XS::VERSION will be set to &quot;undef&quot; if the XS was not compiled.</p>
<p>Starting with release 1.23_03, Scalar-List-Util is <b>always</b> using the XS implementation, but for backwards compatibility, we still ship the &quot;List::Util::XS&quot; module which just loads &quot;List::Util&quot;.</p> <h2>SEE ALSO</h2>
<p>Scalar::Util, List::Util, List::MoreUtils</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
