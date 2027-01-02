---
title: "dpt-uscan(1)"
name: "dpt-uscan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-uscan/"
description: "dpt-uscan – a tiny wrapper around \"uscan\" and \"gbp import-orig\""
---

<p>dpt-uscan – a tiny wrapper around &quot;uscan&quot; and &quot;gbp import-orig&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>dpt uscan</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt uscan</b> calls <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1) and then <b>gbp import-orig</b> if a newer upstream version was downloaded.</p>
<p>It is similar to <b>dpt-import-orig</b>(1), but without the upstream repository integration.</p>
<p>Running <b>dpt uscan</b> is equivalent to</p>

<pre> % uscan
 % gbp import-orig upstream-tarball
</pre>
<p>with the location of the newly downloaded tarball detected from uscan's <b>--dehs</b> output, and therefore is not hardcoded to <i>../</i>, but depending on uscan's configuration.</p> <h2>SEE ALSO</h2>
<p><b>dpt-import-orig</b>(1), <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1), <b><a href="/docs/linux/man/5-devscripts-conf/">devscripts.conf</a></b>(5), <b>gbp-import-orig</b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2017 Damyan Ivanov dam@debian.org</dt> 

</dl>
<p>This program is free software, licensed under the same terms as perl.</p>
