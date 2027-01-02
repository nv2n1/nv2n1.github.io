---
title: "gcli-comment(1)"
name: "gcli-comment"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-comment/"
description: "gcli comment – Comment on tickets in git forges"
---

<p><code>gcli comment</code> – Comment on tickets in git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli comment</code></td> <td>[<var>forge-path</var>] [<code>-y</code>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-i</code> <var>issue</var> | <code>-p</code> <var>PR</var>] [<code>-R</code> <var>comment</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli comment</code> can be used to add comments in the discussion under issues and pull requests on <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitHub, GitLab and Gitea. Note that PRs are treated as issues on GitHub and Gitea, making the <code>-i</code> and <code>-p</code> flags exchangeable without changing the overall effect of creating the comment. <code>gcli comment</code> will open an editor, either specified in your environment through <code>EDITOR</code> or the one set in your global config file to enter the comment. See gcli(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Comment in the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Comment in the given repository. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before submitting the comment. Assume yes.</dd> 
<dt><code>-i</code>, <code>--issue</code> <var>issue</var></dt> 
<dd>Create the comment under issue <var>#issue</var>.</dd> 
<dt><code>-p</code>, <code>--pull</code> <var>pr</var></dt> 
<dd>Create the comment under PR <var>#pr</var>.</dd> 
<dt><code>-R</code>, <code>--in-reply-to</code> <var>comment</var></dt> 
<dd>Create a reply to the comment with ID <var>comment</var>. This will put the refenced comment prefixed with “&gt; ” into the response file for you to edit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Comment under PR #11 in the upstream repository:</p> <pre>$ gcli comment -p 11</pre> <p>Comment under issue 1 in herrhotzenplotz/gcli:</p> <pre>$ gcli comment -o herrhotzenplotz -r gcli -i 1</pre> <p>Comment under issue 1 in herrhotzenplotz/gcli on GitLab using the forge path shorthand:</p> <pre>$ gcli comment gl:herrhotzenplotz/gcli -i 1</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1), gcli-issues(1), gcli-pulls(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>There is no way to preview the markdown markup, however you can input markdown which will be rendered on the remote site.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
