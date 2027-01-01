---
title: "menufile(5)"
name: "menufile"
section: "5"
letter: "m"
url: "/docs/linux/man/5-menufile/"
description: "menufile – entry in the Debian menu system"
---

<p>menufile – entry in the Debian menu system</p> <h2>SYNOPSIS</h2>
<p>~/.menu/*</p><p>/etc/menu/*</p><p>/usr/lib/menu/*</p><p>/usr/share/menu/*</p><p>/usr/share/menu/default/*</p><h2>DESCRIPTION</h2>
<p>Menu files add entries to the Debian menu system. The system administrator can place menu files in /etc/menu/ to override menu files that packages add to /usr/share/menu/. The user can place menu files in ~/.menu/ to override all other menu files.</p>
<p>Please read the Debian menu manual available in /usr/share/doc/menu/html for the complete specification of menu files.</p>
<p>The menu files are usually named after the Debian package that contains the programs listed in them. In it, you can list several &quot;menu entries&quot; that specify a specific item in the menu structure. Each menu entry specifies which packages it depends on; if that package are not installed, the menu entry will be ignored by <b><a href="/docs/linux/man/1-update-menus/">update-menus</a></b>(1). (In a menu entry you can specify pseudo-packages that start with &quot;local.&quot;; update-menus will always use those menu entries). If you wish to remove an item from the menu entirely, make an empty menu file with the same name as the file you want to override.</p> <h2>Examples</h2>
<p>Dosemu could install the following menu file as /usr/share/menu/dosemu:</p>

<pre> ?package(dosemu):needs=&quot;text&quot; section=&quot;Applications/Emulators&quot; \
title=&quot;Dosemu&quot; command=&quot;dosemu&quot;
 ?package(dosemu):needs=&quot;X11&quot; section=&quot;Applications/Emulators&quot; \
title=&quot;Dosemu&quot; command=&quot;xdos&quot;</pre>
<p>The system administrator wants to override this file to change how dosemu is run, so /etc/menu/dosemu is created:</p>

<pre> ?package(dosemu):needs=&quot;text&quot; section=&quot;Applications/Emulators&quot; \
title=&quot;Dosemu&quot; command=&quot;dosemu -A&quot;
 ?package(dosemu):needs=&quot;X11&quot;  section=&quot;Applications/Emulators&quot; \
title=&quot;Dosemu&quot; command=&quot;xdos -A&quot;</pre>
<p>A user does not want Dosemu to appear in the menus at all, so the user creates an empty file named <i>~/.menu/dosemu</i>.</p> <h2>FORMAT</h2>
<p>A menu file consists of 0 or more lines of the following format:</p> <p><b>?package(package-name):var1=value1 var2=value2 </b> ...</p>
<dl> 
<dt>needs</dt> 
<dd>Specify what kind of environment the program require. This variable must be defined, and should be one of the following:</dd>
</dl> <dl> 
<dt>needs=&quot;text&quot;</dt> 
<dd>Program requires a terminal</dd> 
<dt>needs=&quot;x11&quot;</dt> 
<dd>Program requires a X server</dd> 
<dt>needs=&quot;vc&quot;</dt> 
<dd>Program requires a Linux console (i.e.: svgalib programs)</dd> 
<dt>needs=&quot;wm&quot;</dt> 
<dd>The program is a window manager.</dd> 
<dt>needs=&quot;fvwmmodule&quot;</dt> 
<dd>The program is a fvwm compatible module.</dd>
</dl> <dl> 
<dt>section</dt> 
<dd>The section in which the menu entry should appear. See <b>MENU LAYOUT</b> for preferred section names.</dd> 
<dt>icon</dt> 
<dd>An icon for this menu entry. If no icon is available, just don't define this.</dd> 
<dt>title</dt> 
<dd>The title of the program that will appear on the menus. Keep it short. If two menu entries share the same title and section, the one that best fits the available display will be used. So in the example above with two menu entries that both have the menu id &quot;title&quot;, if X is available, the X11 one will be used; otherwise the text one will be used. Must be defined.</dd> 
<dt>command</dt> 
<dd>The command to be executed when this menu entry is selected.</dd> 
<dt>hints</dt> 
<dd>A comma-separated list of hints on how grouping menu entries; see the manual.</dd>
</dl> <h2>MENU LAYOUT</h2>
<p>The <b>authoritative</b> list of Debian's menu structure is maintained in the Debian Menu sub-policy document which is part of the Debian Policy package. The menu structure below is included only for convenience. Please do not put your packages into any other sections.</p>
<p>Use `/' to separate sub-menu names, for example, &quot;Applications/Editors&quot; or &quot;Games/Arcade&quot;.</p>
<p> <br/> <i>Applications</i> <br/> <i>Accessibility</i> <br/> <i>Amateur Radio</i> <br/> <i>Data Management</i> <br/> <i>Editors</i> <br/> <i>Education</i> <br/> <i>Emulators</i> <br/> <i>File Management</i> <br/> <i>Graphics</i> <br/> <i>Mobile Devices</i> <br/> <i>Network</i> <br/> <i>Communication</i> <br/> <i>File Transfer</i> <br/> <i>Monitoring</i> <br/> <i>Web Browsing</i> <br/> <i>Web News</i> <br/> <i>Office</i> <br/> <i>Programming</i> <br/> <i>Project Management</i> <br/> <i>Science</i> <br/> <i>Astronomy</i> <br/> <i>Biology</i> <br/> <i>Chemistry</i> <br/> <i>Data Analysis</i> <br/> <i>Electronics</i> <br/> <i>Engineering</i> <br/> <i>Geoscience</i> <br/> <i>Mathematics</i> <br/> <i>Medicine</i> <br/> <i>Physics</i> <br/> <i>Social</i> <br/> <i>Shells</i> <br/> <i>Sound</i> <br/> <i>System</i> <br/> <i>Administration</i> <br/> <i>Hardware</i> <br/> <i>Language Environment</i> <br/> <i>Monitoring</i> <br/> <i>Package Management</i> <br/> <i>Security</i> <br/> <i>Terminal Emulators</i> <br/> <i>Text</i> <br/> <i>TV and Radio</i> <br/> <i>Viewers</i> <br/> <i>Video</i> <br/> <i>Web Development</i> <br/> <i>Games</i> <br/> <i>Action</i> <br/> <i>Adventure</i> <br/> <i>Blocks</i> <br/> <i>Board</i> <br/> <i>Card</i> <br/> <i>Puzzles</i> <br/> <i>Simulation</i> <br/> <i>Strategy</i> <br/> <i>Tools</i> <br/> <i>Toys</i> <br/> <i>Help</i> <br/> <i>Screen</i> <br/> <i>Saving</i> <br/> <i>Locking</i> <br/> <i>Window Managers</i> <br/> <i>FVWM Modules</i> <br/> <i>Window Maker</i></p>
 <h2>NOTES</h2>
<p>If you want to specify an icon or hotkey for a sub-menu (for example, the Editors sub-menu), just use the same syntax but leave the command empty:</p>

<pre>?package(mypackage):needs=&quot;X11&quot; section=&quot;Applications&quot; \
 icon=&quot;/usr/share/pixmaps/icon.xpm&quot; hotkey=&quot;E&quot; title=&quot;Editors&quot;</pre>

<p>Whenever any menu files are changed, you must run <b><a href="/docs/linux/man/1-update-menus/">update-menus</a></b>(1)</p> <h2>FILES</h2>
<p>(Earlier listed files override later files with the same names.)</p>
<p><i>~/.menu/*</i></p>
<p>Menu files added by the user.</p><p><i>/etc/menu/*</i></p><p>Menu files added by the system administrator.</p><p><i>/usr/lib/menu/*</i></p><p>Architecture-dependant menu files provided by other Debian packages.</p><p><i>/usr/share/menu/*</i></p><p>Architecture-independant menu files provided by other Debian packages.</p><p><i>/usr/share/menu/default/*</i></p><p>Menu files provided by the menu package.</p> <h2>AUTHORS</h2>
<p>Joost Witteveen &lt;joostje@debian.org&gt;, based on work by Lars Wirzenius &lt;liw@iki.fi&gt;. Now maintained by Bill Allombert &lt;ballombe@debian.org&gt;.</p>
<p>(Man page by Joey Hess, &lt;joeyh@debian.org&gt;)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-update-menus/">update-menus</a></b>(1), <b>/usr/share/doc/menu/html/index.html</b></p>
