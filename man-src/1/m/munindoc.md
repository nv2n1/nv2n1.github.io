---

title: "munindoc(1)"
name: "munindoc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-munindoc/"
description: "munindoc – Munin documentation"
---

<p>munindoc – Munin documentation</p> <h2>DESCRIPTION</h2>
<p>This program displays Munin documentation, esp. plugin documentation. Note that not all plugins are documented yet.</p>
<p>Most Munin commands (such as munin-run, and munindoc itself) is only documented through the usual Unix man command.</p> <h2>PLUGIN DOCUMENTATION</h2>
<p>The plugin documentation should include basic usage information, anything you want to know about configuration, and how to interpret the output.</p>
<p>Additional information typically found is usually the name of the plugin author, licensing and &quot;magic markers&quot; which controls plugin auto configuration (done by munin-node-configure).</p>
<p>If you want to document a plugin you can take a look at http://munin-monitoring.org/wiki/munindoc for details on how to do it.</p> <h2>AUTHOR</h2>
<p>(C) 2008-2009 Nicolai Langfeldt, Redpill Linpro AS. ...But all the work is handed off to the perldoc command once we have located the Munin documentation files.</p> <h2>LICENSE</h2>
<p>GPLv2</p>
