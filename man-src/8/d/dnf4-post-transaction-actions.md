---
title: "dnf4-post-transaction-actions(8)"
name: "dnf4-post-transaction-actions"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-post-transaction-actions/"
description: "dnf4-post-transaction-actions – DNF post transaction actions Plugin"
---

<p>dnf4-post-transaction-actions – DNF post transaction actions Plugin</p> <h2>DESCRIPTION</h2>
<p>The plugin allows to define actions to be executed upon completing an RPM transaction. Each action may define a (glob-like) filtering rule on the package NEVRA or package files, as well as whether the package was installed or removed. Actions are defined in action files.</p> <h2>CONFIGURATION</h2>
<p>The plugin configuration is in <b>/etc/dnf/plugins/post-transaction-actions.conf</b>. All configuration options are in the <b>[main]</b> section.</p> <dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>Whether the plugin is enabled. Default value is <b>True</b>.</dd> 
<dt><b><b>actiondir</b></b></dt> 
<dd>Path to the directory with action files. Action files must have the “.action” extension. Default value is “/etc/dnf/plugins/post-transaction-actions.d/”.</dd>
</dl><h2>ACTION FILE FORMAT</h2>
<p>Empty lines and lines that start with a ‘#’ character are ignored. Each non-comment line defines an action and consists of three items separated by colons: <b>package_filter:transaction_state:command</b>.</p> <dl> 
<dt><b><b>package_filter</b></b></dt> 
<dd>A (glob-like) filtering rule applied on the package NEVRA (also in the shortened forms) or package files.</dd> 
<dt><b><b>transaction_state</b></b></dt> 
<dd>Filters packages according to their state in the transaction.</dd>
</dl> <ul> <li><b>in</b> - packages that appeared on the system (downgrade, install, obsolete, reinstall, upgrade)</li> <li><b>out</b> - packages that disappeared from the system (downgraded, obsoleted, remove, upgraded)</li> <li><b>any</b> - all packages</li>
</ul>
<dl> 
<dt><b><b>command</b></b></dt> 
<dd>Any shell command. The following variables in the command will be substituted:</dd>
</dl> <ul> <li><b>${name}</b>, <b>$name</b> - package name</li> <li><b>${arch}</b>, <b>$arch</b> - package arch</li> <li><b>${ver}</b>, <b>$ver</b> - package version</li> <li><b>${rel}</b>, <b>$rel</b> - package release</li> <li><b>${epoch}</b>, <b>$epoch</b> - package epoch</li> <li><b>${repoid}</b>, <b>$repoid</b> - package repository id</li> <li></li>
</ul> <dl> 
<dt><b><b>${state}</b>, <b>$state</b> - the change of package state in the transaction:</b></dt> 
<dd>“downgrade”, “downgraded”, “install”, “obsolete”, “obsoleted”, “reinstall”, “reinstalled”, “remove”, “upgrade”, “upgraded”</dd>
</dl>
<p>The shell command will be evaluated for each package that matched the <b>package_filter</b> and the <b>transaction_state</b>. However, after variable substitution, any duplicate commands will be removed and each command will only be executed once per transaction. The order of execution of the commands follows the order in the action files, but may differ from the order of packages in the transaction. In other words, when you define several action lines for the same <b>package_filter</b> these lines will be executed in the order they were defined in the action file when the <b>package_filter</b> matches a package during the <b>trasaction_state</b> state. However, the order of when a particular <b>package_filter</b> is invoked depends on the position of the corresponding package in the transaction.</p><h3>An example action file:</h3> 
<pre># log all packages (state, nevra, repo) in transaction into a file.
*:any:echo '${state} ${name}-${epoch}:${ver}-${rel}.${arch} repo ${repoid}' &gt;&gt;/tmp/post-trans-actions-trans.log
# The same shell command (after variables substitution) is executed only once per transaction.
*:any:echo '${repoid}' &gt;&gt;/tmp/post-trans-actions-repos
# will write each repo only once to /tmp/post-trans-actions-repos, even if multiple packages from
# the same repo were matched
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
