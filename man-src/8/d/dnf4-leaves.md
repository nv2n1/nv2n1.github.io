---
title: "dnf4-leaves(8)"
name: "dnf4-leaves"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-leaves/"
description: "dnf4-leaves – DNF leaves Plugin"
---

<p>dnf4-leaves – DNF leaves Plugin</p>
<p>List installed packages not required by any other installed package.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf leaves</code></pre><h2>DESCRIPTION</h2>
<p><i>leaves</i> lists all the packages installed on your system which are not required as a dependency of another installed package. However two or more packages might depend on eachother in a dependency cycle. Packages in such cycles, which are not required by any other package, are also listed.</p> <h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <h2>WHY IS THIS USEFUL?</h2>
<p>The list gives you a nice overview of what is installed on your system without flooding you with anything required by the packages already shown. The following list of arguments basically says the same thing in different ways:</p> <ul> <li>All the packages on this list is either needed by you, other users of the system or not needed at all – if it was required by another installed package it would not be on the list.</li> <li>If you want to uninstall anything from your system (without breaking dependencies) it must involve at least one package on this list.</li> <li>If there is anything installed on the system which is not needed it must be on this list – otherwise it would be required as a dependency by another package.</li>
</ul><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
