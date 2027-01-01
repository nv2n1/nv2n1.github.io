---
title: "dnf4-transaction-json(5)"
name: "dnf4-transaction-json"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf4-transaction-json/"
description: "dnf4-transaction-json – DNF Stored Transaction JSON"
---

<p>dnf4-transaction-json – DNF Stored Transaction JSON</p>
<p>The stored transaction format is considered unstable and may change in an incompatible way at any time. It will work if the same version of dnf is used to store and replay (or between versions as long as it stays the same).</p> <h2>TOP-LEVEL OBJECT</h2> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>Type: string <p>The version of the stored transaction format, in the form <b>MAJOR.MINOR</b>.</p> <p><b>MAJOR</b> version denotes backwards incompatible changes (old dnf won't work with new transaction JSON).</p> <p><b>MINOR</b> version denotes extending the format without breaking backwards compatibility (old dnf can work with new transaction JSON).</p> </dd> 
<dt><b><b>rpms</b></b></dt> 
<dd>Type: an array of rpm objects <p>A list of RPM packages in the transaction.</p> </dd> 
<dt><b><b>groups</b></b></dt> 
<dd>Type: an array of group objects <p>A list of groups in the transaction.</p> </dd> 
<dt><b><b>environments</b></b></dt> 
<dd>Type: an array of group objects <p>A list of environment groups in the transaction.</p> </dd>
</dl><h2>RPM OBJECT</h2> <dl> 
<dt><b><b>action</b></b></dt> 
<dd>Type: string <p>Possible values: <b>Downgrade, Downgraded, Install, Obsoleted, Reason Change, Reinstall, Reinstalled, Removed, Upgrade, Upgraded</b></p> <p>The action performed on the package in the transaction.</p> </dd> 
<dt><b><b>nevra</b></b></dt> 
<dd>Type: string <p><b>NEVRA</b> (<b>name-epoch:version-release.arch</b>) of the package.</p> </dd> 
<dt><b><b>reason</b></b></dt> 
<dd>Type: string <p>Possible values: <b>dependency, clean, group, unknown, user, weak-dependency</b></p> <p>The reason why the package was pulled into the transaction.</p> </dd> 
<dt><b><b>repo_id</b></b></dt> 
<dd>Type: string <p>The id of the repository this package is coming from. Note repository ids are defined in the local repository configuration and may differ between systems.</p> </dd>
</dl><h2>GROUP OBJECT</h2> <dl> 
<dt><b><b>action</b></b></dt> 
<dd>Type: string <p>Possible values: <b>Install, Upgrade, Removed</b></p> <p>The action performed on the group in the transaction.</p> </dd> 
<dt><b><b>id</b></b></dt> 
<dd>Type: string <p>The id of the group.</p> </dd> 
<dt><b><b>package_types</b></b></dt> 
<dd>Type: string <p>Possible values: <b>conditional, default, mandatory, optional</b></p> <p>The types of packages in the group that will be installed. Valid only for the <b>Install</b> action.</p> </dd> 
<dt><b><b>packages</b></b></dt> 
<dd>Type: an array of group-package objects <p>The packages belonging to the group in the transaction.</p> </dd>
</dl><h2>ENVIRONMENT OBJECT</h2> <dl> 
<dt><b><b>action</b></b></dt> 
<dd>Type: string <p>Possible values: <b>Install, Upgrade, Removed</b></p> <p>The action performed on the environment group in the transaction.</p> </dd> 
<dt><b><b>id</b></b></dt> 
<dd>Type: string <p>The id of the environment group.</p> </dd> 
<dt><b><b>package_types</b></b></dt> 
<dd>Type: string <p>Possible values: <b>conditional, default, mandatory, optional</b></p> <p>The types of packages in the environment group that will be installed. Valid only for the <b>Install</b> action.</p> </dd> 
<dt><b><b>group</b></b></dt> 
<dd>Type: an array of environment-group objects <p>The groups belonging to the environment in the transaction.</p> </dd>
</dl><h2>GROUP-PACKAGE OBJECT</h2> <dl> 
<dt><b><b>installed</b></b></dt> 
<dd>Type: boolean <p>Whether the package is considered installed as part of the group.</p> </dd> 
<dt><b><b>name</b></b></dt> 
<dd>Type: string <p>The name of the package.</p> </dd> 
<dt><b><b>package_type</b></b></dt> 
<dd>Type: string <p>Possible values: <b>conditional, default, mandatory, optional</b></p> <p>The type of the package in the group.</p> </dd>
</dl><h2>ENVIRONMENT-GROUP OBJECT</h2> <dl> 
<dt><b><b>group_type</b></b></dt> 
<dd>Type: string <p>Possible values: <b>mandatory, optional</b></p> <p>The type of the group in the environment.</p> </dd> 
<dt><b><b>id</b></b></dt> 
<dd>Type: string <p>The id of the group.</p> </dd> 
<dt><b><b>installed</b></b></dt> 
<dd>Type: boolean <p>Whether the group is considered installed as part of the environment.</p> </dd>
</dl><h2>Author</h2>
<p>See AUTHORS in DNF source distribution.</p> <h2>Copyright</h2>
<p>2012-2020, Red Hat, Licensed under GPLv2+</p>
