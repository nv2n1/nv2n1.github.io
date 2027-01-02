---
title: "gcli-api(1)"
name: "gcli-api"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-api/"
description: "gcli api – Perform API Calls to Git Forges and retrieve results"
---

<p><code>gcli api</code> – Perform API Calls to Git Forges and retrieve results</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli api</code></td> <td>[<code>-a</code>] <var>path</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gcli api</code> is used to debug API calls. It will auto-detect the current forge and perform a request to its REST API. The response is printed to stdout. The API base URL is automatically prepended to the given <var>path</var>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Fetch all pages of data (follow the pagination link).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Fetch all pages of data from the issues endpoint of the gcli project. Dump the data into /tmp/foo and be verbose. This will print the queries that are performed to stderr:</p> <pre>$ gcli -v api -a /projects/herrhotzenplotz%2Fgcli/issues &gt;/tmp/foo</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
