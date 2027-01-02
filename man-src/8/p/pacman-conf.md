---
title: "pacman-conf(8)"
name: "pacman-conf"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pacman-conf/"
description: "pacman-conf – query pacman's configuration file"
---

<p>pacman-conf – query pacman's configuration file</p> <h2>SYNOPSIS</h2>
<p>pacman-conf [options] [&lt;directive&gt; ...]</p><pre><code>pacman-conf (--repo-list|--help|--version)</code></pre><h2>DESCRIPTION</h2>
<p><i>pacman-conf</i> is a utility for parsing the <i>pacman</i> configuration file and returning script-friendly output. It is designed to properly handle non-trivial configuration features such as variable interpolation and the use of the Include directive, and guarantees that it will return the same configuration values which <i>pacman</i> itself would use.</p>
<p><i>pacman-conf</i> will output the fully-resolved contents of the configuration file by default, or, if provided with the name of a configuration directive, output the contents of the given directive alone.</p> <h2>OPTIONS</h2>
<p><b>-c, --config</b> &lt;path&gt;</p>
<p>Specify an alternate configuration file.</p>
<p><b>-R, --rootdir</b> &lt;path&gt;</p>
<p>Specify an alternate installation root (default is /).</p>
<p><b>-r, --repo</b> &lt;repository&gt;</p>
<p>Query options for a specific repository.</p>
<p><b>-v, --verbose</b></p>
<p>Always shown directive names.</p>
<p><b>-l, --repo-list</b></p>
<p>List configured repositories.</p>
<p><b>-h, --help</b></p>
<p>Output syntax and command line options.</p>
<p><b>-V, --version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLES</h2>
<p>pacman-conf -r core Usage</p>
<p>Show the value of the Usage configuration option for core repository.</p>
<p>pacman-conf HoldPkg</p>
<p>Show the value of the HoldPkg configuration option.</p> <h2>SEE ALSO</h2>
<p><b>pacman.conf</b>(5)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
