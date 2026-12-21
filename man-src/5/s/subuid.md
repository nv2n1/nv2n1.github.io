---
title: "subuid(5)"
name: "subuid"
section: "5"
letter: "s"
url: "/docs/linux/man/5-subuid/"
description: "subuid – the configuration for subordinate user ids"
---

<p>subuid – the configuration for subordinate user ids</p> <h2>DESCRIPTION</h2>
<p>Subuid authorizes a user id to map ranges of user ids from its namespace into child namespaces.</p>
<p>The delegation of the subordinate uids can be configured via the <i>subid</i> field in /etc/nsswitch.conf file. Only one value can be set as the delegation source. Setting this field to <i>files</i> configures the delegation of uids to /etc/subuid. Setting any other value treats the delegation as a plugin following with a name of the form <i>libsubid_$value.so</i>. If the value or plugin is missing, then the subordinate uid delegation falls back to <i>files</i>.</p>
<p>Note, that <b>newusers</b>, <b>useradd</b>, and <b>usermod</b> will only create entries in /etc/subuid if subid delegation is managed via subid files.</p> <h2>LOCAL SUBORDINATE DELEGATION</h2>
<p>Each line in /etc/subuid contains a user name and a range of subordinate user ids that user is allowed to use. This is specified with three fields delimited by colons (“:”). These fields are:</p>

<p>•login name or UID</p>

<p>•numerical subordinate user ID</p>

<p>•numerical subordinate user ID count</p>
<p>This file specifies the user IDs that ordinary users can use, with the <b>newuidmap</b> command, to configure uid mapping in a user namespace.</p>
<p>Multiple ranges may be specified per user.</p>
<p>When large number of entries (10000-100000 or more) are defined in /etc/subuid, parsing performance penalty will become noticeable. In this case it is recommended to use UIDs instead of login names. Benchmarks have shown speed-ups up to 20x.</p> <h2>FILES</h2>
<p>/etc/subuid</p>
<p>Per user subordinate user IDs.</p>
<p>/etc/subuid-</p>
<p>Backup file for /etc/subuid.</p> <h2>SEE ALSO</h2>
<p><b>login.defs</b>(5), <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</p>
