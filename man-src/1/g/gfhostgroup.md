---
title: "gfhostgroup(1)"
name: "gfhostgroup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfhostgroup/"
description: "gfhostgroup – Gfarm hostgroup maintenance command"
---

<p>gfhostgroup – Gfarm hostgroup maintenance command</p> <h2>SYNOPSIS</h2>
<p>gfhostgroup [-P path] [host [[host...]]]</p><p>gfhostgroup [-P path] -s host groupname</p><p>gfhostgroup [-P path] -r host [[host...]]</p><h2>DESCRIPTION</h2>
<p><b>gfhostgroup</b> manages Gfarm host groups (so called <b>filesystem node group</b> or <b>fsngroup</b> for short) in Gfarm file system. The host group is used by the <b>Replication-Attribute-based File Replication</b>.</p>
<p>Default action displays all registered host groups. Any user can display the host groups. Gfarm administrators can set the host group of specified hosts by using <b>-s</b> option, and the one also can remove the host group of specified hosts by using <b>-r</b> option.</p> <h2>OPTIONS</h2>
<p><b>-P</b> path</p>
<p>This option specifies a pathname or a Gfarm URL to identify a metadata server which will be accessed by this command. If not specified, &quot;/&quot; is used as the default value.</p>
<p><b>-s</b></p>
<p>Sets a host group for the specified host.</p>
<p><b>-r</b></p>
<p>Removes a host group for the specified host(s).</p> <h2>SEE ALSO</h2>
<p><b>gfncopy</b>(1)</p>
