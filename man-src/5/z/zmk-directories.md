---
title: "zmk.Directories(5)"
name: "zmk-directories"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-directories/"
description: "Directories – module providing names and rules for common directories"
---

<p><code>Directories</code> – module providing names and rules for common directories</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
$(eval $(call ZMK.Import,Directories))</code></pre><h2>DESCRIPTION</h2>
<p>The module <code>Directories</code> provides names and rules for commonly used directories. Is is used indirectly by other targets, to know where to install files of various types, but can be also imported and used directly for custom rules.</p>
<p>All directories are derived from the value of <code>prefix</code>. The default value is <i>/usr/local</i>, which is suitable for locally-built and installed software packages. Linux distribution packages are compiled with prefix of <i>/usr</i>, along with dedicated values of <code>sysconfdir</code> and other variables. This customization is usually handled by invoking the <i>configure</i> script with specific command-line options.</p> <h2>TARGETS</h2>
<p>This module provides targets that create all the directories mentioned below, also taking into account the <code>$(DESTDIR)</code> variable.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>DESTDIR</h3>
<p>Temporary staging location used while building software packages. It is prepended to all installation targets, to allow them to be redirected to another directory, usually without root privileges.</p> <h3>prefix</h3>
<p>Prefix of all the other directories.</p>
<p>The default value is <i>/usr/local</i>.</p> <h3>exec_prefix</h3>
<p>Prefix of directories where executables are installed.</p>
<p>The default value is <i>$(prefix)</i>.</p> <h3>bindir</h3>
<p>Directory with programs available to all users.</p>
<p>The default value is <i>$(exec_prefix)/bin</i>.</p> <h3>sbindir</h3>
<p>Directory with programs available to system administrators.</p>
<p>The default value is <i>$(exec_prefix)/sbin</i>.</p> <h3>libexecdir</h3>
<p>Directory with programs used not directly invoked by the user.</p>
<p>The default value is <i>$(exec_prefix)/libexec</i>.</p>
<p>This directory differs between two major distribution lines, RedHat and Debian and their respective derivatives. The former uses <i>/usr/libexec</i> while the latter uses <i>/usr/lib</i>.</p> <h3>datarootdir</h3>
<p>Directory several classes of data files.</p>
<p>The default value is <i>$(prefix)/share</i>.</p> <h3>datadir</h3>
<p>Directory with architecture independent data files.</p>
<p>The default value is <i>$(datarootdir)</i>.</p> <h3>sysconfdir</h3>
<p>Directory with system configuration files.</p>
<p>The default value is <i>$(prefix)/etc</i>.</p>
<p>In distribution packaging this directory is typically overridden to be detached from prefix and hold the literal value <i>/etc</i>.</p> <h3>sharedstatedir</h3>
<p>Directory with system state shared among machines on the network. Virtually extinct, do not use it.</p>
<p>The default value is <i>$(prefix)/com</i>.</p> <h3>localstatedir</h3>
<p>Directory with persistent system state, private to the current machine.</p>
<p>The default value is <i>$(prefix)/var</i>.</p> <h3>runstatedir</h3>
<p>Directory with ephemeral system state, private to the current machine.</p>
<p>The default value is <i>$(prefix)/run</i>.</p> <h3>includedir</h3>
<p>Directory with C, C++ and Objective C header files.</p>
<p>The default value is <i>$(prefix)/include</i>.</p> <h3>docdir</h3>
<p>Directory with documentation specific to the project.</p>
<p>The default value is <i>$(prefix)/doc/$(Project.Name)</i>. Since the value depends on Project.Name, it is only defined when Project.Name is non-empty.</p> <h3>infodir</h3>
<p>Directory with documentation in the Info format.</p>
<p>The default value is <i>$(prefix)/doc/info</i>.</p> <h3>libdir</h3>
<p>Directory with static or dynamic libraries.</p>
<p>The default value is <i>$(exec_prefix)/lib</i>.</p>
<p>This directory differs between Linux distributions. Some distributions differentiate between 32bit and 64bit libraries while others store libraries in a directory named after the architecture triplet they are compiled for. It is common for one system to use a mixture of directories used at the same time, mainly to adhere to file system hierarchy standards.</p> <h3>localedir</h3>
<p>Directory with localization catalogs, including message translation tables.</p>
<p>The default value is <i>$(datarootdir)/locale</i>.</p> <h3>mandir</h3>
<p>Directory root for manual pages. Actual manual pages are stored in sub-directories named after the manual section number.</p>
<p>The default value is <i>$(datarootdir)/man</i>.</p> <h3>man1dir .. man9dir</h3>
<p>Directory with manual pages of a specific section.</p>
<p>The default value is <i>$(mandir)/man1</i> .. <i>$(mandir)/man9</i>.</p> <h2>EXAMPLES</h2>
<p>The following example illustrates a way to install the program <i>foo</i> to the directory with programs available to all the users. The <i>order-only</i> prerequisite ensures that the target directory is created.</p> <pre>include z.mk

$(eval $(call ZMK.Import,Directories))

$(DESTDIR)$(bindir)/foo: foo | $(DESTDIR)$(bindir)
	install $&lt; $@</pre> <h2>HISTORY</h2>
<p>The <code>Directories</code> module first appeared in zmk 0.3</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
