---
title: "dnf5-leaves(8)"
name: "dnf5-leaves"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-leaves/"
description: "dnf5-leaves – Leaves Command"
---

<p>dnf5-leaves – Leaves Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 leaves</code></pre><h2>DESCRIPTION</h2>
<p>The <b>leaves</b> command in <b>DNF5</b> is used to list all leaf packages. Leaf packages are installed packages that are not required as a dependency of another installed package. However, two or more installed packages might depend on each other in a dependency cycle. Packages in such cycles that are not required by any other installed package are also leaf. Packages in such cycles form a group of leaf packages.</p>
<p>Packages in the output list are sorted by group and the first package in the group is preceded by a <b>-</b> character.</p> <h2>OPTIONS</h2>
<p>Does not implement options. But it takes into account the <b>install_weak_deps</b> setting. If <b>install_weak_deps</b> is set to <b>false</b>, weak dependencies are ignored during the calculation of the set of leaf packages.</p> <h2>WHY IS THIS USEFUL?</h2>
<p>The list gives you a nice overview of what is installed on your system without flooding you with anything required by the packages already shown. The following list of arguments basically says the same thing in different ways:</p> <ul> <li>All the packages on this list is either needed by you, other users of the system or not needed at all -- if it was required by another installed package it would not be on the list.</li> <li>If you want to uninstall anything from your system (without breaking dependencies) it must involve at least one package on this list.</li> <li>If there is anything installed on the system which is not needed it must be on this list -- otherwise it would be required as a dependency by another package.</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
