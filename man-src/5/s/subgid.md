---
title: "subgid(5)"
name: "subgid"
section: "5"
letter: "s"
url: "/docs/linux/man/5-subgid/"
description: "subgid – the configuration for subordinate group ids"
---

<p>subgid – the configuration for subordinate group ids</p> <h2>DESCRIPTION</h2>
<p>Subgid authorizes a group id to map ranges of group ids from its namespace into child namespaces.</p>
<p>The delegation of the subordinate gids can be configured via the <i>subid</i> field in /etc/nsswitch.conf file. Only one value can be set as the delegation source. Setting this field to <i>files</i> configures the delegation of gids to /etc/subgid. Setting any other value treats the delegation as a plugin following with a name of the form <i>libsubid_$value.so</i>. If the value or plugin is missing, then the subordinate gid delegation falls back to <i>files</i>.</p>
<p>Note, that <b>newusers</b>, <b>useradd</b>, and <b>usermod</b> will only create entries in /etc/subgid if subid delegation is managed via subid files.</p> <h2>LOCAL SUBORDINATE DELEGATION</h2>
<p>Each line in /etc/subgid contains a user name and a range of subordinate group ids that user is allowed to use. This is specified with three fields delimited by colons (“:”). These fields are:</p>

<p>•login name or UID</p>

<p>•numerical subordinate group ID</p>

<p>•numerical subordinate group ID count</p>
<p>This file specifies the group IDs that ordinary users can use, with the <b>newgidmap</b> command, to configure gid mapping in a user namespace.</p>
<p>Multiple ranges may be specified per user.</p>
<p>When large number of entries (10000-100000 or more) are defined in /etc/subgid, parsing performance penalty will become noticeable. In this case it is recommended to use UIDs instead of login names. Benchmarks have shown speed-ups up to 20x.</p> <h2>FILES</h2>
<p>/etc/subgid</p>
<p>Per user subordinate group IDs.</p>
<p>/etc/subgid-</p>
<p>Backup file for /etc/subgid.</p> <h2>SEE ALSO</h2>
<p><b>login.defs</b>(5), <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</p>
