---
title: "cadrop(1)"
name: "cadrop"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cadrop/"
description: "cadrop – Capability Ambient Drop"
---

<p>cadrop – Capability Ambient Drop</p> <h2>SYNOPSIS</h2>
<pre><code>cadrop [ capability_list [ command [ args ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Cadrop allows users to drop (ambient) capabilities.</p>
<p>Cadrop launches the command indicated as a parameter ($SHELL if omitted) dropping all the capabilities listed in the capability_list.</p>
<p>If the capability_list is also omitted or it matches one of the string &quot;all&quot; or &quot;-&quot;, cadrop drops all the capabilities.</p>
 <h2>SEE ALSO</h2>
<p><b>cado</b>(1), <b>caprint</b>(1), <b>scado</b>(1), <b>cado.conf</b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
