---
title: "ksu.heimdal(1)"
name: "ksu-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ksu-heimdal/"
description: "su – substitute user identity"
---

<p><code>su</code> – substitute user identity</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>su</code></td> <td>[<code>-K</code> | <code>--no-kerberos</code>] [<code>-f</code>] [<code>-l</code> | <code>--full</code>] [<code>-m</code>] [<code>-i</code> <var>instance</var> | <code>--instance=</code><var>instance</var>] [<code>-c</code> <var>command</var> | <code>--command=</code><var>command</var>] [<var>login</var> [<var>shell arguments</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>su</code> will use Kerberos authentication provided that an instance for the user wanting to change effective UID is present in a file named .k5login in the target user id's home directory</p>
<p>A special case exists where ‘<code>root's</code>’ ~/.k5login needs to contain an entry for: ‘<code>user/⟨instance⟩@REALM</code>’ for <code>su</code> to succed (where ⟨instance⟩ is ‘<code>root</code>’ unless changed with <code>-i</code>).</p>
<p>In the absence of either an entry for current user in said file or other problems like missing ‘<code>host/hostname@REALM</code>’ keys in the system's keytab, or user typing the wrong password, <code>su</code> will fall back to traditional /etc/passwd authentication.</p>
<p>When using /etc/passwd authentication, <code>su</code> allows ‘<code>root</code>’ access only to members of the group ‘<code>wheel</code>’, or to any user (with knowledge of the ‘<code>root</code>’ password) if that group does not exist, or has no members.</p>
<p>The options are as follows:</p>
<ul> <li><code>-K</code>, <code>--no-kerberos</code> don't use Kerberos.</li> <li><code>-f</code> don't read .cshrc.</li> <li><code>-l</code>, <code>--full</code> simulate full login.</li> <li><code>-m</code> leave environment unmodified.</li> <li><code>-i</code> <var>instance</var>, <code>--instance=</code><var>instance</var> root instance to use.</li> <li><code>-c</code> <var>command</var>, <code>--command=</code><var>command</var> command to execute.</li>
</ul>
