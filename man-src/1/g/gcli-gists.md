---
title: "gcli-gists(1)"
name: "gcli-gists"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-gists/"
description: "gcli gists – manage GitHub Gists"
---

<p><code>gcli gists</code> – manage GitHub Gists</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli gists</code></td> <td>[<code>-s</code>] [<code>-l</code>] [<code>-n</code> <var>n</var>] [<code>-u</code> <var>user</var>]</td> </tr>
</table><table> <tr> <td><code>gcli gists</code></td> <td><code>create</code> [<code>-d</code> <var>description</var>] [<code>-f</code> path] <var>gist-file-name</var></td> </tr>
</table><table> <tr> <td><code>gcli gists</code></td> <td><code>delete</code> [<code>-y</code>] <var>gist-id</var></td> </tr>
</table><table> <tr> <td><code>gcli gists</code></td> <td><code>get</code> <var>gist-id</var> <var>file-name</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli gists</code> to list, create, download or delete GitHub Gists. Without a subcommand specified, <code>gcli gists</code> will list Gists of the given or auto-detected user account.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-l</code>, <code>--long</code></dt> 
<dd>Print a long list instead of a short table.</dd> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-u</code>, <code>--user</code> <var>owner</var></dt> 
<dd>List Gists of the given user.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> gists. Setting <var>n</var> to -1 will fetch all gists. Default: 30. Note that on users with many gists fetching all gists can take a considerable amount of time and may result in rate limiting by the GitHub API.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Paste a new Gist. The following flags can be specified: <dl> 
<dt><code>-f</code>, <code>--file</code> file</dt> 
<dd>Read the content from the specified file instead of standard input.</dd> 
<dt><code>-d</code>, <code>--description</code> <var>description</var></dt> 
<dd>The description of the Gist to be created.</dd> </dl> </dd> 
<dt><code>delete</code></dt> 
<dd>Delete a Gist. The following options can be specified: <dl> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before deleting the Gist. Assume yes.</dd> </dl> </dd> 
<dt><code>get</code></dt> 
<dd>Download a file from a Gist. There are no options to this subcommand.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List neutaaaaan's Gists:</p> <pre>$ gcli gists -u neutaaaaan</pre> <p>Paste a new gist named foobar and read from foobar.txt:</p> <pre>$ gcli gists create foobar &lt; foobar.txt</pre> <p>Delete gist with id 3b546069d2856e6051bbe3c1080f1b5d:</p> <pre>$ gcli gists delete 3b546069d2856e6051bbe3c1080f1b5d</pre> <p>Print foobar.txt from Gist with id 3b546069d2856e6051bbe3c1080f1b5d into your pager:</p> <pre>$ gcli gists get 3b546069d2856e6051bbe3c1080f1b5d foobar.txt | $PAGER</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>This subcommand only works on GitHub. It is not implemented for GitLab, as GitLab snippets work differently.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
