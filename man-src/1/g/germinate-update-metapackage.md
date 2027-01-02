---
title: "germinate-update-metapackage(1)"
name: "germinate-update-metapackage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-germinate-update-metapackage/"
description: "germinate-update-metapackage – update a set of metapackages generated from seeds"
---

<p><code>germinate-update-metapackage</code> – update a set of metapackages generated from seeds</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>germinate-update-metapackage</code></td> <td>[<code>--vcs</code>] [<code>--output-directory</code> <var>dir</var>] [<var>dist</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>germinate-update-metapackage</code> assists with the construction and update of “metapackages” (packages consisting solely of a list of dependencies) from a list of seed packages. It updates binary package stanzas in debian/control to reflect the current contents of the seeds, and updates debian/changelog with a description of the changes it made.</p>
<p><code>germinate-update-metapackage</code> requires a configuration file, called update.cfg, in the current directory. The format is described below.</p>
<p>If a non-option argument is given, it specifies the distribution for which metapackages should be generated (e.g. “unstable”).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--nodch</code></dt> 
<dd>Don't modify debian/changelog.</dd> 
<dt><code>--vcs</code></dt> 
<dd>Check out seeds from a version control system rather than fetching them directly from a URL. Requires <code>bzr</code> or <code>git</code>, as appropriate, to be installed. The version control system to use is guessed from the <code>seed_base</code> URL defined in the configuration file, trying <code>git</code> then <code>bzr</code> if the URL is ambiguous. For <code>git</code>, the part after the rightmost ‘.’ character of <code>seed_dist</code>, if any, is treated as the branch name to check out; this rather strange style is for backward compatibility.</dd> 
<dt><code>--bzr</code></dt> 
<dd>Check out seeds from the <code>bzr</code> branch defined in the configuration file rather than fetching them directly from the URL defined there. Requires <code>bzr</code> to be installed. This option is deprecated and is retained for backward compatibility; use <code>--vcs</code> instead.</dd> 
<dt><code>-o</code>, <code>--output-directory</code> <var>dir</var></dt> 
<dd>Output the package lists in the specified directory.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>update.cfg uses Python's ConfigParser configuration file syntax, supporting interpolation as defined by SafeConfigParser. It should have a <code>DEFAULT</code> section with a <code>dist</code> key indicating the default distribution, and a <var>dist</var> section (corresponding to that distribution). It may also have a <var>dist</var><code>/vcs</code> or <var>dist</var><code>/bzr</code> section which can override the <code>seed_base</code> and <code>seed_dist</code> values from the <var>dist</var> section if the <code>--vcs</code> or <code>--bzr</code> option respectively is given. For backward compatibility, if <code>--vcs</code> is given, then <var>dist</var><code>/bzr</code> will also be consulted.</p>
<p>The following keys are recognised in distribution sections:</p>
<dl> 
<dt><code>seeds</code> (mandatory)</dt> 
<dd>Pass these seeds to the germinator for processing.</dd> 
<dt><code>output_seeds</code> (optional, deprecated)</dt> 
<dd>Generate metapackages for these seeds. If not specified, the value of <code>seeds</code> is used. This option is usually no longer necessary now that the value of <code>seeds</code> is automatically expanded for seed inheritance.</dd> 
<dt><code>architectures</code> (mandatory)</dt> 
<dd>Generate metapackages for these architectures.</dd> 
<dt><code>archive_base/default</code> (optional)</dt> 
<dd>Use this URL as the default base for fetching package indices from the archive; for examples of valid URLs, see <code>deb</code> lines in /etc/apt/sources.list, or the <var>MIRROR</var> argument to <a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8).</dd> 
<dt><code>archive_base/</code><var>arch</var> (optional)</dt> 
<dd>Use this URL as the base for fetching package indices from the archive for the specified architecture. For each architecture being processed, at least one of <code>archive_base/default</code> and <code>archive_base/</code><var>arch</var> must be present. To try multiple URLs, separate them with commas or spaces; the newest version of each package across all archives will win. Note that <a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8) will only use the first archive.</dd> 
<dt><code>seed_base</code> (mandatory)</dt> 
<dd>The base URL for fetching seeds. To try multiple URLs (for example if a seed branch includes another branch stored at a different location), separate them with commas or spaces.</dd> 
<dt><code>seed_dist</code> (optional)</dt> 
<dd>The tail of the URL for fetching seeds. This will be appended to <code>seed_base</code>. You will often want to interpolate the value of <code>dist</code> into this value using ConfigParser's <code>%(dist)s</code> syntax. If not specified, the value of <code>dist</code> is used.</dd> 
<dt><code>dists</code> (optional)</dt> 
<dd>The distributions from which to fetch package indices. Listing multiple distributions may be useful, for example, when examining both a released distribution and its security updates. If not specified, the value of <code>dist</code> is used.</dd> 
<dt><code>components</code> (mandatory)</dt> 
<dd>The archive components from which to fetch package indices.</dd> 
<dt><code>seed_map/</code><var>seed</var> (optional, deprecated)</dt> 
<dd>The seeds to be used as input for the metapackage corresponding to <var>seed</var>. If specified, this will typically be the list of seeds from which <var>seed</var> inherits, plus <var>seed</var> itself. This option is usually no longer necessary; use a <code>Task-Seeds</code> header in the seed file instead.</dd> 
<dt><code>metapackage_map/</code><var>seed</var> (optional, deprecated)</dt> 
<dd>The metapackage name to output for <var>seed</var>. If not specified, <code>germinate-update-metapackage</code> will look for the name of the source package in which it is being run, remove &quot;meta&quot; from the end, and append the seed name. This option is usually no longer necessary; use a <code>Task-Metapackage</code> header in the seed file instead.</dd>
</dl> <h2>EXAMPLE</h2>
<p>At the time of writing, the following configuration file is used to generate the <code>kubuntu-meta</code> source package in the Ubuntu archive:</p> <pre>[DEFAULT]
dist: resolute

[resolute]
seeds: desktop full active
architectures: i386 amd64 powerpc armhf arm64 ppc64el
seed_base: https://ubuntu-archive-team.ubuntu.com/seeds/
seed_dist: kubuntu.%(dist)s
archive_base/default: http://archive.ubuntu.com/ubuntu/
archive_base/ports: http://ports.ubuntu.com/ubuntu-ports/
archive_base/powerpc: %(archive_base/ports)s
archive_base/armhf: %(archive_base/ports)s
archive_base/arm64: %(archive_base/ports)s
archive_base/ppc64el: %(archive_base/ports)s
components: main restricted universe

[resolute/bzr]
seed_base: bzr+ssh://bazaar.launchpad.net/~kubuntu-dev/ubuntu-seeds/ bzr+ssh://bazaar.launchpad.net/~ubuntu-core-dev/ubuntu-seeds/
seed_dist: kubuntu.%(dist)s</pre> <h2>AUTHORS</h2>
<p>Gustavo Franco ⟨stratus@debian.org⟩ <br/> Colin Watson ⟨cjwatson@canonical.com⟩</p>
<p><code>germinate-update-metapackage</code> is copyright © 2004, 2005, 2006, 2007, 2008 Canonical Ltd. and copyright © 2006 Gustavo Franco. See the GNU General Public License version 2 or later for copying conditions. A copy of the GNU General Public License is available in /usr/share/common-licenses/GPL.</p>
