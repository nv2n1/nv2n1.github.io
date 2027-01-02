---
title: "debbugsconfig(8)"
name: "debbugsconfig"
section: "8"
letter: "d"
url: "/docs/linux/man/8-debbugsconfig/"
description: "debbugsconfig – copy basic debbugs configuration files from templates"
---

<p>debbugsconfig – copy basic debbugs configuration files from templates</p> <h2>SYNOPSIS</h2>
<pre><code>debbugsconfig</code></pre><h2>DESCRIPTION</h2>
<p><b>debbugsconfig</b> will copy basic debbugs configuration files from templates if the files do not already exist, and will also create BTS user documentation in HTML and text. It should be run on installation and whenever <i>/etc/debbugs/config</i> or <i>/etc/debbugs/text</i> are changed.</p> <h2>FILES</h2>
<p><b>debbugsconfig</b> creates the following template configuration files in <i>$gConfigDir</i> (<i>/etc/debbugs</i> by default):</p> <dl> 
<dt><i>config</i></dt> 
<dd>General debbugs configuration file.</dd> 
<dt><i>text</i></dt> 
<dd>Longer messages output by debbugs.</dd> 
<dt><i>Maintainers</i></dt> 
<dd>Index of maintainers for each package. This will typically be automatically generated.</dd> 
<dt><i>Maintainers.override</i></dt> 
<dd>Manual overrides for the maintainer index.</dd> 
<dt><i>pseudo-packages.description</i></dt> 
<dd>Descriptions of any entries in the system's maintainer index that do not correspond to “real” packages. For example, the Debian Project uses pseudo-packages for bugs against facilities such as the Debian web site, the mailing list archives, and the bug tracking system itself.</dd> 
<dt><i>sources</i></dt> 
<dd>Index of source packages corresponding to each package. This may be used when several packages are produced from a single source, in which case the bug tracking system will group them together with links in the web front-end.</dd>
</dl> <p><b>debbugsconfig</b> creates the following template state files in <i>$gSpoolDir</i> (<i>/var/lib/debbugs/spool</i> by default):</p> <dl> 
<dt><i>nextnumber</i></dt> 
<dd>The file which records the tracking number that will be assigned to the next incoming bug report.</dd> 
<dt><i>index.archive.realtime</i></dt> 
<dd>Real-time index of archived bugs. Created empty.</dd> 
<dt><i>index.db.realtime</i></dt> 
<dd>Real-time index of non-archived bugs. Created empty.</dd>
</dl> <p><b>debbugsconfig</b> creates the following documents in <i>$gWebDir</i> (<i>/var/lib/debbugs/www</i> by default):</p> <dl> 
<dt><i>index.html</i></dt> 
<dd>Main contents page.</dd> 
<dt><i>Access.html</i>, <i>bug-log-access.txt</i></dt> 
<dd>Description of how to access bug reports.</dd> 
<dt><i>Reporting.html</i>, <i>bug-reporting.txt</i></dt> 
<dd>Advice on reporting bugs.</dd> 
<dt><i>server-control.html</i>, <i>bug-maint-mailcontrol.txt</i></dt> 
<dd>Introduction to the bug control and manipulation mail server.</dd> 
<dt><i>server-refcard.html</i>, <i>bug-mailserver-refcard.txt</i></dt> 
<dd>Mail servers' reference card.</dd> 
<dt><i>server-request.html</i>, <i>bug-log-mailserver.txt</i></dt> 
<dd>Introduction to the bug system request server.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>debbugsconfig</b> was originally written by Darren Benham and later rewritten by Josip Rodin. Colin Watson wrote this man page.</p>
