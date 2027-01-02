---
title: "armagetronad-dedicated.real(6)"
name: "armagetronad-dedicated-real"
section: "6"
letter: "a"
url: "/docs/linux/man/6-armagetronad-dedicated-real/"
description: "armagetronad-dedicated – an Armagetron Advanced dedicated game server"
---

<p>armagetronad-dedicated – an Armagetron Advanced dedicated game server</p> <h2>SYNOPSIS</h2>
<p>/etc/init.d/armagetronad-dedicated start|stop|restart|force-reload|status</p><p>armagetronad-dedicated [-h, --help] [-v, --version] [--doc] [--fastforward] [--benchmark] [--record] [--playback]</p><h2>DESCRIPTION</h2>
<p>The Armagetron Advanced dedicated server runs from an initscript -- to enable running it on boot, edit <b>/etc/default/armagetronad-dedicated</b>.</p>
<p>The server program will read default settings from <b>/etc/armagetronad/settings_dedicated.cfg</b>. Modifications and custom server settings should be implemented in the file <b>/etc/armagetronad/settings_custom.cfg</b>.</p>
<p>To edit configuration on-the-fly or make time-sensitive temporary changes, it's best to log onto the server from the armagetronad client and log on as an administrator (using the password set in the server configuration). Console input is not available when running the server as a daemon.</p>
<p>Before each round is started, the file <b>/etc/armagetronad/everytime.cfg</b> is read; it may be useful to use this for things like randomly changing maps or other quickly changing settings.</p> <h2>OPTIONS</h2>
<p>Note: Only options that are relevant for invoking armagetron-dedicated via the command line (and not the initscript) are documented here. See <b>armagetronad-dedicated --help</b> for a complete reference.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version number.</dd> 
<dt><b>--doc</b></dt> 
<dd>Print documentation for all console commands. These are also configuration settings for config files.</dd> 
<dt><b>--fastforward </b><i>TIME</i><i></i></dt> 
<dd>Lets time run very fast until the given time is reached.</dd> 
<dt><b>--benchmark</b></dt> 
<dd>Renders frames as they were recorded.</dd> 
<dt><b>--record </b><i>FILENAME</i><b></b></dt> 
<dd>Creates a DEBUG recording while running.</dd> 
<dt><b>--playback </b><i>FILENAME</i><b></b></dt> 
<dd>Plays back a DEBUG recording.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/armagetronad/settings_dedicated.cfg</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p>armagetronad(6)</p>
<p>Armagetron Advanced is documented fully by the provided HTML docs, found under /usr/share/doc/armagetronad-common/html/.</p>
<p>A thorough guide to running a server can be found on the Armagetron Advanced wiki: http:wiki.armagetronad.netindex.phpServer_Administration_Guide and: http:wiki.armagetronad.netindex.phpAdvanced_Server_Administration_Guide</p> <h2>AUTHOR</h2>
<p>Armagetron Advanced was written by Manuel Moos &lt;z-man@users.sourceforge.net&gt; and the Armagetron Advanced development team.</p>
<p>This manual page was adapted from the original HTML version by Marcelo E. Magallon &lt;mmagallo@debian.org&gt; (and later Christine Spang &lt;spang@mit.edu&gt;), for the Debian GNU/Linux system (but may be used by others).</p>
