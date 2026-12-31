---

title: "package-cleanup(1)"
name: "package-cleanup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-package-cleanup/"
description: "package-cleanup – clean up locally installed, duplicate, or orphaned packages."
---

<p>package-cleanup – clean up locally installed, duplicate, or orphaned packages.</p>
<p>A DNF-based shim imitating the original YUM-based package-cleanup utility.</p> <h2>SYNOPSIS</h2>
<pre><code>package-cleanup [options]</code></pre><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--leaves</b></b></dt> 
<dd>List leaf nodes in the local RPM database. Leaf nodes are RPMs that are not relied upon by any other RPM. Maps to <b>dnf repoquery --unneeded</b>.</dd> 
<dt><b><b>--orphans</b></b></dt> 
<dd>List installed packages which are not available from currently configured repositories. Maps to <b>dnf repoquery --extras</b>.</dd> 
<dt><b><b>--problems</b></b></dt> 
<dd>List dependency problems in the local RPM database. Maps to <b>dnf repoquery --unsatisfied</b>.</dd> 
<dt><b><b>--dupes</b></b></dt> 
<dd>Scan for duplicates in the local RPM database. Maps to <b>dnf repoquery --duplicates</b>.</dd> 
<dt><b><b>--cleandupes</b></b></dt> 
<dd>Scan for duplicates in the local RPM database and clean out the older versions. Maps to <b>dnf remove --duplicates</b>.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>package-cleanup --problems</b></b></dt> 
<dd>List all dependency problems.</dd> 
<dt><b><b>package-cleanup --orphans</b></b></dt> 
<dd>List all packages that are not in any DNF repository.</dd> 
<dt><b><b>package-cleanup --cleandupes</b></b></dt> 
<dd>Remove all packages that have a duplicate installed.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
