---

title: "yum-changelog(1)"
name: "yum-changelog"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yum-changelog/"
description: "yum-changelog – redirecting to DNF changelog Plugin"
---

<p>yum-changelog – redirecting to DNF changelog Plugin</p> <h2>DESCRIPTION</h2>
<p><i>changelog</i> is a plugin for viewing package changelogs.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf changelog [&lt;options&gt;] &lt;package-spec&gt;...</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;package-spec&gt;</b></b></dt> 
<dd>Package specification for packages to display changelogs.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--since=&lt;date&gt;</b></b></dt> 
<dd>Show only changelog entries since <b>&lt;date&gt;</b>. To avoid ambiguosity using YYYY-MM-DD date format is recommended.</dd> 
<dt><b><b>--count=&lt;number&gt;</b></b></dt> 
<dd>Show maximum of <b>&lt;number&gt;</b> changelog entries per package.</dd> 
<dt><b><b>--upgrades</b></b></dt> 
<dd>Show only new changelog entries for packages, that provide an upgrade for some of already installed packages.</dd>
</dl><h2>EXAMPLES</h2>
<p>Show changelogs for all packages since November 1, 2018:</p> 
<pre>dnf changelog --since=2018-11-1
</pre>
<p>Show 3 latest changelogs of package dnf:</p> 
<pre>dnf changelog --count=3 dnf
</pre>
<p>Show what is new in upgradable packages:</p> 
<pre>dnf changelog --upgrades
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
