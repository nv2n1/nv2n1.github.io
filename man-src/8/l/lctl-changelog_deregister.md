---
title: "lctl-changelog_deregister(8)"
name: "lctl-changelog_deregister"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-changelog_deregister/"
description: "lctl-changelog_deregister – deregister existing changelog user"
---

<p>lctl-changelog_deregister – deregister existing changelog user</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl</code></td> <td><b>--device</b> <i>MDT_NAME</i> <b>changelog_deregister</b> [<i>ID</i>|<b>cl</b><i>ID</i>] [<b>--help</b>|<b>-h</b>] [<b>--user</b>|<b>-u</b> <i>USERNAME</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command is used to deregister an existing changelog user on selected device. User can be deregistered by its <i>ID</i> or specific <i>USERNAME</i> used on registration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output brief command usage help.</dd> 
<dt><b>-u</b>, <b>--user</b><i></i><b><i>USERNAME</i></b></dt> 
<dd>Deregistration by username. If changelog user specified unique name during registration then it can be deregistered by <i>USERNAME</i> instead of <i>ID</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Deregister changelog user on device <b>testfs-MDT0000</b> by '<b>cl</b><i>ID</i>':</p> <pre><b># lctl --device testfs-MDT0000 changelog_deregister cl1</b>
testfs-MDT0000: Deregistered changelog user #1
</pre> <p>Deregister changelog user by pure <b>ID</b>:</p> <pre><b># lctl --device testfs-MDT0000 changelog_deregister 1</b>
testfs-MDT0000: Deregistered changelog user #1
</pre> <p>Deregister changelog user by its specific name <b>testname</b>:</p> <pre><b># lctl --device testfs-MDT0000 changelog_deregister -u testname</b>
testfs-MDT0000: Deregistered changelog user #1
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl changelog_deregister</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-changelog_register</b>(8)</p>
