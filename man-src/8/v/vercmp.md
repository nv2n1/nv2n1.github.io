---
title: "vercmp(8)"
name: "vercmp"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vercmp/"
description: "vercmp – version comparison utility"
---

<p>vercmp – version comparison utility</p> <h2>SYNOPSIS</h2>
<pre><code>vercmp [-h] [--help] &lt;version1&gt; &lt;version2&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>vercmp</i> is used to determine the relationship between two given version numbers. It outputs values as follows:</p>

<p>•&lt; 0 : if ver1 &lt; ver2</p>

<p>•= 0 : if ver1 == ver2</p>

<p>•&gt; 0 : if ver1 &gt; ver2</p>
<p>Version comparison operates as follows:</p>
 <pre>Alphanumeric:
  1.0a &lt; 1.0b &lt; 1.0beta &lt; 1.0p &lt; 1.0pre &lt; 1.0rc &lt; 1.0 &lt; 1.0.a &lt; 1.0.1
Numeric:
  1 &lt; 1.0 &lt; 1.1 &lt; 1.1.1 &lt; 1.2 &lt; 2.0 &lt; 3.0.0</pre> <p>Additionally, version strings can have an <i>epoch</i> value defined that will overrule any version comparison, unless the epoch values are equal. This is specified in an epoch:version-rel format. For example, 2:1.0-1 is always greater than 1:3.6-1.</p>
<p>Keep in mind that the <i>pkgrel</i> is only compared if it is available on both versions given to this tool. For example, comparing 1.5-1 and 1.5 will yield 0; comparing 1.5-1 and 1.5-2 will yield &lt; 0 as expected. This is mainly for supporting versioned dependencies that do not include the <i>pkgrel</i>.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Display summary of the available return codes. Must be the first option specified.</p> <h2>EXAMPLES</h2> <pre>$ vercmp 1 2
-1</pre>  <pre>$ vercmp 2 1
1</pre>  <pre>$ vercmp 2.0-1 1.7-6
1</pre>  <pre>$ vercmp 2.0 2.0-13
0</pre>  <pre>$ vercmp 4.34 1:001
-1</pre> <h2>SEE ALSO</h2>
<p><b>pacman</b>(8), <b>makepkg</b>(8), <b>libalpm</b>(3)</p>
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
