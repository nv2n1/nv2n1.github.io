---
title: "WindowMaker(1)"
name: "windowmaker"
section: "1"
letter: "w"
url: "/docs/linux/man/1-windowmaker/"
description: "wmaker – X11 window manager with a NEXTSTEP look"
---

<p>wmaker – X11 window manager with a NEXTSTEP look</p> <h2>SYNOPSIS</h2>
<pre><code>wmaker [-options]</code></pre><h2>DESCRIPTION</h2>
<p>Window Maker is a X11 window manager with a NEXTSTEP look. It tries to emulate NeXT's look as much as possible, but it deviates from it as necessary.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display</b><i> host:display.screen</i></dt> 
<dd>specify display to use. On multiheaded machines, Window Maker will automatically manage all screens. If you want Window Maker to manage only a specific screen, you must supply the screen number you want to have managed with the <b>-display</b> command line argument. For example, if you want Window Maker to manage only screen 1, start it as: <pre>wmaker -display :0.1
    </pre> </dd> 
<dt><b>--dont-restore</b></dt> 
<dd>do not restore saved session</dd> 
<dt><b>--global_defaults_path</b></dt> 
<dd>print the path where the files for the default configuration are installed and exit</dd> 
<dt><b>--help</b></dt> 
<dd>print the list of command line options supported, one per line, and exit</dd> 
<dt><b>--locale</b><i> locale</i></dt> 
<dd>specify the locale (i18n language) to use; Window Maker will also set the variable <b>LANG</b> which will be inherited by all applications started from Window Maker</dd> 
<dt><b>--no-autolaunch</b></dt> 
<dd>do not launch at start-up the applications that were marked in the configuration as autolanched</dd> 
<dt><b>--no-clip</b></dt> 
<dd>do not show the workspace Clip</dd> 
<dt><b>--no-dock</b></dt> 
<dd>do not show the application Dock</dd> 
<dt><b>--no-drawer</b></dt> 
<dd>disable the Drawers in the Dock</dd> 
<dt><b>--static</b></dt> 
<dd>do not update or save automatically the configuration</dd> 
<dt><b>--version</b></dt> 
<dd>display Window Maker's version number and exit</dd> 
<dt><b>--visual-id</b></dt> 
<dd>specify the ID of the visual to use; see <b><a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a></b>(1) for a list of visuals available in your display</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/GNUstep/Defaults/WindowMaker</b></dt> 
<dd>general Window Maker defaults.</dd> 
<dt><b>~/GNUstep/Defaults/WMState</b></dt> 
<dd>information about the Dock and Clip. DON'T edit this while running Window Maker. It will be overwritten.</dd> 
<dt><b>~/GNUstep/Defaults/WMRootMenu</b></dt> 
<dd>Contains the name of the file to read the root menu from or the menu itself, in property list format.</dd> 
<dt><b>~/GNUstep/Defaults/WMWindowAttributes</b></dt> 
<dd>Attributes for different application classes and instances. Use the Attribute Editor (right drag the application's title bar, select Attributes) instead of modifying this file directly. There are just a few options not available using the Attributes Editor.</dd> 
<dt><b>/etc/GNUstep/Defaults/</b></dt> 
<dd>All the above-mentioned files are READ from here if not found except for WMState, which is COPIED from here. No matter where they are read from, if it's necessary to write configuration changes back into this files, user's files will be written to.</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/autostart</b></dt> 
<dd>This script is automatically executed when Window Maker is started.</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/exitscript</b></dt> 
<dd>This script is automatically executed immediately before Window Maker is exited. <b>Note:</b> If you need to run something that requires the X server to be running from this script, make sure you do not use the <i>SHUTDOWN</i> command from the root menu to exit Window Maker. Otherwise, the X server might be shut down before the script is executed.</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/</b></dt> 
<dd>The menu file indicated in WMRootMenu is looked for here...</dd> 
<dt><b>/usr/share/WindowMaker/</b></dt> 
<dd>and here, in that order. Unless, the indicated path is an absolute path.</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/Pixmaps/</b></dt> 
<dd>Window Maker looks for <b>pixmaps</b> here</dd> 
<dt><b>~/GNUstep/Library/Icons/</b></dt> 
<dd>Window Maker looks for <b>icons</b> here</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/Backgrounds/</b></dt> 
<dd>Window Maker looks for backgrounds here</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/Styles/</b></dt> 
<dd>Window Maker looks for style files here (not true... it looks like it does, but you have to specify the full path anyway, it's just a place to keep things nicely ordered)</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/Themes/</b></dt> 
<dd>Window Maker looks for theme files here (ibid)</dd> 
<dt><b>/usr/share/WindowMaker/Pixmaps/</b></dt> 
<dd>System-wide (Window Maker-specific) pixmaps are located here</dd> 
<dt><b>/usr/share/WindowMaker/Styles/</b></dt> 
<dd>System wide styles are here</dd> 
<dt><b>/usr/share/WindowMaker/Themes/</b></dt> 
<dd>Guess... ;-)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>WMAKER_USER_ROOT</dt> 
<dd>specifies the initial path for the Defaults directory. &quot;Defaults/&quot; is appended to this variable to determine the actual location of the databases. If the variable is not set, it defaults to &quot;~/GNUstep&quot;</dd> 
<dt>GNUSTEP_USER_APPS</dt> 
<dd>specifies the location of the user's GNUstep Apps directory. If this variable is empty, it defaults to ~/GNUstep/Applications.</dd> 
<dt>GNUSTEP_LOCAL_APPS</dt> 
<dd>specifies the location of the system-wide <b>local</b> GNUstep Apps directory (this is useful, for example, in those cases where the system-wide location is really a network wide location). If this variable is empty, it defaults to /usr/local/GNUstep/Local/Applications.</dd> 
<dt>GNUSTEP_SYSTEM_APPS</dt> 
<dd>specifies the location of the system-wide GNUstep Apps directory. If this variable is empty, it defaults to /usr/GNUstep/System/Applications.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The Window Maker User Guide</p>
<p>The Window Maker FAQ</p>
<p><b>WPrefs</b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b>wxcopy</b>(1), <b>wxpaste</b>(1), <b>geticonset</b>(1), <b>seticons</b>(1), <b>getstyle</b>(1), <b>setstyle</b>(1), <b>wmsetbg</b>(1), <b>wmgenmenu</b>(1), <b>wmmenugen</b>(1), <b>wdread</b>(1), <b>wdwrite</b>(1)</p> <h2>AUTHOR</h2>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;, Dan Pascu &lt;dan@windowmaker.info&gt; with contributions from many people around the Internet.</p>
<p>This manual page was created by Marcelo E. Magallon, &lt;mmagallo@debian.org&gt; and is maintained by the Window Maker team.</p>
