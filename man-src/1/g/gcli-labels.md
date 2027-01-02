---
title: "gcli-labels(1)"
name: "gcli-labels"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-labels/"
description: "gcli labels – Manage ticket labels in git forges"
---

<p><code>gcli labels</code> – Manage ticket labels in git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli labels</code></td> <td>[<var>forge-path</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>]</td> </tr>
</table><table> <tr> <td><code>gcli labels</code></td> <td>[<var>forge-path</var>] <code>create</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <code>-d</code> <var>description</var> <code>-n</code> <var>name</var> <code>-c</code> <var>colour</var></td> </tr>
</table><table> <tr> <td><code>gcli labels</code></td> <td>[<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <code>-i</code> <var>name</var> <var>actions...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli labels</code> to list, create, edit or delete labels for Pull Requests/Merge Requests and issues in repositories in various git forges such as GitHub, GitLab and Gitea. Without any action specified, <code>gcli labels</code> will list all defined labels in the given or auto-detected repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Work in the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Work in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-i</code>, <code>--name</code> <var>name</var></dt> 
<dd>Execute actions on the label identified by <var>name</var>.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Create a new label in the given or auto-detected repository. <p>The following flags must be specified:</p> <dl> 
<dt><code>-n</code>, <code>--name</code> <var>name</var></dt> 
<dd>Set the short name of the label to the given <var>name</var>.</dd> 
<dt><code>-d</code>, <code>--description</code> <var>description</var></dt> 
<dd>Set the description of the label to the given <var>text</var>. Note that on GitHub this field may only consist of up to 150 characters.</dd> 
<dt><code>-c</code>, <code>--colour</code> <var>code</var></dt> 
<dd>Set the colour of the label to the given <var>code</var>. <var>code</var> is expected to be a 6 digit hexadecimal RGB colour code.</dd> </dl> </dd>
</dl> <h2>ACTIONS</h2>
<p>When given a specific label with <code>-i</code> you can execute one or more of the following actions:</p>
<dl> 
<dt><code>status</code></dt> 
<dd>Print a short summary about the label.</dd> 
<dt><code>name</code> <var>new-name</var></dt> 
<dd>Change the name of the to the given <var>new-name</var>.</dd> 
<dt><code>description</code> <var>new-description</var></dt> 
<dd>Change the description of the label to <var>new-description</var>. You should wrap the description in quotes in case it contains spaces.</dd> 
<dt><code>colour</code> <var>hexcolour</var></dt> 
<dd>Change the colour of the label to the six-digit hexadecmial RGB colour code <var>hexcolour</var>.</dd> 
<dt><code>delete</code></dt> 
<dd>Delete the given label.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of all labels in the current project:</p> <pre>$ gcli labels</pre> <p>Create a new label called ‘bug’ with a description ‘Something is not working as expected’ and give it a red colour:</p> <pre>$ gcli labels create \
		--name bug \
		--description &quot;Something is not working as expected&quot; \
		--colour FF0000</pre> <p>Delete the label ‘foobar’ in herrhotzenplotz/gcli and use the configured account ‘gitlab’:</p> <pre>$ gcli -a gitlab labels -o herrhotzenplotz -r gcli -i foobar delete</pre> <p>List labels in herrhotzenplotz/gcli on GitLab using the forge path shorthand:</p> <pre>$ gcli labels gl:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>The delete subcommand should ask for confirmation and have a flag to override this behaviour.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
