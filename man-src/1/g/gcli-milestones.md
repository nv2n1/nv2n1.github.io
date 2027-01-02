---
title: "gcli-milestones(1)"
name: "gcli-milestones"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-milestones/"
description: "gcli milestones – List and manage milestones in various Git Forges"
---

<p><code>gcli milestones</code> – List and manage milestones in various Git Forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli milestones</code></td> <td>[<var>forge-path</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>]</td> </tr>
</table><table> <tr> <td><code>gcli milestones</code></td> <td>[<var>forge-path</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-i</code> <var>id</var>]</td> </tr>
</table><table> <tr> <td><code>gcli milestones</code></td> <td>[<var>forge-path</var>] <code>create</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <code>-t</code> <var>title</var> [<code>-d</code> <var>description</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gcli milestones</code> command can be used to work with milestones on various <a href="/docs/linux/man/1-git/">git</a>(1) forges. You can list, create, modify or delete milestones.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code>, <code>--id</code> <var>id</var></dt> 
<dd>Operate on a milestone with the given <var>id</var>.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Work with milestones on a repository of the given <var>owner</var>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Work with milestones on the given <var>repository</var>.</dd> 
<dt><code>-t</code>, <code>--title</code> <var>title</var></dt> 
<dd>Create a milestone with the given <var>title</var>. This option is mandatory when creating a milestone.</dd> 
<dt><code>-d</code>, <code>--description</code> <var>description</var></dt> 
<dd>Create the milestone with the given <var>description</var>.</dd>
</dl> <h2>ACTIONS</h2>
<p>When operating on a single milestone you may use one or more of the following actions:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Print both general status info and a list of issues related to the given milestone.</dd> 
<dt><code>status</code></dt> 
<dd>Print general metadata and information about the milestone.</dd> 
<dt><code>issues</code></dt> 
<dd>Print a list of issues attached to the milestone.</dd> 
<dt><code>delete</code></dt> 
<dd>Delete this milestone.</dd> 
<dt><code>open</code></dt> 
<dd>Open this milestone in a web browser.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of milestones for the current auto-detected forge:</p> <pre>$ gcli milestones</pre> <p>Print details about the milestone with the ID 42:</p> <pre>$ gcli milestones -i 42 status</pre> <p>Create a new milestone with the title foobar:</p> <pre>$ gcli milestones create -t foobar</pre> <p>Delete milestone number 420 in vim/vim on GitHub:</p> <pre>$ gcli -t github milestones -i 420 delete</pre> <p>List milestones in herrhotzenplotz/gcli on GitHub using the forge path shorthand:</p> <pre>$ gcli milestones gh:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>The delete subcommand deletes the milestone without asking for confirmation.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
