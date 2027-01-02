---
title: "gcli-snippets(1)"
name: "gcli-snippets"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-snippets/"
description: "gcli snippets – manage GitLab snippets"
---

<p><code>gcli snippets</code> – manage GitLab snippets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli snippets</code></td> <td>[<code>-l</code>] [<code>-s</code>] [<code>-n</code> <var>n</var>]</td> </tr>
</table><table> <tr> <td><code>gcli snippets</code></td> <td><code>delete</code> <var>snippet-id</var></td> </tr>
</table><table> <tr> <td><code>gcli snippets</code></td> <td><code>get</code> <var>snippet-id</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli snippets</code> to list, create, download or delete GitLab snippets. Without a subcommand specified, <code>gcli snippets</code> will list all of your own snippets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-l</code>, <code>--long</code></dt> 
<dd>Print a long list instead of a short table.</dd> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> snippets. Setting <var>n</var> to -1 will fetch all snippets. Default: 30. Note that on users with many snippets fetching all snippets can take a considerable amount of time and may result in rate limiting by the GitLab API.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>delete</code></dt> 
<dd>Delete a snippet.</dd> 
<dt><code>get</code></dt> 
<dd>Fetch the raw contents of the snippet.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all of your snippets:</p> <pre>$ gcli -t gitlab snippets</pre> <p>Delete snippet with id 69420:</p> <pre>$ gcli -t gitlab snippets delete 69420</pre> <p>Print snippet with id 69420 into your pager:</p> <pre>$ gcli -t gitlab snippets get 69420 | $PAGER</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<ul> <li>This subcommand only works on GitLab. It is not implemented for GitHub, as GitHub Gists work differently.</li> <li>Creating snippets is currently unimplemented.</li> <li>There is no <code>-y</code> flag to ask the user whether he is sure about deleting a snippet.</li>
</ul>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
