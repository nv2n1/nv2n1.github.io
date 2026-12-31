---
title: "ecm(7)"
name: "ecm"
section: "7"
letter: "e"
url: "/docs/linux/man/7-ecm/"
description: "ecm – Extra CMake Modules"
---

<p>ecm – Extra CMake Modules</p> <h2>INTRODUCTION</h2>
<p>The Extra CMake Modules package, or ECM, adds to the modules provided by CMake, including ones used by <b>find_package()</b> to find common software, ones that can be used directly in <b>CMakeLists.txt</b> files to perform common tasks and toolchain files that must be specified on the commandline by the user.</p>
<p>In addition, it provides common build settings used in software produced by the KDE community.</p>
<p>While the driving force of this module is to reduce duplication in CMake scripts across KDE software, it is intended to be useful for any software that uses the CMake build system.</p> <h2>USAGE</h2>
<p>To use ECM, add the following to your <b>CMakeLists.txt</b>:</p> 
<pre>find_package(ECM REQUIRED NO_MODULE)
set(CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
</pre>
<p>(note that you may want to append <b>${ECM_MODULE_PATH}</b> to <b>CMAKE_MODULE_PATH</b> rather than discarding the existing value). You can then just include the modules you require, or use <b>find_package()</b> as needed. For example:</p> 
<pre>include(ECMInstallIcons)
</pre>
<p>Developers of KDE software will often want to use the KDE standard settings provided by ECM; they can do the following:</p> 
<pre>find_package(ECM REQUIRED NO_MODULE)
set(CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
include(KDEInstallDirs)
include(KDECompilerSettings)
include(KDECMakeSettings)
</pre>
<p>Note that any combination of the above includes can be used if you only want some of the settings. Some of the functionality of <b>KDECMakeSettings</b> &lt;#kde-module:KDECMakeSettings&gt; can also be selectively disabled.</p> <h3>Organization</h3>
<p>ECM provides four different types of modules.</p> <ul> <li>Core modules provide helpful macros for use in project CMake scripts. See <b><a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)&gt; for more information.</li> <li>Find modules extend the functionality of CMake’s <b>find_package()</b> command. See <b><a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)&gt; for more information.</li> <li>KDE modules provide common settings for software produced by KDE; much of this may also be useful to other projects. See <b><a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)&gt; for more information.</li> <li>Toolchain files change the build tools and targets used by CMake. See <b><a href="/docs/linux/man/7-ecm-toolchains/">ecm-toolchains</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-toolchains/">ecm-toolchains</a>(7)&gt; for more information.</li>
</ul><p>The <b>${ECM_MODULE_DIR}</b>, <b>${ECM_FIND_MODULE_DIR}</b> and <b>${ECM_KDE_MODULE_DIR}</b> variables may be used instead of <b>${ECM_MODULE_PATH}</b> if you only need some of this functionality.</p> <h2>DEVELOPMENT</h2>
<p>The <b><a href="/docs/linux/man/7-ecm-developer/">ecm-developer</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-developer/">ecm-developer</a>(7)&gt; manual contains more information about developing for Extra CMake Modules.</p> <h2>LICENSE</h2>
<p>All code is licensed under the BSD 3-Clause license &lt;https://opensource.org/licenses/BSD-3-Clause&gt;.</p> <h2>LINKS</h2> <ul> <li>Home page: &lt;https://commits.kde.org/extra-cmake-modules&gt;</li> <li>Documentation: &lt;https://api.kde.org/ecm/&gt;</li> <li>Mailing list: &lt;https://mail.kde.org/mailman/listinfo/kde-buildsystem&gt;</li> <li>IRC channel: #kde-devel on Libera Chat</li> <li>Git repository: &lt;https://commits.kde.org/extra-cmake-modules&gt;</li>
</ul><h2>Copyright</h2>
<p>KDE Developers</p>
