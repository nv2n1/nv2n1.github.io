---

title: "yum-utils(1)"
name: "yum-utils"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yum-utils/"
description: "yum-utils – classic YUM utilities implemented as CLI shims on top of DNF"
---

<p>yum-utils – classic YUM utilities implemented as CLI shims on top of DNF</p>
<p>The main purpose of these shims is ensuring backward compatibility with yum-3.</p> <h2>SHELL COMMANDS</h2> <dl> 
<dt><b><b><a href="/docs/linux/man/1-debuginfo-install/">debuginfo-install</a>(1)</b></b></dt> 
<dd>Install the associated debuginfo packages for a given package specification. Maps to <b>dnf debuginfo-install</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-needs-restarting/">needs-restarting</a>(1)</b></b></dt> 
<dd>Check for running processes that should be restarted. Maps to <b>dnf needs-restarting</b>.</dd> 
<dt><b><b>find-repos-of-install</b></b></dt> 
<dd>Report which repository the package was installed from. Part of core DNF functionality. Maps to <b>dnf list --installed</b>. See <i>List Command</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</dd> 
<dt><b><b><a href="/docs/linux/man/1-package-cleanup/">package-cleanup</a>(1)</b></b></dt> 
<dd>Clean up locally installed, duplicate, or orphaned packages.</dd> 
<dt><b><b><a href="/docs/linux/man/1-repo-graph/">repo-graph</a>(1)</b></b></dt> 
<dd>Output a full package dependency graph in dot format. Maps to <b>dnf repograph</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-repoclosure/">repoclosure</a>(1)</b></b></dt> 
<dd>Display a list of unresolved dependencies for repositories. Maps to <b>dnf repoclosure</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-repodiff/">repodiff</a>(1)</b></b></dt> 
<dd>Display a list of differences between two or more repositories. Maps to <b>dnf repodiff</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-repomanage/">repomanage</a>(1)</b></b></dt> 
<dd>Manage a directory of rpm packages. Maps to <b>dnf repomanage</b>.</dd> 
<dt><b><b>repoquery</b></b></dt> 
<dd>Searches the available DNF repositories for selected packages and displays the requested information about them. Part of core DNF functionality. Maps to <b>dnf repoquery</b>. See <i>Repoquery Command</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</dd> 
<dt><b><b><a href="/docs/linux/man/1-reposync/">reposync</a>(1)</b></b></dt> 
<dd>Synchronize packages of a remote DNF repository to a local directory. Maps to <b>dnf reposync</b>.</dd> 
<dt><b><b>repotrack</b></b></dt> 
<dd>Track packages and its dependencies and download them. Maps to <b>yumdownloader --resolve --alldeps</b>. See <b><a href="/docs/linux/man/1-yumdownloader/">yumdownloader</a>(1)</b> for details.</dd> 
<dt><b><b><a href="/docs/linux/man/1-yum-builddep/">yum-builddep</a>(1)</b></b></dt> 
<dd>Install whatever is needed to build the given .src.rpm, .nosrc.rpm or .spec file. Maps to <b>dnf builddep</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-yum-config-manager/">yum-config-manager</a>(1)</b></b></dt> 
<dd>Manage main DNF configuration options, toggle which repositories are enabled or disabled, and add new repositories. Maps to <b>dnf config-manager</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-yum-debug-dump/">yum-debug-dump</a>(1)</b></b></dt> 
<dd>Writes system RPM configuration to a dump file. Maps to <b>dnf debug-dump</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-yum-debug-restore/">yum-debug-restore</a>(1)</b></b></dt> 
<dd>Restores system RPM configuration from a dump file. Maps to <b>dnf debug-restore</b>.</dd> 
<dt><b><b><a href="/docs/linux/man/1-yumdownloader/">yumdownloader</a>(1)</b></b></dt> 
<dd>Download binary or source packages. Maps to <b>dnf download</b>.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
