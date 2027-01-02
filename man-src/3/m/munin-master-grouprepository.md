---
title: "Munin::Master::GroupRepository(3)"
name: "munin-master-grouprepository"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-grouprepository/"
description: "Munin::Master::GroupRepository – FIX"
---

<p>Munin::Master::GroupRepository – FIX</p> <h2>METHODS</h2>
<p>Inherits methods from Munin::Master::Config.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $gr = Munin::Master::GroupRepository-&gt;new($groups_and_hosts);
    </pre> <p>Constructor. $groups_and_hosts is the list of groups and hosts to associate with the instance. (This will usually be &quot;Munin::Master::Config-&gt;instance()-&gt;{config}{groups};&quot;</p> </dd>
</dl>
