---
title: "Sisimai::Lhost::mFILTER(3)"
name: "sisimai-lhost-mfilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-mfilter/"
description: "Sisimai::Lhost::mFILTER – bounce mail decoder class for Digital Arts m-FILTER <https://www.daj.jp/bs/mf/>."
---

<p>Sisimai::Lhost::mFILTER – bounce mail decoder class for Digital Arts m-FILTER &lt;https://www.daj.jp/bs/mf/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::mFILTER;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::mFILTER&quot; decodes a bounce email which created by Digital Arts m-FILTER &lt;https://www.daj.jp/bs/mf/&gt;. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::mFILTER-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See Sisimai::Message for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
