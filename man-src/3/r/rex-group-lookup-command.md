---
title: "Rex::Group::Lookup::Command(3)"
name: "rex-group-lookup-command"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-command/"
description: "Rex::Group::Lookup::Command – read hostnames from a command."
---

<p>Rex::Group::Lookup::Command – read hostnames from a command.</p> <h2>DESCRIPTION</h2>
<p>With this module you can define hostgroups out of a command.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::Command;
 group "dbserver"  =&gt; lookup_command("cat ip.list | grep -v -E '^#'");
 rex xxxx                            # dbserver</code></pre>
