---
title: "dnf5-system-state(7)"
name: "dnf5-system-state"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-system-state/"
description: "dnf5-system-state – System state"
---

<p>dnf5-system-state – System state</p> <h2>DESCRIPTION</h2>
<p>The DNF5 system state consists of several TOML files with their location determined by the <i>system_state_dir</i> configuration option (<b>dnf5.conf(5)</b>, system_state_dir). DNF5 uses the system state to:</p> <dl> 
<dt>1.</dt> 
<dd>Store the reasons why each installed package was added to the system. The reasons can be &quot;user&quot; for packages that the user explicitly asked DNF5 to install, &quot;dependency&quot; and &quot;weak dependency&quot; for packages pulled in as dependencies of another package, &quot;group&quot; for packages installed by a group, or &quot;external&quot; for packages installed by another tool (e.g. rpm).</dd> 
<dt>2.</dt> 
<dd>Track installed groups and packages installed by these groups.</dd> 
<dt>3.</dt> 
<dd>Track installed environmental groups.</dd>
</dl>
<p>The way of storing the DNF5 system state is an internal implementation detail and may change at any time. To modify the state, always use the DNF5 command-line interface or DNF5 API.</p> <h2>RECOVERING FROM A CORRUPTED SYSTEM STATE</h2>
<p>If the system state files become corrupted, simply back up and remove the corrupted TOML file mentioned in the error message. It will be regenerated during the next successful DNF5 transaction. The regenerated files may lack some data, such as the reasons why packages were installed or the repositories from which they were installed.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
