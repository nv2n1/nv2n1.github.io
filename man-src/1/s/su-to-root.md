---
title: "su-to-root(1)"
name: "su-to-root"
section: "1"
letter: "s"
url: "/docs/linux/man/1-su-to-root/"
description: "su-to-root – A simple script to give an `interactive' front-end to su. It can be used in menu entry commands to ask for the root password"
---

<p>su-to-root – A simple script to give an `interactive' front-end to su. It can be used in menu entry commands to ask for the root password</p> <h2>SYNOPSIS</h2>
<pre><code>su-to-root [-X] [-p &lt;user&gt;] -c &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Most menu entries simply start an editor or a game or whatever. But some menu entries would like to give the user the ability to change important settings in the system, that require root privileges. <b>su-to-root</b> can be used to ask for the root password.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c &lt;command&gt;</dt> 
<dd>The command to execute as a string. This option is mandatory.</dd> 
<dt>-p &lt;user&gt;</dt> 
<dd>The name of the user to change to, instead of root.</dd> 
<dt>-X</dt> 
<dd>The command is a X11 program that does not require a terminal. This is to be used with menu entries that declare needs=&quot;X11&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SU_TO_ROOT_X</dt> 
<dd>Select the su-like program called by <i>su-to-root -X</i>. Supported values are <i>gksu</i>, <i>kdesu</i>, <i>kde4su</i>, <i>ktsuss</i>, <i>sux</i>, <i>sudo-askpass</i>, <i>gksudo</i> and <i>kdesudo</i>. <i>kde4su</i> denotes the KDE4 version of <b>kdesu</b>. <i>sudo-askpass</i> require <b>ssh-askpass</b> to be installed.</dd> 
 
<dd>When this variable is not set <b>su-to-root</b> will currently try to use <i>gksu</i>, <i>kdesu</i>, <i>kde4su</i>, <i>ktsuss</i>, <i>sux</i> and the built-in code, in that order with the exception that under a KDE session, <i>kdesu</i> and <i>kde4su</i> are preferred over <i>gksu</i>.</dd> 
 
<dd>The exact set of programs to try and their order is subject to change without notice.</dd> 
<dt>SU_TO_ROOT_SU</dt> 
<dd>Select the su-like program used in text mode. Supported values are <i>sudo</i>, <i>sux</i> and <i>su</i>, the later being the default.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/su-to-rootrc</dt> 
 
<dt>~/.su-to-rootrc</dt> 
<dd><b>su-to-root</b> will source these files at startup in this order. This lets you define and modify the environment variables above without restarting your X session.</dd>
</dl> <h2>COPYING</h2>
<p><b>su-to-root</b> is distributed under the GNU General Public License. (GPL 2.0 or greater).</p> <h2>AUTHORS</h2>
<p>Joost Witteveen &lt;joostje@debian.org&gt;</p>
<p>X11 support by Morten Brix Pedersen and Bill Allombert &lt;ballombe@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>update-menus</b>(1), <b>menufile</b>(5), <b>/usr/share/doc/menu/html</b></p>
