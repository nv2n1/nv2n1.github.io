---
title: "gcli-issues(1)"
name: "gcli-issues"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-issues/"
description: "gcli issues – Manage issues in various git forges"
---

<p><code>gcli issues</code> – Manage issues in various git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli issues</code></td> <td>[<var>forge-path</var>] [<code>-n</code> <var>n</var>] [<code>-a</code>] [<code>-s</code>] [<code>-A</code> <var>author</var>] [<code>-L</code> <var>label</var>] [<code>-M</code> <var>milestone</var>] [<code>-S</code> <var>assignee</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<var>search-query</var>]</td> </tr>
</table><table> <tr> <td><code>gcli issues</code></td> <td>[<var>forge-path</var>] <code>-i</code> <var>issue</var> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <var>actions...</var></td> </tr>
</table><table> <tr> <td><code>gcli issues</code></td> <td>[<var>forge-path</var>] <code>create</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-y</code>] [<code>-T</code> <var>template-file</var>] [<var>issue-title</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli issues</code> to search, list, create, edit or delete issues in repositories in various <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitHub, GitLab and Gitea. Without any action specified, <code>gcli issues</code> will list issues in the given or auto-detected repository.</p>
<p>On Bugzilla one can use the quick-search syntax in the <var>search-query</var> to make more fine-grained searches. See SEE ALSO and EXAMPLES for more information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>List issues in the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>List issues in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-a</code></dt> 
<dd>List issues disregarding their state. This will list closed issues as well. Cannot be combined with actions. This does not affect the <code>-n</code> option.</dd> 
<dt><code>-A</code>, <code>--author</code> <var>user</var></dt> 
<dd>Only list issues authored by the given user.</dd> 
<dt><code>-L</code>, <code>--label</code> <var>label</var></dt> 
<dd>Filter issues by the given label. This option may only be specified once.</dd> 
<dt><code>-M</code>, <code>--milestone</code> <var>milestone</var></dt> 
<dd>Filter issues by the given milestone. This option may only be specified once.</dd> 
<dt><code>-S</code>, <code>--assignee</code> <var>assignee</var></dt> 
<dd>Filter issues by the given assignee. This option may only be specified once.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> issues. Setting <var>n</var> to -1 will fetch all issues. Default: 30. Note that on large repositories fetching all issues can take a considerable amount of time and may result in rate limiting by the respective API. See CAVEATS.</dd> 
<dt><code>-i</code>, <code>--id</code> <var>issue</var></dt> 
<dd>execute the given <var>actions</var> for the specified <var>issue</var>.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Create a new issue in the given or auto-detected repository. The editor will come up and ask you to enter an issue message. <p>When the issue title is omitted gcli will interactively prompt you for all the details to create an issue.</p> <p>The following flags can be specified:</p> <dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Specify the owner of the repository in which to create the issue.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repository</var></dt> 
<dd>Specify in which repository the issue is to be created.</dd> 
<dt><code>-T</code>, <code>--template</code> <var>template-file</var></dt> 
<dd>Use the given <var>template-file</var> as a template for the issue message body.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before creating the issue. Assume yes.</dd> </dl> </dd>
</dl> <h2>ACTIONS</h2>
<p><var>actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Display both a summary and the original post of the issue.</dd> 
<dt><code>comments</code></dt> 
<dd>Print a list of comments under the issue.</dd> 
<dt><code>status</code></dt> 
<dd>Print a short summary of the issue.</dd> 
<dt><code>op</code></dt> 
<dd>Print the original post of the issue.</dd> 
<dt><code>close</code></dt> 
<dd>Close the issue.</dd> 
<dt><code>reopen</code></dt> 
<dd>Reopen a closed issue.</dd> 
<dt><code>assign</code> <var>assignee</var></dt> 
<dd>Assign the issue to the given <var>assignee</var> (user name).</dd> 
<dt><code>labels</code> [<var>options</var>]</dt> 
<dd>The following options can be specified more than once: <dl> 
<dt>add <var>label</var></dt> 
<dd>Add the given label to the issue.</dd> 
<dt>remove <var>label</var></dt> 
<dd>Remove the given label from the issue.</dd> </dl> </dd> 
<dt><code>milestone</code> <var>id</var></dt> 
<dd>Assign the issue to a milestone with the given <var>id</var>.</dd> 
<dt><code>milestone</code> <code>-d</code></dt> 
<dd>Clear associated milestone of the given issue.</dd> 
<dt><code>notes</code></dt> 
<dd>Alias for the <code>comments</code> action that prints the list of comments associated with the issue.</dd> 
<dt><code>title</code> <var>new-title</var></dt> 
<dd>Change the title of the issue to <var>new-title</var>.</dd> 
<dt><code>attachments</code></dt> 
<dd>List bug attachments. This action is only available on Bugzilla.</dd> 
<dt><code>open</code></dt> 
<dd>Open the issue in a web browser using <a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1).</dd> 
<dt><code>edit</code></dt> 
<dd>Open the original post in an editor for editing. After saving and exiting the editor the original post is updated when confirmed by the user.</dd> 
<dt><code>due</code> <var>YYYY-mm-dd</var></dt> 
<dd>Set the issue to be due at the given date.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of issues in the current project:</p> <pre>$ gcli issues</pre> <p>Search for issues containing “crash” in contour-terminal/contour on GitHub including closed issues:</p> <pre>$ gcli -t github issues -o contour-terminal -r contour -a crash</pre> <p>List issues in herrhotzenplotz/gcli on GitLab using the forge path shorthand:</p> <pre>$ gcli issues gl:herrhotzenplotz/gcli</pre> <p>Report a new issue in the current project; interactively asking for details:</p> <pre>$ gcli issues create</pre> <p>Report a new issue titled “summary here” in the current project:</p> <pre>$ gcli issues create &quot;summary here&quot;</pre> <p>Print both a summary and comments of issue 1 in herrhotzenplotz/gcli:</p> <pre>$ gcli issues -o herrhotzenplotz -r gcli -i 1 status comments</pre> <p>Add the labels ‘foo’ and ‘bar’ to the issue with id 420:</p> <pre>$ gcli issues -i420 labels add foo add bar</pre> <p>List issues with the label “bug”:</p> <pre>$ gcli issues -L bug</pre> <p>Search for Bugzilla Bugs in product “foo” with “RandomUser” set in CC:</p> <pre>$ gcli -t bugzilla issues product:foo cc:RandomUser</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1), <a href="https://bugzilla.mozilla.org/page.cgi?id=quicksearch.html">Bugzilla QuickSearch Syntax</a></p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>CAVEATS</h2>
<p>GitHub and Gitea treat Pull Requests as Issues. Due to the semantics of <code>gcli issues</code> those issues that are actually PRs are dropped from the output. In this case a note will be printed indicating how many issues were dropped. You can suppress this warning using the <code>-q</code> program option.</p> <h2>BUGS</h2>
<p>GitHub only supports removing labels from issues one by one. If you still want to remove multiple issues with a single gcli call, you may do something like:</p> <pre>$ gcli issues -i42 \
        labels remove bug \
        labels remove foo</pre> <p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
