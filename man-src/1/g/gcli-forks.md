---
title: "gcli-forks(1)"
name: "gcli-forks"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-forks/"
description: "gcli forks – Manage repository forks in git forges"
---

<p><code>gcli forks</code> – Manage repository forks in git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli forks</code></td> <td>[<var>forge-path</var>] [<code>-n</code> <var>n</var>] [<code>-y</code>] [<code>-s</code>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <var>actions...</var></td> </tr>
</table><table> <tr> <td><code>gcli forks</code></td> <td>[<var>forge-path</var>] <code>create</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-i</code> <var>target-owner</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli forks</code> to manage forks of other repositories in various <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitHub, GitLab and Gitea.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Operate on the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Operate on the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation. Assume yes.</dd> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-i</code>, <code>--into</code> <var>target-owner</var></dt> 
<dd>When forking a repository, this is the organisation or user the repository is forked into.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> forks. Setting <var>n</var> to -1 will fetch all forks. Default: 30. Note that on repositories with many forks fetching all forks can take a considerable amount of time and may result in rate limiting by the respective API.</dd>
</dl> <h2>ACTIONS</h2>
<p><var>actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>delete</code></dt> 
<dd>Delete the fork. You will be asked for confirmation unless you set <code>-y</code>. <p>The following flags can be specified:</p> <dl> 
<dt><code>-r</code>, <code>--repo</code></dt> 
<dd>See OPTIONS</dd> 
<dt><code>-o</code>, <code>--owner</code></dt> 
<dd>See OPTIONS</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before deleting the fork. See OPTIONS.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Clone vim/vim and fork it into your account:</p> <pre>$ git clone git@github.com:vim/vim
$ cd vim
$ gcli forks create --into &lt;myaccount&gt;</pre> <p>This will ask you if you want to add a remote to your fork. In case you accept the offer, the origin remote will be renamed to upstream and a new origin will be pointed at your newly created fork. You may also want to setup a .gcli file at the same time:</p> <pre>$ printf -- &quot;pr.upstream=vim/vim\npr.base=trunk\n&quot; &gt;&gt; .gcli</pre> <p>Delete your fork of the current repository without confirmation:</p> <pre>$ gcli forks -y delete</pre> <p>List forks of herrhotzenplotz/gcli on GitHub using the forge path shorthand:</p> <pre>$ gcli forks gh:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
