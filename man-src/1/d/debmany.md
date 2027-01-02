---
title: "debmany(1)"
name: "debmany"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debmany/"
description: "debmany – select manpages or documentation files from installed packages, packages from the repository or .deb-files for viewing using \"man\", \"sensible-pager\" or an alternative viewer."
---

<p>debmany – select manpages or documentation files from installed packages, packages from the repository or .deb-files for viewing using &quot;man&quot;, &quot;sensible-pager&quot; or an alternative viewer.</p> <h2>SYNOPSIS</h2>
<pre><code>debmany --help
debmany [-v[v]] [-k|-x] [-m manpageviewer] [-o otherviewer] [-L limit] [-l lang1[,...]] package|package.deb
debmany [-v[v]] [-k|-x] [-m manpageviewer] [-o otherviewer] [-L limit] [-l lang1[,...]] -z [package|package.deb]</code></pre><h2>DESCRIPTION</h2>
<p>Select a manpage or files in /usr/share/doc from a Debian package for viewing with &quot;man&quot;, &quot;sensible-pager&quot; or an alternative viewer. The list of files is displayed in a dialog. Supported locations for Debian packages are: local .deb-file, a package in the repository or an installed package.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display a short usage guide and exit</dd> 
<dt><b>-k</b></dt> 
<dd>Display the manpage using your preferred viewer (must support .gz files) if you use KDE - this is the short form of -m 'kfmclient exec man:%s'. &quot;kfmclient&quot; is a part of the package &quot;konqueror&quot; (at least in Debian Buster).</dd> 
<dt><b>-x</b></dt> 
<dd>Display the manpage using your preferred viewer (must support .gz files) if you use KDE/GNOME/Xfce - this is the short form of -m 'xdg-open man:%s'. &quot;xdg-open&quot; is a part of the package &quot;xdg-utils&quot; (at least in Debian Buster).</dd> 
<dt><b>-m manpageviewer</b></dt> 
<dd>Optionally set a manpage viewer. The viewer must support .gz files. You must define the complete request. &quot;%s&quot; gets replaced with the path to the manpage. If &quot;%s&quot; is missing &quot; %s&quot; is appended to the manpageviewer. The manpageviewer must be enclosed with &quot;&quot; or '' - see examples. If you use a graphical viewer you must ensure that you have access to your desktop (if necessary: sux or ssh with X-forwarding)</dd> 
<dt><b>-o otherviewer</b></dt> 
<dd>Optionally set a viewer for other files (/usr/share/doc).</dd> 
<dt><b>-L limit</b></dt> 
<dd>If a file which must be downloaded exceeds this limit, you are asked if the download should start. Without unit the value is in bytes. You can append K, M, G or T to the value to change the unit.</dd> 
<dt><b>-l lang1[,...]</b></dt> 
<dd>English manpages are displayed always. If you want more languages you can specify them here. Provide a comma separated list of the folder names in the manpage folders (/usr/share/man) - e.g. de,fr or &quot;zh*&quot; if you want to see all Chinese manpages (Simplified and Traditional Chinese as well). It is safe always to use &quot;*&quot; at the end of your language. Character set versions automatically generated during installation are not available for selection.</dd> 
<dt><b>-z</b></dt> 
<dd>Zenity (a graphical dialog) is used to select the files and if necessary to enter the package name. You must have the rights to start X programs. This option combined with the parameters -k, -x or -m and -o make it possible to use debmany without console.</dd>
</dl>
<p>The manpages are temporarily extracted to a temporary directory under /tmp (or /var/tmp, if /tmp is not a directory). You can override the path if you set and export the environment variable TMPDIR or set it as a temporary variable.</p>
<p>You need to have the Debian package &quot;whiptail&quot; (preferred) or &quot;dialog&quot; as well as &quot;apt&quot; installed.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>debmany coreutils</dt> 
<dd>Show all manpages from the installed Debian package &quot;coreutils&quot; using man.</dd> 
<dt>debmany 3dchess</dt> 
<dd>Show all manpages from the package &quot;3dchess&quot; using man. Since it is not already installed the package is accessed from the repository - even downloading is done if needed.</dd> 
<dt>debmany test.deb</dt> 
<dd>Show all manpages from the local Debian package &quot;./test.deb&quot; using man.</dd> 
<dt>debmany -k sc</dt> 
<dd>Use your preferred man-viewer (for KDE users).</dd> 
<dt>debmany -g sc</dt> 
<dd>Use your preferred man-viewer (for GNOME users).</dd> 
<dt>debmany -x sc</dt> 
<dd>Use your preferred man-viewer (for KDE/GNOME/XFCE users).</dd> 
<dt>debmany -z -k</dt> 
<dd>Uses &quot;zenity&quot; to select files and to enter the package name.</dd> 
<dt>TMPDIR=~/tmp debmany -m 'konqueror man:%s' sc</dt> 
<dd>Use ~/tmp as temporary folder and Konqueror as viewer.</dd> 
<dt>alias debmany='debmany -l de -L 5M -k'; debmany -m man -l &quot;zh*&quot; foo</dt> 
<dd>Set an alias with your preferred options and override them if needed.</dd> 
<dt>vi /usr/local/bin/ask # after saving: chmod 755 ask</dt> 
<dd>#!/bin/dash <br/> read -p &quot;program to use: &quot; pgm <br/> eval $pgm &quot;$1&quot; <p>debmany -o ask <br/> Every time you select other files from a package you will be asked which program to use.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Michael Arlt.</p> <h2>LICENSE</h2>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;https://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
