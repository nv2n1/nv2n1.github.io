---
title: "kded5(8)"
name: "kded5"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kded5/"
description: "kded5 – KDE daemon - triggers Sycoca database updates when needed."
---

<p>kded5 – KDE daemon - triggers Sycoca database updates when needed.</p> <h2>SYNOPSIS</h2>
<pre><code>kded5 [--check]</code></pre><h2>DESCRIPTION</h2>
<p><b>kded5</b> consolidates several small services in one process. These are mostly D-Bus services provided by KDED modules, but it also manages sycoca (a binary cache of servicetypes, MIME types and services used by KService) and KConfig update scripts as needed.</p>
<p>For sycoca, it monitors the directories containing .desktop files. When a file is added/removed, it waits 5 seconds (in case of a series of updates), and then launches <b>kbuildsycoca5</b> to update the sycoca.</p>
<p>For KConfig, it checks newly-installed update files, i.e. the *.upd files used to update configuration files of users when the configuration file formats changes, and runs the KConfig update utility to perform the updates.</p>
<p>Those tasks are also run when <b>kded5</b> is started to ensure that the user configuration is up to date.</p>
<p>You do not normally need to run <b>kded5</b> directly; Plasma desktop sessions run it automatically, and it is started on demand when an application attempts to use a D-Bus interface provided by it or one of its modules.</p> <h2>OPTIONS</h2>
<p><b>--check</b></p>
<p>Check the sycoca database, updating it if necessary, and exit.</p> <h2>CONFIGURATION</h2>
<p><b>kded5</b> can be configured with the kded5rc ini-style configuration file. On UNIX® systems, this can be found at <i>$XDG_CONFIG_HOME</i>/kded5rc; if <i>$XDG_CONFIG_HOME</i> is not set, this defaults to ~/.config/kded5rc.</p>
<p>Configuration file entries are read on-demand, so changes can be made while <b>kded5</b> is running. However, all the current configuration options only really affect the startup behaviour of <b>kded5</b>.</p>
<p>The <b>[General]</b> section has the following options:</p>
<p><b>CheckSycoca</b></p>
<p>Whether to update sycoca at startup (default: <b>true</b>).</p>
<p><b>CheckUpdates</b></p>
<p>Whether to perform outstanding KConfig updates at startup (default: <b>true</b>).</p>
<p><b>CheckFileStamps</b></p>
<p>Whether to check file timestamps when performing the initial sycoca update (default: <b>true</b>). See the documentation for <b>kbuildsycoca5</b> for more details.</p>
<p><b>DelayedCheck</b></p>
<p>Whether to delay the initial sycoca update until about a minute after starting (default: <b>false</b>).</p>
<p>Each module also has a <b>[Module-</b><b></b><i>name</i><b>]</b> section in kded5rc, where <i>name</i> is the name of the module's desktop file without the .desktop extension. This contains an <b>autoload</b> option that specifies whether the module should be automatically loaded when <b>kded5</b> is started (default: <b>false</b>). Note that this setting can also be changed via <b>kded5</b>'s D-Bus interface.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kbuildsycoca5/">kbuildsycoca5</a></b>(8), <b><a href="/docs/linux/man/8-kdeinit5/">kdeinit5</a></b>(8)</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>AUTHORS</h2>
<p><b>David Faure</b> &lt;faure@kde.org&gt;</p>
<p>Maintainer</p>
<p><b>Waldo Bastian</b> &lt;bastian@kde.org&gt;</p>
<p>Original author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>https://bugs.kde.org</p>
