---
title: "germinate-pkg-diff(1)"
name: "germinate-pkg-diff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-germinate-pkg-diff/"
description: "germinate-pkg-diff – compare seeds against currently installed packages"
---

<p><code>germinate-pkg-diff</code> – compare seeds against currently installed packages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>germinate-pkg-diff</code></td> <td>[<code>-l</code> <var>file</var>] [<code>-m</code> {<code>i</code>|<code>r</code>|<code>d</code>}] [<code>-a</code> <var>arch</var>] [<var>seeds</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>germinate-pkg-diff</code> compares the expansion of a list of seed packages against the set of packages installed on the current system. When constructing seeds for a software distribution, it can be used to iteratively find packages installed on developers' systems that should be included in the seeds.</p>
<p>A list of seeds against which to compare may be supplied as non-option arguments. Seeds from which they inherit will be added automatically. The default is ‘desktop’.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-l</code>, <code>--list</code> <var>file</var></dt> 
<dd>Read the list of currently installed packages from <var>file</var>. The default is to read the output of <code>dpkg</code> <code>--get-selections</code>, and any supplied file should be in the same format.</dd> 
<dt><code>-m</code>, <code>--mode</code> {<code>i</code>|<code>r</code>|<code>d</code>}</dt> 
<dd>Set the output mode as follows: <dl> 
<dt><code>i</code></dt> 
<dd>Show the <code>dpkg</code> selections needed to install just these seeds. List unseeded but installed files as “deinstall”, and seeded but uninstalled files as “install”.</dd> 
<dt><code>r</code></dt> 
<dd>List unseeded but installed files as “install”, and seeded but uninstalled files as “deinstall”.</dd> 
<dt><code>d</code></dt> 
<dd>Show the differences between the packages specified by the seeds and the list of installed packages, in a somewhat <code>diff</code>-like format.</dd> </dl> </dd> 
<dt><code>-S</code>, <code>--seed-source</code> <var>source</var>,...</dt> 
<dd>Fetch seeds from the specified sources. The default is https://ubuntu-archive-team.ubuntu.com/seeds/.</dd> 
<dt><code>-s</code>, <code>--seed-dist</code> <var>dist</var></dt> 
<dd>Fetch seeds for distribution <var>dist</var>. The default is <code>ubuntu.resolute</code>.</dd> 
<dt><code>-d</code>, <code>--dist</code> <var>dist</var>,...</dt> 
<dd>Operate on the specified distributions. The default is <code>resolute</code>. Listing multiple distributions may be useful, for example, when examining both a released distribution and its security updates.</dd> 
<dt><code>-a</code>, <code>--arch</code> <var>arch</var></dt> 
<dd>Operate on architecture <var>arch</var>. The default is <code>amd64</code>.</dd>
</dl> <h2>BUGS</h2>
<p><code>--mode</code> <code>r</code> is useless as <code>dpkg</code> <code>--set-selections</code> input.</p> <h2>AUTHORS</h2>
<p>Lamont Jones ⟨lamont@ubuntu.com⟩ <br/> Colin Watson ⟨cjwatson@canonical.com⟩</p>
<p><code>germinate-pkg-diff</code> is copyright © 2004, 2005, 2006, 2007, 2008 Canonical Ltd. See the GNU General Public License version 2 or later for copying conditions. A copy of the GNU General Public License is available in /usr/share/common-licenses/GPL.</p>
