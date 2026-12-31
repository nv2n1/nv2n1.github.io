---
title: "synaptic(8)"
name: "synaptic"
section: "8"
letter: "s"
url: "/docs/linux/man/8-synaptic/"
description: "synaptic – graphical management of software packages"
---

<p>synaptic – graphical management of software packages</p> <h2>SYNOPSIS</h2>
<pre><code>synaptic [options]</code></pre><h2>DESCRIPTION</h2>
<p>Synaptic is a frontend for the apt package managent system. It allows you to perform all actions of the command line tool apt-get in a graphical environment. This includes installing, upgrading, downgrading and removing of single packages or even upgrading your whole system.</p>
<p>A manual with detailed instructions can be found in the help menu of Synaptic.</p>
 <h2>OPTIONS</h2>
<p>Synaptic accepts all of the standard GTK toolkit command line options as well as the following:</p>
<dl> 
<dt><b>-f</b>, <b>--filter-file</b>=<i>filename</i></dt> 
<dd>specify an alternative filter settings file</dd> 
<dt><b>-i</b>, <b>--initial-filter</b>=<i>int</i></dt> 
<dd>apply the filter with number <i>int</i> at startup</dd> 
<dt><b>-o</b>, <b>--option</b>=<i>option</i></dt> 
<dd>set an internal option (experts only)  </dd>
</dl> <h2>AUTHORS</h2>
<p>Synaptic was originally developed by Alfredo K. Kojima &lt;kojima@conectiva.com.br&gt;. His last official release was 0.16. Michael Vogt &lt;mvo@debian.org&gt; took over his CVS version, that already included a nearly complete port to GTK. Michael completed the port and added new features. See the <i>NEWS</i> file for the user visible changes from that point on. Conectiva is still involved in the development of synaptic. Gustavo Niemeyer &lt;niemeyer@conectiva.com&gt; is doing a great deal of work.</p>
<p>All development is done at https://github.com/mvo5/synaptic</p>
<p>This manual page was originally written by Wybo Dekker &lt;wybo@servalys.nl&gt; and Michael Vogt &lt;mvo@debian.org&gt; and modified by Sebastian Heinlein &lt;sebastian.heinlein@campus.lmu.de&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2004 Conectiva S/A</p>
<p>Copyright (C) 2002-2025 Michael Vogt</p>
<p>There is NO warranty. You may redistribute this software under the terms of the GNU General Public License. For more information about these matters, see the files named COPYING.</p>
