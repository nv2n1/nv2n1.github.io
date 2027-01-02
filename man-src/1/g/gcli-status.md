---
title: "gcli-status(1)"
name: "gcli-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-status/"
description: "gcli status – Work with TODO lists"
---

<p><code>gcli status</code> – Work with TODO lists</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli status</code></td> <td></td> </tr>
</table><table> <tr> <td><code>gcli status</code></td> <td><code>-l</code> [<code>-n</code> <var>number-of-items</var>]</td> </tr>
</table><table> <tr> <td><code>gcli status</code></td> <td><code>-m</code> <var>id</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli status</code> is used to work with TODO lists of forges.</p>
<p>When invoked without subcommand argumends, gcli will switch to interactive mode. This interactive mode lets you select TODO list items, operate on them by e.g. running actions or marking them as done. The actions are documented in the respective manual pages of the item types. If you, for example, select a TODO item that refers to an issue then you can invoke any action that is documented in gcli-issues(1) from within the prompt.</p>
<p>All other invocations are non-interactive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code> <var>number-of-items</var></dt> 
<dd>Fetch at most <var>number-of-items</var> items and print them. If given a negative number, all notifications are fetched. The default is 30.</dd> 
<dt><code>-l</code>, <code>--list</code></dt> 
<dd>List TODO list items non-interactively.</dd> 
<dt><code>-m</code>, <code>--mark</code> <var>id</var></dt> 
<dd>Mark the TODO list item <var>id</var> as done. This will cause the item to not appear on the TODO list anymore.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a TODO list for my-account:</p> <pre>$ gcli -a my-account status</pre> <p>Look through TODO list, select a merge request, view changes, approve it, merge and mark as done:</p> <pre>$ gcli status
NUMBER  REPO     TYPE          REASON
1       foo/bar  Pull Request  mentioned
Enter number, list or quit: 1
Enter action, done or quit: status
   NUMBER : 381
    TITLE : Foo bar baz
     HEAD : author:bork
     BASE : target:master
  CREATED : 1970-Jan-1 00:00:00
   AUTHOR : author
    STATE : open
   MERGED : no
MERGEABLE : yes
    DRAFT : no
ASSIGNEES : someone
REVIEWERS : none
Enter action, done or quit: diff
Enter action, done or quit: approve -y
Enter action, done or quit: merge
Enter action, done or quit: done
Enter number, list or quit: l
NUMBER  REPO  TYPE  REASON
Enter number, list or quit: q</pre> <p>The diff is viewed in a pager.</p> <h2>SEE ALSO</h2>
<p>gcli(1), gcli-issues(1), gcli-pulls(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
