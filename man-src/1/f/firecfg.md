---
title: "firecfg(1)"
name: "firecfg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firecfg/"
description: "Firecfg – Desktop integration utility for Firejail software."
---

<p>Firecfg – Desktop integration utility for Firejail software.</p> <h2>SYNOPSIS</h2>
<pre><code>firecfg [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Firecfg is the desktop integration utility for Firejail sandbox. It allows the user to sandbox applications automatically by clicking on desktop manager icons and menus.</p>
<p>The integration covers: <br/>
</p>

<p>- programs started in a terminal - typing &quot;firefox&quot; would be enough to start a sandboxed Firefox browser</p><p>- programs started by clicking on desktop manager menus - all major desktop managers are supported</p>
<p>- programs started by clicking on file icons in file manager - only Cinnamon, KDE, LXDE/LXQT, MATE and XFCE desktop managers are supported in this moment</p> <p>Note: The examples use <b>sudo</b>, but <b>doas</b> is also supported.</p>
<p>To set it up, run &quot;sudo firecfg&quot; after installing Firejail software. The same command should also be run after installing new programs. If the program is supported by Firejail, the symbolic link in /usr/local/bin will be created.</p>
<p>To configure the list of programs used by firecfg when creating symlinks, see <b>FILES</b> and <b>SYNTAX</b>.</p>
<p>For user-driven manual integration, see <b>DESKTOP INTEGRATION</b> section in <b>man 1 firejail</b>.</p> <h2>DEFAULT ACTIONS</h2>
<p>The following actions are implemented by default by running sudo firecfg:</p>

<p>- set or update the symbolic links for desktop integration;</p><p>- add the current user to Firejail user access database (firecfg --add-users);</p>
<p>- fix desktop files in $HOME/.local/share/applications/ (firecfg --fix). <br/> - automatically loads and forces the AppArmor profile &quot;firejail-default&quot;.</p>  <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-users user [user]</b></dt> 
<dd>Add the list of users to Firejail user access database. <p>Example: <br/> $ sudo firecfg --add-users dustin lucas mike eleven</p>  </dd> 
<dt><b>--bindir=directory</b></dt> 
<dd>Create and search symbolic links in directory instead of the default location /usr/local/bin. Directory should precede /usr/bin and /bin in the PATH environment variable.  </dd> 
<dt><b>--clean</b></dt> 
<dd>Remove all firejail symbolic links.  </dd> 
<dt><b>--fix</b></dt> 
<dd>Fix .desktop files. Some .desktop files use full path to executable. Firecfg will check .desktop files in /usr/share/applications/, replace full path by name if it is in PATH, and write result to $HOME/.local/share/applications/. This action is done by default when running &quot;sudo firecfg&quot;. We have it as a separate option for regular users.  </dd> 
<dt><b>--fix-sound</b></dt> 
<dd>Create a proper ~/.config/pulse/client.conf file without shm support. On some PulseAudio versions, shared memory support (shm) breaks the process ID namespace. PulseAudio software was designed a long time ago, and the introduction of PID namespace in Linux kernel breaks their design. This was reportedly fixed in PulseAudio version 9. If you have sound problems on your system, run &quot;firecfg --fix-sound&quot; command in a terminal, followed by logout/login in order to apply the changes.</dd> 
<dt><b>--guide</b></dt> 
<dd>Guided configuration for new users. <p>Example: <br/> $ sudo firecfg --guide</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print options end exit.</dd> 
<dt><b>--list</b></dt> 
<dd>List all firejail symbolic links</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.   </dd>
</dl>
<p>Example:</p>
<p>$ sudo firecfg <br/> /usr/local/bin/firefox created <br/> /usr/local/bin/vlc created <br/> [...] <br/> $ firecfg --list <br/> /usr/local/bin/firefox <br/> /usr/local/bin/vlc <br/> [...] <br/> $ sudo firecfg --clean <br/> /usr/local/bin/firefox removed <br/> /usr/local/bin/vlc removed <br/> [...]</p> <h2>SYNTAX</h2>
<p>Configuration file syntax:</p>
<p>A line that starts with <b>#</b> is considered a comment. <br/> A line that starts with <b>!PROGRAM</b> means to ignore &quot;PROGRAM&quot; when creating symlinks and fixing .desktop files. <br/> A line that starts with anything else is considered to be the name of an executable and firecfg will attempt to create a symlink for it.</p>
<p>For example, to prevent firecfg from creating symlinks for &quot;firefox&quot; and &quot;patch&quot; while attempting to create a symlink for &quot;myprog&quot;, the following lines could be added to /etc/firejail/firecfg.d/10-my.conf:</p>

<p>!firefox
<br/>
!patch</p><p>myprog</p> <p>Note that certain programs may use different naming schemes for their .desktop file compared to the main executable. To ensure that both files are handled in the same manner, it is recommended to list both names in the configuration. For example, if Spectacle has its main executable at /usr/bin/spectacle and its .desktop file at /usr/share/applications/org.kde.spectacle.desktop, then the following lines can to be used to ignore both:</p>

<p>!org.kde.spectacle
<br/>
!spectacle</p> <h2>FILES</h2>
<p>Configuration files are searched for and parsed in the following paths:</p>

<p>1. /etc/firejail/firecfg.d/*.conf (in alphabetical order)
<br/>
2. /etc/firejail/firecfg.config</p>
<p>The programs that are supported by default are listed in /etc/firejail/firecfg.config. It is recommended to leave it as is and put all customizations inside /etc/firejail/firecfg.d/.</p>
<p>Profile files are also searched in the user configuration directory:</p>

<p>3. ~/.config/firejail/*.profile</p>
<p>For every <b>PROGRAM.profile</b> file found, firecfg attempts to create a symlink for &quot;PROGRAM&quot;, as if &quot;PROGRAM&quot; was listed in a configuration file.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firemon</b>(1), <b>firejail-profile</b>(5), <b>firejail-login</b>(5), <b>firejail-users</b>(5), <b>jailcheck</b>(1)</p>
