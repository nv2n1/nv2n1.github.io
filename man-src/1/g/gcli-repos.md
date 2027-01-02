---
title: "gcli-repos(1)"
name: "gcli-repos"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-repos/"
description: "gcli repos – Manage remote repositories on various git forges"
---

<p><code>gcli repos</code> – Manage remote repositories on various git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli repos</code></td> <td>[<code>-s</code>] [<code>-n</code> <var>n</var>] [<code>-o</code> <var>owner</var>] [<var>search-terms...</var>]</td> </tr>
</table><table> <tr> <td><code>gcli repos</code></td> <td><code>create</code> <code>-r</code> <var>name</var> [<code>-d</code> <var>description</var>] [<code>-p</code>]</td> </tr>
</table><table> <tr> <td><code>gcli repos</code></td> <td><code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var> <var>actions...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli repos</code> can be used to list, search or manage your own or an organisation's repositories on <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitHub, Gitea and GitLab.</p>
<p>With no actions given, <code>gcli repos</code> will list repositories, either of the through <code>-o</code> specified owner or, if omitted, your own.</p>
<p>When <var>search-terms...</var> have been specified, repos are instead searched for. To restrict the search to a specific owner, use <code>-o</code> <var>owner</var>.</p>
<p>With both owner and repository specified the given <var>actions...</var> are executed on the specified repository. See ACTIONS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Operate on the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Operate on the given repository. This option can only be used in combination with <code>-o</code> unless you are creating a repository.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation. Assume yes. Applies only to the <code>delete</code> action.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> repositories. Setting <var>n</var> to -1 will fetch all repositories. Default: 30. Note that on owners with many repositories fetching all of them can take a considerable amount of time and may result in rate limiting by the GitHub/GitLab API.</dd> 
<dt><code>-d</code>, <code>--description</code> <var>description</var></dt> 
<dd>Set the description of a repo to be created.</dd> 
<dt><code>-p</code>, <code>--private</code></dt> 
<dd>Create a private repo.</dd>
</dl> <h2>ACTIONS</h2>
<p><var>actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>delete</code> [<code>-y</code>]</dt> 
<dd>Delete the repository. You will be asked for confirmation unless you set <code>-y</code>.</dd> 
<dt><code>set-visibility</code> <var>level</var></dt> 
<dd>Change the visibility level of the repository. <var>level</var> may be one of: <dl> 
<dt>private</dt> 
<dd>Make the repository private.</dd> 
<dt>public</dt> 
<dd>Make the repository public.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>List your own repos:</p> <pre>$ gcli repos</pre> <p>List neutaaaaan's repositories:</p> <pre>$ gcli repos -o neutaaaaan</pre> <p>Delete vim/vim without confirmation:</p> <pre>$ gcli repos -o vim -r vim -y delete</pre> <p>Create a repository called emacs with a description and make it public:</p> <pre>$ gcli repos create -r emacs -d &quot;welcome to the holy church of emacs.&quot;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1), <a href="/docs/linux/man/1-emacs/">emacs</a>(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Currently it is only possible to create repositories for authenticated users thus it is impossible to create a repository in another organisations.</p>
<p>The Gitea backend doesn't yet support searching repositories of a given user:</p> <pre>$ gcli repos -o herrhotzenplotz foobar</pre> <p>This will error out indicating that this is not supported by gcli.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
