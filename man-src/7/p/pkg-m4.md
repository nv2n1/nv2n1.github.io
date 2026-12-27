---
title: "pkg.m4(7)"
name: "pkg-m4"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pkg-m4/"
description: "pkg.m4 – autoconf macros for using pkgconf"
---

<p><code>pkg.m4</code> – autoconf macros for using pkgconf</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>PKG_PREREQ</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_PROG_PKG_CONFIG</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_CHECK_MODULES</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_CHECK_MODULES_STATIC</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_INSTALLDIR</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_NOARCH_INSTALLDIR</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_CHECK_VAR</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_WITH_MODULES</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_HAVE_WITH_MODULES</code></td> <td></td> </tr>
</table><table> <tr> <td><code>PKG_HAVE_DEFINE_WITH_MODULES</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pkg.m4</code> is a collection of autoconf macros which help to configure compiler and linker flags for development libraries. This allows build systems to detect other dependencies and use them with the system toolchain.</p> <h2>AUTOCONF MACROS</h2> <h3>PKG_PREREQ(MIN-VERSION)</h3>
<p>Checks that the version of the <code>pkg.m4</code> autoconf macros in use is at least MIN-VERSION. This can be used to ensure a particular <code>pkg.m4</code> macro will be available.</p> <h3>PKG_PROG_PKG_CONFIG([MIN-VERSION])</h3>
<p>Checks for an implementation of <code>pkg-config</code> which is at least MIN-VERSION or newer.</p> <h3>PKG_CHECK_MODULES(VARIABLE-PREFIX, MODULES [,ACTION-IF-FOUND [,ACTION-IF-NOT-FOUND]])</h3> <h3>PKG_CHECK_MODULES_STATIC(VARIABLE-PREFIX, MODULES [,ACTION-IF-FOUND [,ACTION-IF-NOT-FOUND]])</h3>
<p>Checks whether a given module set exists, and if so, defines <code>CFLAGS</code> and <code>LIBS</code> variables prefixed by <code>VARIABLE-PREFIX</code> with the output from <code>--cflags</code> and <code>--libs</code> respectively.</p>
<p>The optional <code>ACTION-IF-FOUND</code> and <code>ACTION-IF-NOT-FOUND</code> arguments are shell fragments that should be executed if the module set is found or not found.</p>
<p>If <code>$PKG_CONFIG</code> is not defined, the <code>PKG_PROG_PKG_CONFIG</code> macro will be executed to locate a <code>pkg-config</code> implementation.</p>
<p>The <code>PKG_CHECK_MODULES_STATIC</code> macro provides the same behaviour as <code>PKG_CHECK_MODULES</code> with static linking enabled via the <code>--static</code> flag.</p> <h3>PKG_INSTALLDIR(DIRECTORY)</h3>
<p>Defines the variable $pkgconfigdir as the location where a package should install pkg-config .pc files.</p>
<p>By default the directory is $libdir/pkgconfig, but the default can be changed by passing the <code>DIRECTORY</code> parameter.</p>
<p>This value can be overridden with the <code>--with-pkgconfigdir</code> configure parameter.</p> <h3>PKG_NOARCH_INSTALLDIR(DIRECTORY)</h3>
<p>Defines the variable $noarch_pkgconfigdir as the location where a package should install pkg-config .pc files.</p>
<p>By default the directory is $datadir/pkgconfig, but the default can be changed by passing the <code>DIRECTORY</code> parameter.</p>
<p>This value can be overridden with the <code>--with-noarch-pkgconfigdir</code> configure parameter.</p> <h3>PKG_CHECK_VAR(VARIABLE, MODULE, CONFIG-VARIABLE, [ACTION-IF-FOUND], [ACTION-IF-NOT-FOUND])</h3>
<p>Retrieves the value of the <code>pkg-config</code> variable <code>CONFIG-VARIABLE</code> from <code>MODULE</code> and stores it in the <code>VARIABLE</code> variable.</p>
<p>Note that repeated usage of <code>VARIABLE</code> is not recommended as the check will be skipped if the variable is already set.</p> <h3>PKG_WITH_MODULES(VARIABLE-PREFIX, MODULES, [ACTION-IF-FOUND],[ACTION-IF-NOT-FOUND], [DESCRIPTION], [DEFAULT])</h3>
<p>Prepares a &quot;--with-&quot; configure option using the lowercase <code>VARIABLE-PREFIX</code> name, merging the behaviour of <code>AC_ARG_WITH</code> and <code>PKG_CHECK_MODULES</code> in a single macro.</p> <h3>PKG_HAVE_WITH_MODULES(VARIABLE-PREFIX, MODULES, [DESCRIPTION], [DEFAULT])</h3>
<p>Convenience macro to trigger <code>AM_CONDITIONAL</code> after a <code>PKG_WITH_MODULES check.</code> <code>VARIABLE-PREFIX</code> is exported as a make variable.</p> <h3>PKG_HAVE_DEFINE_WITH_MODULES(VARIABLE-PREFIX, MODULES, [DESCRIPTION], [DEFAULT])</h3>
<p>Convenience macro to trigger <code>AM_CONDITIONAL</code> and <code>AC_DEFINE</code> after a <code>PKG_WITH_MODULES check.</code> <code>VARIABLE-PREFIX</code> is exported as a make variable.</p>
