---
title: "dnf4.modularity(7)"
name: "dnf4-modularity"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf4-modularity/"
description: "dnf4.modularity – Modularity in DNF"
---

<p>dnf4.modularity – Modularity in DNF</p>
<p><b>Warning:</b></p> <p>Modularity is deprecated, and functionality will be removed in a future release of DNF5.</p><p>Modularity is new way of building, organizing and delivering packages. For more details see: &lt;https://docs.pagure.org/modularity/&gt;</p> <h2>DEFINITIONS</h2> <dl> 
<dt><b>modulemd</b></dt> 
<dd>Every repository can contain <b>modules</b> metadata with modulemd documents. These documents hold metadata about modules such as <b>Name</b>, <b>Stream</b> or list of packages.</dd> 
<dt><b>(non-modular) package</b></dt> 
<dd>Package that doesn't belong to a module.</dd> 
<dt><b>modular package</b></dt> 
<dd>Package that belongs to a module. It is listed in modulemd under the <b>artifacts</b> section. Modular packages can be also identified by having <b>%{modularitylabel}</b> RPM header set.</dd> 
<dt><b>(module) stream</b></dt> 
<dd>Stream is a collection of packages, a virtual repository. It is identified with <b>Name</b> and <b>Stream</b> from modulemd separated with colon, for example &quot;postgresql:9.6&quot;. <p>Module streams can be <b>active</b> or <b>inactive</b>. <b>active</b> means the RPM packages from this stream are included in the set of available packages. Packages from <b>inactive</b> streams are filtered out. Streams are <b>active</b> either if marked as <b>default</b> or if they are explicitly <b>enabled</b> by a user action. Streams that satisfy dependencies of <b>default</b> or <b>enabled</b> streams are also considered <b>active</b>. Only one stream of a particular module can be <b>active</b> at a given point in time.</p> </dd>
</dl><h2>PACKAGE FILTERING</h2>
<p>Without modules, packages with the highest version are used by default.</p>
<p>Module streams can distribute packages with lower versions than available in the repositories available to the operating system. To make such packages available for installs and upgrades, the non-modular packages are filtered out when their name or provide matches against a modular package name from any enabled, default, or dependent stream. Modular source packages will not cause non-modular binary packages to be filtered out.</p> <h3>Demodularized rpms</h3>
<p>Contains names of RPMs excluded from package filtering for particular module stream. When defined in the latest active module, non-modular RPMs with the same name or provide which were previously filtered out will reappear.</p> <h2>HOTFIX REPOSITORIES</h2>
<p>In special cases, a user wants to cherry-pick individual packages provided outside module streams and make them available on along with packages from the active streams. Under normal circumstances, such packages are filtered out or rejected from getting on the system by Fail-safe mechanisms. To make the system use packages from a repository regardless of their modularity, specify <b>module_hotfixes=true</b> in the .repo file. This protects the repository from package filtering.</p>
<p>Please note the hotfix packages do not override module packages, they only become part of available package set. It's the package <b>Epoch</b>, <b>Version</b> and <b>Release</b> what determines if the package is the latest.</p> <h2>FAIL-SAFE MECHANISMS</h2> <h3>Repositories with module metadata are unavailable</h3>
<p>When a repository with module metadata is unavailable, package filtering must keep working. Non-modular RPMs must remain unavailable and must never get on the system.</p>
<p>This happens when:</p> <ul> <li>user disables a repository via <b>--disablerepo</b> or uses <b>--repoid</b></li> <li>user removes a .repo file from disk</li> <li>repository is not available and has <b>skip_if_unavailable=true</b></li>
</ul><p>DNF keeps copies of the latest modulemd for every active stream and uses them if there's no modulemd available for the stream. This keeps package filtering working correctly.</p>
<p>The copies are made any time a transaction is resolved and started. That includes RPM transactions as well as any <b>dnf module &lt;enable|disable|reset&gt;</b> operations.</p>
<p>When the fail-safe data is used, dnf show such modules as part of @modulefailsafe repository.</p> <h3>Orphaned modular packages</h3>
<p>All packages that are built as a part of a module have <b>%{modularitylabel}</b> RPM header set. If such package becomes part of RPM transaction and cannot be associated with any available modulemd, DNF prevents from getting it on the system (package is available, but cannot be installed, upgraded, etc.). Packages from Hotfix repositories or Commandline repository are not affected by Fail-safe mechanisms.</p> <h2>Author</h2>
<p>See AUTHORS in DNF source distribution.</p> <h2>Copyright</h2>
<p>2012-2020, Red Hat, Licensed under GPLv2+</p>
