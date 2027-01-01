---
title: "gdm3(8)"
name: "gdm3"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdm3/"
description: "gdm3 – GNOME Display Manager"
---

<p>gdm3 – GNOME Display Manager</p> <h2>SYNOPSIS</h2>
<pre><code>gdm3</code></pre><h2>DESCRIPTION</h2>
<p><b>gdm3</b> is the equivalent of <b><a href="/docs/linux/man/1-xdm/">xdm</a></b>(1x) or <b>wdm</b>(1x), but uses the GNOME libraries to provide a GNOME look-and-feel. It provides the GNOME equivalent of a &quot;login:&quot; prompt.</p>
<p><b>gdm3</b> reads <i>/etc/gdm3/custom.conf</i> for its configuration. For each local display, gdm starts an X server and runs a minimal GNOME session including a graphical greeter. If configured so, the main gdm process also listens for XDMCP requests from remote displays. These requests can either be direct, causing <b>gdm3</b> to start a session on the remote display, or indirect, causing a chooser to be opened.</p>
<p>When managing a display, <b>gdm3</b> attempts to execute <i>/etc/gdm3/Init/</i><i>display</i>, or <i>/etc/gdm3/Init/Default</i> if that does not exist. When a user logs in, <b>gdm3</b> first attempts <i>/etc/gdm3/PreSession/</i><i>display</i> (or <i>/etc/gdm3/PreSession/Default</i>), and then one of the sessions defined in <i>/usr/share/xsessions</i>. When the session has completed, <b>gdm</b> attempts to run <i>/etc/gdm3/PostSession/</i><i>display</i>, or <i>/etc/gdm3/PostSession/</i><i>Default</i>.</p>
<p><b>gdm3</b> maintains information about the displays it is managing in <i>/var/lib/gdm3</i>. This includes xauth information, so this directory is not readable to normal users.</p>
<p><b>gdm3</b> uses PAM to perform authentication using the config file <i>/etc/pam.d/gdm3</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>XAUTHORITY</dt> 
<dd>Upon session startup, GDM sets the XAUTHORITY environment variable to a session-specific file in <i>/run/gdm3</i>. <p>Applications and scripts that assume this file is set to <i>~/.Xauthority</i> will not work. To access the display you need both DISPLAY and XAUTHORITY variables.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Kasper Petersen &lt;mkp@SunSITE.auc.dk&gt;</p>
<p>This manual page written by Steve Haslam &lt;araqnid@debian.org&gt; for Debian GNU/Linux. Updated by Raphaël Hertzog &lt;hertzog@debian.org&gt;, Ryan Murray &lt;rmurray@debian.org&gt;, Josselin Mouette &lt;joss@debian.org&gt; and Vincent Lefevre &lt;vincent@vinc17.net&gt;.</p>
