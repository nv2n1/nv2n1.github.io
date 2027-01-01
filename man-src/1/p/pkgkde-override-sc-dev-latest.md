---
title: "pkgkde-override-sc-dev-latest(1)"
name: "pkgkde-override-sc-dev-latest"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgkde-override-sc-dev-latest/"
description: "pkgkde-override-sc-dev-latest – loosen kde-sc-dev-latest Break restrictions"
---

<p>pkgkde-override-sc-dev-latest – loosen kde-sc-dev-latest Break restrictions</p> <h2>SYNOPSIS</h2>
<pre><code>pkgkde-override-sc-dev [-bbase_version] [-vversion]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgkde-override-sc-dev-lastest</b> is a helper utility which can be used to generate a dummy <i>kde-sc-dev-latest</i> package without <i>Breaks</i> field that is present in the original version. Original <i>kde-sc-dev-latest</i> package is used to force KDE Software Compilation modules to be built against the latest version of the KDE Development Platform modules without bumping versions of a bunch build dependencies for each KDE SC module. However, while original <i>kde-sc-dev-latest</i> does not cause problems when building in clean chroots, the restrictions imposed by its <i>Breaks</i> field might be undesirable on the maintainer system when:</p>
<ul> <li>the maintainer wants to (test)build KDE module version X.Y.A against KDE Development Platform X.Y.B where (A &gt; B);</li> <li>the maintainer builds a new upstream version of the some KDE Development Platform module on the system that has an old version of some KDE Development Platform packages installed. For example, even if kdepimlibs does not build depend on kdebase-workspace-dev, original <i>kde-sc-dev-latest</i> may prevent kdepimlibs X.Y.A to be built on the system which has kdebase-workspace X.Y.B (where A &gt; B) installed.</li>
</ul>
<p>By default, <b>pkgkde-override-sc-dev-latest</b> generates a dummy <i>kde-sc-dev-latest</i> package in the current working directory that is based on the current &quot;candidate&quot; version of the original <i>kde-sc-dev-latest</i> (as per apt-cache policy). You may specify a base version with the <i>-b</i> option. The resulting dummy <i>kde-sc-dev-latest</i> override package will have &quot;<i>base_version</i>+override&quot; as its version unless another one is specified with <i>-v</i> option. Once the package is generated, you can install it like:</p>

<pre>  # dpkg --install kde-sc-dev_&lt;version&gt;+override_all.deb
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i>base_version</i>, <b>--basever</b>=<i>base_version</i></dt> 
<dd>The version of the original <i>kde-sc-dev-latest</i> package to base an override package on. It must be available in the APT database on the system. You may also pass special value &quot;latest&quot; to select the latest available version in the APT database. If you specify &quot;priority&quot;, the latest version with the highest priority will be selection. By default (if this option is not specified), candidate version is selected</dd> 
<dt><b>-v</b><i>version</i>, <b>--version</b>=<i>version</i></dt> 
<dd>Generate an override package with the specified &quot;<i>version</i>+override&quot; rather than default &quot;<i>base_version</i>+override&quot; version.</dd>
</dl> <h2>AUTHOR</h2>
<p>Modestas Vainius &lt;modax@debian.org&gt;</p>
