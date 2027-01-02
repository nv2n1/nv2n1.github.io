---
title: "dnf5-filtering(7)"
name: "dnf5-filtering"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-filtering/"
description: "dnf5-filtering – Packages Filtering"
---

<p>dnf5-filtering – Packages Filtering</p> <h2>DESCRIPTION</h2>
<p>Package filtering removes packages from the available package set, making them invisible to most <b>DNF5</b> commands. As a result, these packages cannot be included in any transaction.</p>
<p>There are several ways a package can be filtered out:</p> <h2>GLOBAL EXCLUDES FILTERING</h2>
<p>Exclude filtering can be adjusted using the <b>includepkgs</b> or <b>excludepkgs</b> configuration options in the DNF5 configuration file. To disable excludes, you can use the <b>disable_excludes</b> configuration option:</p>
<p><b>dnf5 --setopt=disable_excludes=* install bash</b></p>
<p>For details about the configuration options see <b>dnf5.conf(5)</b>, DNF5 configuration reference.</p> <h2>REPOSITORY EXCLUDES FILTERING</h2>
<p>Similar to global excludes, but this configuration is repository-specific and only affects packages within the repository where the excludes are set.</p> <h2>USER EXCLUDES FILTERING</h2>
<p>API users have an additional option how to fine-tune excluded packages using <b>*_user_excludes()</b> and <b>*_user_includes</b> methods of the <b>PackageSack</b> object. See <b>libdnf5::rpm::libdnf5::rpm::PackageSack</b>.</p> <h2>VERSIONLOCK</h2>
<p>Additionally, the versionlock functionality is implemented using excludes filtering. However, these excludes are applied only during transactional operations. For details see <b>dnf5-versionlock(8)</b>, Versionlock command.</p> <h2>MODULAR FILTERING</h2>
<p>For details on how modular filtering works please see <b>dnf5-modularity(7)</b>, the modularity documentation.</p>
<p>With modularity, only RPM packages from <b>active</b> module streams are included in the available package set. RPM packages from <b>inactive</b> module streams, as well as non-modular packages with the same name or provides as a package from an <b>active</b> module stream, are filtered out. Modular filtering is not applied to packages added from the command line, installed packages, or packages from repositories with <b>module_hotfixes=true</b> in their <b>.repo</b> file.</p>
<p>Disabling of modular filtering is not recommended, because it could cause the system to get into a broken state. To disable modular filtering for a particular repository, specify <b>module_hotfixes=true</b> in the <b>.repo</b> file or use <b>--setopt=&lt;repo_id&gt;.module_hotfixes=true</b>.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
