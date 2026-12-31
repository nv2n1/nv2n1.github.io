---

title: "guake(1)"
name: "guake"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guake/"
description: "guake – A drop-down terminal for GNOME environment [image: computer with guake terminal] [image]"
---

<p>guake – A drop-down terminal for GNOME environment [image: computer with guake terminal] [image]</p>
<p>Welcome to the official Guake User Documentation.</p>
<p>Guake is a dropdown terminal made for the GNOME desktop environment. Guake's style of window is based on a famous FPS game, and one of its goals is to be easy to reach and developer friendly.</p> <ul> <li>Lightweight</li> <li>Simple Easy and Elegant</li> <li>Smooth integration of terminal into GUI</li> <li></li>
</ul> <dl> 
<dt><b>Appears when you call and disappears once you are done by pressing a predefined hotkey (F12 by</b></dt> 
<dd>default)</dd>
</dl>
<ul> <li>Compiz transparency support</li> <li>Multi tab</li> <li>Plenty of color palettes</li> <li>Quick Open in your favorite text editor with a click on a file name (with line number support)</li> <li>Customizable hotkeys for tab access, reorganization, background transparency, font size,...</li> <li>Extremely configurable</li> <li>Configure Guake startup by running a bash script when Guake starts</li> <li>Multi-monitor support (open on a specified monitor, open on mouse monitor)</li> <li>Save terminal content to file</li> <li>Open URL to your browser</li>
</ul><h2>USER MANUAL</h2> <h3>What is Guake?</h3>
<p>Guake is a powerful drop-down terminal, accessible by a simple hotkey. It has been designed to be the swiss knife of any developer willing to increase its productivity.</p> <h3>Alternatives to Guake</h3>
<p>Here are some of the best terminals available on the Linux environments that bring similar features of Guake:</p> <ul> <li>Tilda &lt;https://github.com/lanoxx/tilda/&gt;</li> <li>Tilix &lt;https://github.com/gnunn1/tilix&gt;</li> <li>Yakuake &lt;https://www.kde.org/applications/system/yakuake/&gt; (For the KDE)</li> <li>GNOME Terminal &lt;https://wiki.gnome.org/Apps/Terminal&gt;</li> <li>Terminator &lt;http://gnometerminator.blogspot.com/&gt;</li>
</ul><h3>Guake 3 Features</h3>
<p>TBD: Long description of each feature</p> <h3>Single Hotkey terminal</h3>
<p>TBD:</p> <ul> <li>Appears when you call and disappears once you are done by pressing a predefined hotkey (F12 by default)</li> <li>Customizable hotkeys for tab access, reorganization, background transparency, font size,...</li>
</ul><h3>Auto-start</h3>
<p>Guake can now (&gt;=3.1) starts automatically on GNOME startup.</p> <h3>Advanced Tab Support</h3>
<p>Guake has several modes available to manage tab. You can let guake automatically rename the tab or give you own name.</p> <h3>Color Palettes</h3>
<p>Thanks to the Guake community, a huge number of Terminal palettes are provided out of the box.</p> <h3>GTK Theme</h3>
<p>Guake allows you to choose a different GTK theme than your environment.</p>
<p><b>Note:</b></p> <p>You need to restart Guake after changing the GTK theme.</p><h3>Quick Open, hyperlink and Search on web</h3>
<p>Guake automatically finds URL printed in your terminal and allow you to click on it using <b>[Ctrl]+click</b>. Many other terminals, if not all, does that already.</p> <h3>Quick-Open</h3>
<p>[image]</p>
<p>Guake is also able to find out file names and open it in your favorite code editor, such as Visual Studio Code, Atom or SublimText.</p>
<p>Guake brings this to much more, by automatically parsing output of popular system commands such as <b>gcc</b>, Python's traceback or <b>pytest</b> report, and allowing you to automatically open the file at the correct line number. Guake is even able to find the Python function name automatically when used with <b>pytest</b>. [image]</p>
<p>Even if Guake cannot parse the output, you can still ask him to open a wanted file path displayed in your terminal, provided the file exists at this path. Simply select the full path and click using the <b>[Ctrl]+click</b>, or with the contextual menu on right click. [image]</p> <h3>Contextual menu</h3>
<p>Right click also displays &quot;Search on web&quot; (if you have selected a text) and &quot;Open link&quot; (if the text under the cursor is a URL or if the selected text is a URL).</p>
<p>Guake also supports HTML-like anchor &lt;https://gist.github.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda&gt; with special characters such as:</p> 
<pre>echo -e '\e]8;;http://example.com\aThis is a link\e]8;;\a'
</pre>
<h3>HTML-like anchors</h3>
<p>You may need a recent version of the VTE (Virtual Terminal Emulator) component in you system (vte &gt;= 0.50).</p> <h3>Multi Monitor</h3>
<p>TBD: Multi-monitor support (open on a specified monitor, open on mouse monitor)</p> <h3>Hook points</h3>
<p>TBD: Configure Guake startup by running a bash script when Guake starts</p> <h3>Save Terminal Content</h3>
<p>TBD: Save terminal content to file</p> <h3>Custom Commands</h3>
<p>TBD</p> <h3>DBus commands</h3>
<p>The major features of guake are available on DBus.</p> <h3>Tab UUID</h3>
<p>Tabs are uniquely identified with a UUID. Each terminal receives this UUID in the following environment varialbe: <b>GUAKE_TAB_UUID</b>. It can be used to rename the tab from the command line using <b>--tab-index 3c542bc1-7c99-4e73-8d37-e08281bd592c</b>.</p> <h3>Per-directory <i>.guake.yml</i> file</h3>
<p>If there is a file named <i>.guake.yml</i> in the current working directory of the shell associated with a tab, Guake will try to read the title from there. The current format is very simple and it will probably change in the future:</p> 
<pre>title: &quot;My Great Project&quot;
</pre>
<h3>Installing Guake</h3> <h3>System-wide installation</h3>
<p>On wayland systems, you will need to set the hotkey for opening Guake from your window manager's global settings.</p>
<p>For GNOME:</p> <dl> 
<dt>1.</dt> 
<dd>Open Gnome Settings</dd> 
<dt>2.</dt> 
<dd>Go to Devices -&gt; Keyboard</dd> 
<dt>3.</dt> 
<dd>Scroll in the list of the keyboard shorcuts all way down to Custom Shortcuts</dd> 
<dt>4.</dt> 
<dd>Press + to add a custom shortcut</dd> 
<dt>5.</dt> 
<dd>In the Add Custom Shortcut dialog type guake-toggle for command</dd> 
<dt>6.</dt> 
<dd>Enter the name and specify a shortcut, then press Add</dd>
</dl><p>Always prefer using your package manager to install guake.</p> <h3>Debian / Ubuntu</h3>
<p>Ubuntu and Debian users will use <b>sudo apt install guake</b>.</p>
<p>Guake also has a PPA. You can add the Guake PPA to your system by entering:</p> 
<pre>$ sudo add-apt-repository ppa:linuxuprising/guake
$ sudo apt-get update
</pre>
<p>After which you will be able to install and update to the latest version of Guake on the PPA.</p> <h3>Fedora</h3>
<p>Tested in Fedora 34: We can use dnf to install it.</p> 
<pre>$ sudo dnf install guake
</pre>
<p>Then you can open it via:</p> 
<pre>$ guake
</pre>
<p>To allow global 'F12' to open the guake, go to Setting &gt;&gt; Device &gt;&gt; Keyboard &gt;&gt; Scroll to bottom &gt;&gt; &quot;+&quot; to create a new global short cut with 'F12' keybinding and command 'guake'.</p>
<p>You may notice the style may have some error. You can fix this by installing and apply custom theme.</p> 
<pre>$ sudo dnf install arc-theme gnome-tweaks
</pre>
<p>Then use</p> 
<pre>$ gnome-tweaks
</pre>
<p>to change theme to change theme to one of the yakuake will fix this.</p> <h3>Arch Linux</h3>
<p>Guake is available on <i>community</i> repository, just use: <b>sudo pacman -S guake</b> to install it.</p> <h3>Manjaro</h3>
<p>Manjaro users can use <b>pacman -S guake</b>.</p> <h3>Install from Pypi</h3>
<p>Guake is now automatically published on Pypi.</p>
<p>Please note the recommended way is to install Guake using <b>pipx</b> that will put Guake in a dedicated, isolated environment for your local user. Ensure <b>$HOME/.local/bin</b> is in your <b>PATH</b>.</p> 
<pre>$ python3 -m pip install --user pipx
$ pipx install guake
</pre>
<p>Alternatively, you can use the following command to install on a local environment:</p> 
<pre>$ pip install --user guake
</pre>
<p>Avoid using <b>pip install guake</b> without the <b>--user</b>, you may break your system.</p>
<p>You need to ensure the following points are met in your configuration:</p> <ul> <li><b>$HOME/.local/bin</b> should be in your <b>$PATH</b></li> <li></li>
</ul> <dl> 
<dt><b>You need to have some dependencies installed on your system:</b></dt> 

</dl> <ul> <li><b>gir1.2-keybinder-3.0</b></li> <li><b>gir1.2-notify-0.7</b></li> <li><b>gir1.2-vte-2.91</b></li> <li><b>libkeybinder-3.0-0</b></li> <li><b>libutempter0</b></li> <li><b>python3-setuptools</b></li> <li><b>python3-cairo</b></li> <li><b>python3-dbus</b></li> <li><b>python3-gi</b></li> <li><b>python3-pip</b></li> <li><b>python3</b></li>
</ul>
<h3>Install from source</h3>
<p>If you want to install Guake from its sources, please follow this procedure:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>First, <b>DO NOT USE TARBALLS GENERATED BY GITHUB</b> on the Release Page. They</dt> 
<dd>are automatically generated and cannot be used alone. We use a package, namely <b>PBR</b>, that requires the full git history to work. <p>Checkout the HEAD of the source tree with:</p> </dd>
</dl> 
<pre>$ git clone https://github.com/Guake/guake.git
</pre>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>make sure that you have the needed system dependencies (Python GTK, VTE, ...)</b></dt> 
<dd>installed for your system. If you are unsure about the dependencies, you can run this script to install them:</dd>
</dl> 
<pre>$ ./scripts/bootstrap-dev-[debian, arch, fedora].sh run make
</pre>
<p>Note: Insert your distribution in the square brackets.</p>
<p>To install Guake itself, use:</p> 
<pre>$ make
$ sudo make install
</pre>
<p>To uninstall, still in the source directory:</p> 
<pre>$ make
$ sudo make uninstall
</pre>
<p>Tips for a complete Guake reinstallation (without system dependencies):</p> 
<pre>$ sudo make uninstall &amp;&amp; make &amp;&amp; sudo make install
$ # Or use this shortcut:
$ make reinstall  # (do not sudo it!)
</pre>
<h3>Command Line Arguments</h3>
<p>Here is the command line interface Guake provides:</p> 
<pre>Please run guake --help to see command line interface help
</pre>
<h3>D-Bus Interface</h3>
<p>TBD: Describe the DBus interface, with message, how to use it. Recall how to send guake toggle command.</p> <h3>Frequently Asked Questions</h3> <h3>Manual keybinding</h3>
<p>If you want to trigger guake manually, for instance on system where <b>libkeybinder3</b> does not work, you can register the following snippet in your window manager</p> 
<pre>dbus-send --type=method_call --dest=org.guake3.RemoteControl \
    /org/guake3/RemoteControl org.guake3.RemoteControl.show_hide
</pre>
<p>You can use the simpler:</p> 
<pre>guake-toggle
</pre>
<p>Please note the command <i>guake -t</i> will also toggle Guake but since it initialize a bit more than just necessary, it can be slower that the two previous commands.</p> <h3>Note on Wayland</h3>
<p>There are some reports of Guake not opening when a Wayland app or empty desktop is focused. The issue has been reported on Ubuntu 17.10 LTS, Fedora 26 and Fedora 27. For more context, see issue #1041.</p>
<p>The workaround is setting a manual keybinding as described above. On Fedora 26, for example, this can be accomplished by going to <i>Settings &gt; Keyboard</i> and adding a new custom shortcut to execute <b>guake-toggle</b>.</p> <h3>Note for Archlinux users</h3>
<p>This applies to users of Archlinux based distributions too and may be of help to non Debian/Ubuntu users as well. Currently <b>make install</b> is optimized for Ubuntu, which does not mean that it cannot be used on other systems, but depending on your system you may have to tell <b>make install</b> where to install guake (the default for Ubuntu is <b>/usr/local/lib/python3.x/dist-packages/guake</b>).</p>
<p>So on Ubuntu the following commands are equivalent:</p> 
<pre>$ sudo make install
$ sudo make install PREFIX=/usr/local
</pre>
<p>On Archlinux this can be done by passing <b>/usr</b> as <b>PREFIX</b>:</p> 
<pre>$ sudo make install PREFIX=/usr
</pre>
<p>which changes the installation destination to <b>/usr/lib/python3.x/site-packages/guake</b>.</p>
<p>Note that the install script automatically determines whether to use <b>dist-packages</b> or <b>site-packages</b>.</p>
<p>For more details checkout the official PKGBUILD at archlinux.org &lt;https://www.archlinux.org/packages/community/any/guake/&gt;, the PKGBUILD on the aur &lt;http://aur.archlinux.org/packages/guake-git&gt; or this gist &lt;https://gist.github.com/aichingm/ed35ba3b136be4424b1ac947207dbca3&gt;.</p> <h3>Why Guake crashes with Tmux and Byubu?</h3>
<p>Tmux and Byobu can be used as shell instead of bash or zsh, but you should be sure to disable the &quot;use login shell&quot; option. If set, Guake will not be able to start. Use <b>dconf-editor</b> to reset this option if Guake cannot start again.</p> <h3>GTK 3 Port</h3>
<p>Early 2018, Guake has been ported GTK3, thanks to the huge work of @aichingm. Old releases and code depending on GTK2 have been put on the 0.8.x &lt;https://github.com/Guake/guake/tree/0.8.x&gt; branch of the GitHub project and will no more be actively maintained.</p>
<p>Please note that we target to support mainly the GTK and VTE versions found by default on most popular distribution such as Ubuntu or Arch Linux (currently: Ubuntu 16.04 LTS and 17.10).</p>
<p>Guake is now only compatible with Python 3.5+.</p>
<p>Port to GTK 3 and Python 3 lead naturally to skip all 1.x and 2.x version in the version of Guake: Guake 3.</p> <h3>Dropped Features from Guake 0.8.x</h3> <dl> 
<dt>•</dt> 
<dd><b>--bgimg</b> (this option has been removed from vte)</dd>
</dl><h3>Broken translations</h3>
<p>Some changes in translation system made during the Guake 3 port may have broken the welcome message in some languages (#1209).</p>
<p>Help is welcomed for updating translations in your language ! See the &quot;Update translation&quot; section below.</p> <h3>Note for maintainers</h3>
<p>Guake has drastically changed its build system with Guake 3. You may need to adapt all the integration scripts accordingly.</p>
<p>Guake now uses <b>Pipfile</b> to store it Python dependencies (except the system dependencies such as PyGTK3). It is maintained and used by <i>pipenv</i> CLI tool. It is a system more advanced than using <b>requirements.txt</b>, but this file is still generated for backward compatibility (for example: ReadTheDocs only support <b>requirements.txt</b> for the moment), by the command <b>pipenv</b> <b>requirements</b>. From then, Guake is now a classic, canon Python package (with setup.py, building distribution packages, ...).</p>
<p>It however requires system libraries, so cannot work isolated inside a virtualenv. If you look closer to the virtualenv used with <b>make dev ; make run</b>, you will see it is configured to use the system libraries using <b>pew toggleglobalsitepackages</b>.</p>
<p>If for any reason <b>pipenv</b> does not work on your platform, you can still install guake from these requirements file, but the ultimate source of truth for dependency declaration is the <b>Pipfile</b>.</p>
<p>Do not hesitate to contact me at <b>gaetan [at] xeberon.net</b>.</p> <h2>PROJECT INFORMATION</h2> <h3>History of the Project</h3>
<p>TBD: history of the project</p> <h3>Guake Change Log</h3> <h3>3.8.5</h3> <h3>New Features</h3> <ul> <li><b>--is-visible</b> option returns 1 when visible, and 0 when not</li> <li>Double click to open a new tab, without side effects in mouse enabled terminal apps</li>
</ul><h3>Known Issues</h3> <dl> 
<dt>•</dt> 
<dd>keybindings does not work with not English layout.</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Changed Toggle Hide on Lose Focus Shortcut to Shift-Ctrl-F1. Instead of change Go to tab1 shortcut, because Ctrl-F1 is in the pool Ctrl-Fn of change to tabs.</li> <li>Fix issue Ctrl+F1 does two jobs in Keyboard Shortcuts Page</li> <li>Add environment variable GUAKE_ENABLE_WAYLAND, fixed #1934</li> <li>System font applied only for last tab #1947</li> <li>Guake suddenly not starting any more due to <b>ModuleNotFoundError: No module named 'importlib_metadata'</b> #1962</li> <li>Fix vte <b>spawn_sync</b> runtime check failed: ((spawn_flags &amp; ignored_spawn_flags()) == 0)</li> <li>Fix the way PBR computes the package version.</li> <li>Eliminated redundant terminal spawning on startup</li> <li>Fix system font application issue</li> <li>Add fallback for version number finding</li> <li>Reinstated double clicking to open new tabs</li> <li>Use keycodes instead of keyvals for keybindings. This allow one to use keybindings with different keyboard layouts.</li>
</ul><h3>Notes for Package Maintainers</h3> <dl> 
<dt>•</dt> 
<dd>Switched from importlib + pbr to setuptools_scm for versioning</dd>
</dl><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>Fix for release pipeline.</dd>
</dl><h3>Security Issues</h3> <dl> 
<dt>•</dt> 
<dd>Fixed security Issue: Exposure of sensitive function, malicious user can arbitrary command via an execute_command d-bus method. #1796</dd>
</dl><h3>Translation Updates</h3> <ul> <li>Chinese Simplified (@kitty-panics)</li> <li>Croatian (@milotype)</li> <li>Dutch (@Vistaus)</li> <li>German (@m1ga, @rMb93)</li> <li>Indonesian (@rezaalmanda)</li> <li>Polish (@piotrdrag)</li> <li>Russian (@vantu5z)</li> <li>Swedish (@MorganAntonsson)</li> <li>Turkish (@Draconis-25, @ersen0)</li>
</ul><h3>3.8.4</h3>
<p>Unreleased.</p> <h3>3.8.3</h3>
<p>Unreleased.</p> <h3>3.8.2</h3>
<p>Unreleased.</p> <h3>3.8.1</h3> <h3>Release Summary</h3>
<p>Added line height and character width adjustment options</p>
<p>Fix keybinding regressions</p>
<p>Lazy focus loss to avoid closing on short-term losses</p>
<p>Moved guake.desktop.metainfo.xml to $datadir</p> <h3>New Features</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Feature request: Setting line-spacing / line-height #849</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Support of short term focus loss and avoid folding #1643</dd>
</dl>
<h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Some shortcut keys are abnormal #1939</dd>
</dl>
<h3>Notes for Package Maintainers</h3> <ul> <li>Glade layout file upgraded with 3.38.2 from last used 3.22.2, should still be valid but some things may be deprecated/renamed.</li> <li>guake.desktop.metainfo.xml has been moved to $datadir in Makefile</li>
</ul><h3>3.8.0</h3> <h3>Release Summary</h3>
<p>Add Finnish translation</p>
<p>Stopped setting GDK_BACKEND to x11 in terminals.</p> <h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>GDK_BACKEND is propagated to the shell in terminal #1871</dd>
</dl>
<h3>Translation Updates</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>fi</dd>
</dl>
<h3>3.8.0.0rc1</h3> <h3>Release Summary</h3>
<p>Adds &quot;Galizur&quot; Theme</p>
<p>Adds Shades of Purple Theme</p>
<p>Default to the system theme, make having guake deviate be optional.</p>
<p>Add copy on select option to copy to regular clipboard</p>
<p>Color Palettes: Fix &quot;Gruvbox Dark&quot; &amp; Add &quot;Gruvbox Material Dark&quot;</p>
<p>Add support for tabs in keyboard shortcuts</p>
<p>placing the appstream metainfo file in the right path according to &lt;https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#spec-component-location&gt;</p>
<p>Automatically hide the tab bar when there is only one tab</p>
<p>Add close tab to d-bus interface.</p>
<p>Fix ignored &quot;Show scrollbar&quot; after splitting vertically</p>
<p>Fix missing or malformed schema files when upgrading guake</p>
<p>Move window to correct coordinates before maximizing</p>
<p>Fixes prompting when closing a tab.</p>
<p>Fix right click menu not populating when custom commands is malformed</p>
<p>Fix trailing punctuation in URLs being included in the URL</p>
<p>Revive GUAKE_TAB_UUID</p> <h3>New Features</h3> <ul> <li>Allow reset of show-hide hot key in preferences</li> <li>Add guake background image</li> <li>adds a new color theme named &quot;Galizur&quot;</li> <li>adds the Shades of Purple converted from &lt;https://github.com/ahmadawais/shades-of-purple-iterm2&gt;</li> <li></li>
</ul> <ul> <li>Now defaults to system default theme</li> <li>New option to still allow independently setting guake's theme.</li>
</ul>
<dl> 
<dt>•</dt> 

</dl> <ul> <li>&quot;copy on selection&quot; option even if the desktop doesn't do it #43</li> <li>copy text on selection #1898</li>
</ul>
<ul> <li>Added Gruvbox dark</li> <li></li>
</ul> <dl> 
<dt>•</dt> 
<dd>Allow Ctrl-Tab as an accelerator #152</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Automatically hide the tab bar when there is only one tab #924</dd>
</dl>
<ul> <li>Add close tab to d-bus interface.</li> <li>Move the window to the correct coordinates, in the correct display, before attempting to maximize the window.</li> <li>Re-implemented the refocus functionality. <p>This functionality allows the user to return the focus to an open guake window. It happened to be partially be maintained but faced issues in the migration to Gtk3.</p> <p>The functionality was revived, partially based on commented-out code found in Guake.show_hide().</p> </li> <li>Bring back GUAKE_TAB_UUID</li>
</ul><h3>Known Issues</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>removes the broken feature, where double-clicking on the tab bar opened a new tab #1439</dd>
</dl>
<h3>Upgrade Notes</h3> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If a different theme from system default was already selected and desired, users may need to uncheck &quot;Use system default theme&quot; in properties-&gt;general</dd>
</dl>
<ul> <li>Will be disabled by default</li> <li>Will have to manually change keyboard shortcuts to use tab on existing installations</li> <li>If setting is undesired, uncheck the hide tab if one tab option in settings</li> <li>Add close tab to d-bus interface.</li> <li>Should fix the errors with malformed schema files when upgrading guake.</li>
</ul><h3>Deprecations</h3> <dl> 
<dt>•</dt> 
<dd>Default keyboard shortcut for next/previous tab is no longer ctrl+pgup/pgdn</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Adjusted Gruvbox</li> <li>placing the appstream metainfo file in the right path</li> <li>fixes #924</li> <li>Added regex for line start by &lt;word&gt; &lt;word&gt;. Refer Issue</li> <li>Fix config didn't reload when set_workspace</li> <li>Fix ineffective override of the GDK_BACKEND environment variable causing invalid pointer location and display detection (#1820)</li> <li></li>
</ul> <dl> 
<dt>•</dt> 
<dd>fixes an issue, where double-clicking in certain CLI apps would instead open a new tab #1697</dd>
</dl>
<ul> <li>fixes #1734</li> <li></li>
</ul> <ul> <li>Does not start after upgrade to 3.7.0 with pip3 due to faulty schema #1718</li> <li>(Potentially) Guake 3.6.3 missing gschemas.compiled in PyPi #1621</li>
</ul>
<dl> 
<dt>•</dt> 

</dl> <ul> <li>Guake always appears on mouse display regardless of Guake Preferences #1689</li> <li>guake follows mouse focus when have 2 monitors #1761</li> <li>Multiple monitors issue with Fedora 31 #1745</li> <li>Guake window follows mouse across monitors till it loses focus #1735</li> <li>And possibly more</li>
</ul>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Fixes #1863</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Minimal Right Click Menu, no copy or split screen #1845</dd>
</dl>
<ul> <li>Update search box to work with updated regex vte apis for v0.46+, #1752</li> <li></li>
</ul> <dl> 
<dt>•</dt> 
<dd>Open with URL includes trailing single quote (invalid URL) #1624</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Update <i>session.json</i> when directory changed, not terminal title changed #1633</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Fixes #1712</dd>
</dl><h3>Notes for Package Maintainers</h3> <ul> <li>Add close tab to d-bus interface.</li> <li>Should resolve issues with the gschemas.compiled file. Make sure that the location org.guake.gschema.xml is being saved to is user executable if guake is installed in userspace so that guake can compile and create gschemas.compiled. <p>If the destination for org.guake.gschema.xml cannot be user executable, make sure to include:</p> <p>glib-compile-schemas [schema directory]</p> <p>In the installation script, replacing [schema directory] with the place org.guake.gschema.xml is being saved.</p> </li>
</ul><h3>3.7.0</h3> <h3>Release Summary</h3>
<p>Fixes the bug when &quot;New Tab&quot; or &quot;Split Terminal&quot; resets colors set by &quot;--bgcolor&quot; command.</p>
<p>Custom colors for every terminal added. Colors are saved alongside with another tab info. &quot;Reset custom colors&quot; menu item added to hte tab context menu.</p> <dl> 
<dt><b>Resetting colors of the current page. Managing background and foreground colors of the current terminal. --reset-colors, --bgcolor-focused, --fgcolor-focused and</b></dt> 
<dd>--reset-colors-focused command line arguments added.</dd> 
<dt><b>--bgcolor-focused, --fgcolor-focused and --reset-colors-focused command line arguments</b></dt> 
<dd>renamed to --bgcolor-current, --fgcolor-current and --reset-colors-current respectively.</dd>
</dl><p>Adds an option to display only the last directory on the current path as the tab name.</p> <h3>New Features</h3> <ul> <li>Add tab selection popover in each notebook</li> <li>Add fullscreen hide tabbar option</li> <li>List new features here followed by the ticket number, for example:</li>
</ul> 
<pre>- Resetting colors of the current page.
- Setting of background and foreground colors and resetting colors of the focused terminal.
</pre>
<ul> <li>Setting of background and foreground colors and resetting colors of the current terminal (not the focused one).</li> <li>Add --select-terminal and --selected-terminal options to Guake CLI</li> <li>Adds an option to display only the last directory on the current path as the tab name.</li> <li>Reworked the tab name selection to use a drop-down menu.</li> <li>Unfullscreen through D-Bus interface, as well as through CLI.</li>
</ul><h3>Known Issues</h3> <dl> 
<dt>•</dt> 
<dd>When a user changes a background color of a terminal or a tab, this color is saved, and cannot be reset by changing settings. This is OK. The issue is that the user cannot set color transparency, and the transparency becomes fixed until the terminal colors are reset by the user (with a --reset* command or via the tab context menu.</dd>
</dl><h3>Deprecations</h3> <dl> 
<dt>•</dt> 
<dd>Translations need to be updated.</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Fix Crash (TypeError) when common keys are found in config #1713</li> <li>Fixes the bug when &quot;New Tab&quot; or &quot;Split Terminal&quot; resets colors set by &quot;--bgcolor&quot; command.</li> <li>Add pew package to Pipfile</li> <li>When composited changed, it will update Guake window visual to make it transparent</li> <li>Fix fullscreen/unfullscreen not handle correctly when trigger by wm</li> <li>Fix search revealer causing terminal unclickable at bottom right</li> <li></li>
</ul> <dl> 
<dt>•</dt> 
<dd>adding a new tab no longer shows the hidden scrollbars on other tabs</dd>
</dl>
<ul> <li>Remove no need window draw callback</li> <li>Fix <i>make uninstall</i> not cleaning up properly</li> <li>Update some dependencies for build environment</li> <li>Update the error message on missing dependencies (ex: when use 'pip install' guake)</li>
</ul><h3>Translation Updates</h3> <ul> <li>Dutch</li> <li>Polish</li> <li>French</li>
</ul><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>Add a recommendation on how to install Guake from pypi. The best way is to use <i>pipx</i> installer, which install guake in its own virtual environment and create a launcher in <i>~/.local/bin</i>.</dd>
</dl><h3>3.6.3</h3> <h3>New Features</h3> <ul> <li>Add drag-n-drop to terminal (text &amp; uris)</li> <li>When scrolling with &quot;shift&quot; (1 page) or &quot;shift + ctrl&quot; (4 pages) it will be faster (#271)</li>
</ul><h3>Bug Fixes</h3> <ul> <li>Add schema_version check for tabs session restore</li> <li>Add save/restore terminal split for tabs session - Save/Restore terminal split by pre-order traversal full binary tree in list</li> <li>Bump tabs session schema_version to 2 (to support terminal split)</li> <li>Lazy restore terminal split until Guake is visible</li> <li>Manage terminal signal handler by handler_ids</li> <li>Avoid spurious resize event when showing fullscreened window</li> <li>Make sure workspace-specific-tab-sets only enable on X11 backend (due to wnck)</li> <li>Add install/uninstall-dev-locale to support dev locale</li> <li>Fix DualTerminalBox grab focus when remove dead child</li> <li>Support customize prefix for make</li> <li>Fix re-focus on terminal after rename dialog destroy</li> <li>Fix split terminal by menu will not follow last terminal cwd (if option set)</li> <li>Fix delete_shell using os.waitpid (should not use it)</li>
</ul><h3>Translation Updates</h3> <ul> <li>German</li> <li>French</li>
</ul><h3>3.6.2</h3> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>List new features here followed by the ticket number, for example:</dd>
</dl> 
<pre>- RFE: Open new tab next to current tab #582
</pre>
<h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 
<dd>Respect the XDG Base Directory Specification by supporting <b>XDG_CONFIG_HOME</b> environment variable to find the <b>~/.config</b> directory.</dd>
</dl><h3>Translation Updates</h3> <ul> <li>Czech (thanks @p-bo)</li> <li>Dutch (thanks @Vistaus)</li> <li>Norwegian Bokmål (thanks @comradekingu)</li> <li>Polish (thanks @piotrdrag)</li> <li>Russian (thanks @f2404)</li>
</ul><h3>Notes for Package Maintainers</h3> <dl> 
<dt>•</dt> 
<dd>The <b>data</b> directory is back into <b>guake</b> module, in order to prepare for the migration to importlib-resource (#1405). This should simplify a lot the load of resources, and avoid all the complication due to difference in prod/dev/traditional linux/debian customization/...</dd>
</dl><h3>3.6.1</h3> <h3>Bug Fixes</h3> <ul> <li>Fix search box background so that it will follow current theme</li> <li>Minor build system fixes</li>
</ul><h3>3.6.0</h3> <h3>Release Summary</h3>
<p>This release brings three of the most awaited features on Guake:</p> <ul> <li>search in current terminal</li> <li>session saving</li> <li>settings export and import</li>
</ul>
<p>Our MVC (&quot;Most Valuable Contributor&quot;) for this release is Louie Lu (@mlouielu) who worked hard to build these three features in a row! Thank you very much for your hard work !</p> <h3>New Features</h3> <ul> <li>Add --support option to Guake CLI for user when need to report issue</li> <li>Add save/restore tabs function.</li> <li>Add label parameter to <b>notebook.new_page_with_focus</b></li> <li>Add search box for terminal. Default hotkey is <b>Ctrl+Shift+F</b>.</li> <li>Add session save preferences for startup/tabs:</li>
</ul> <ul> <li>&quot;restore-tabs-startup&quot;: when enabled, it will restore tabs when startup</li> <li>&quot;restore-tabs-notify&quot;: when enabled, it will notify user after tabs restored (except startup)</li> <li>&quot;save-tabs-when-changed&quot;: when enabled, it will automatically save tabs session when changed (new/del/reorder)</li>
</ul>
<ul> <li>Add CLI option to split tab: <b>--split-vertical</b> and <b>--split-horizontal</b>.</li> <li>Save and restore Guake settings</li>
</ul><h3>Bug Fixes</h3> <ul> <li>Add libwnck to bootstrap scripts</li> <li>Fix a need for double toggling to hide when using command line with <b>--show</b> and option with <b>only_show_hide = False</b>.</li> <li>Remove unused logging level setup</li> <li>Fix window-title-changed didn't save tabs</li> <li>fix typo</li> <li>Fix <b>vte-warning</b> when using <b>Vte.Regex.new_for_match</b></li> <li>Workspaces can now properly save/restore tabs</li> <li>Fix <b>on_terminal_title_changed</b> only searching in current_notebook (it should find every notebook)</li>
</ul><h3>Translation Updates</h3> <ul> <li>fr (French)</li> <li>pl (Polish)</li> <li>added zh_TW (Chinese Traditional). Louie Lu would be very glad to have some help on localizing Guake!</li> <li>ru (Russian)</li> <li>nb (Norvegian)</li> <li>sv (Swedish)</li> <li>nl (Dutch)</li>
</ul><h3>Notes for Package Maintainers</h3> <dl> 
<dt>•</dt> 
<dd>Package maintainers should be aware that <b>libwnck</b> (Window Navigator Construction Kit) is now a mandatory dependency of Guake.</dd>
</dl><h3>3.5.0</h3> <h3>Release Summary</h3>
<p>This version is mainly a maintaince release, after the big reworks on Guake from last year. I took some delay in fixing Guake due to a growing family. Thanks again for the various contributors who submitted their patches, it helps a lot the whole community. I may be able to find more time in the upcoming months to add even cooler features to our beloved Guake.</p> <h3>New Features</h3> <ul> <li>new hotkey (CTRL+SHIFT+H) to open new tab in home directory</li> <li>&quot;New tab&quot; button #1471</li> <li>Open new tab by double-clicking on the tab bar</li> <li>Add new context menu on the notebook</li> <li>Add a CLI option to change palette scheme #1345</li> <li>Bold text is also bright (&gt;= VTE 0.52 only)</li> <li></li>
</ul> <dl> 
<dt><b><i>guake --split-vertical</i> and <i>--split-horizontal</i> split the current</b></dt> 
<dd>tab just like the context menu does</dd>
</dl>
<ul> <li>Optional close buttons for tabs (disabled by default)</li> <li>Guake can now provide a set of tabs per workspace</li>
</ul><h3>Bug Fixes</h3> <ul> <li>Reverse transparency slider (to be more meaningful, #1501</li> <li>Fix command-line select tab behavior #1492</li> <li>removed duplicate event bind? previously I had issue where quick-open event would be fired twice because of this.</li> <li>fixes</li> <li>fixes</li> <li>fix unnecessary show/hide</li> <li>fix settings only applied to the active workspace if more the 1 is used</li> <li>fix prompt quit dialog numbers when more then 1 workspace is used</li>
</ul><h3>Translation Updates</h3> <ul> <li>fr</li> <li>de</li>
</ul><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>For Guake translators using weblate &lt;https://hosted.weblate.org/projects/guake/guake/&gt;, I had to force push because of big conflicts. Some may have loose recent translation in your language. Sorry for that.</dd>
</dl><h3>3.4.0</h3> <h3>Release Summary</h3>
<p>This major release provides one of the most awaited feature to every Guake adicts: Split terminal. Split easily vertically and horizontally each terminal and have more than one terminal per tab. There have been several shortcut changes to help navigate easily on your screen: Ctrl+Shift+Up/Down/Left/Right to switch from terminal to terminal. Thanks for you hard work, @aichingm !</p> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>Split and resize terminals via mouse or keyboard shortcuts.</dd>
</dl><h3>Deprecations</h3> <dl> 
<dt>•</dt> 
<dd>&quot;New terminal&quot; / &quot;Rename terminal&quot; / &quot;Close terminal&quot; items has been removed from the terminal context menu. They are still available on the tab context menu.</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Fix multiline selection right click (#1413)</li> <li>Fix tab name (#1017)</li> <li>fixes jumping preference window (#1149)</li> <li>fix no focus after closing a split terminal (#1421)</li> <li>Add note about shell that does not support --login parameter (#469)</li>
</ul><h3>Translation Updates</h3> <ul> <li>pl (Piotr Drąg on weblate)</li> <li>nl (Heimen Stoffels on weblate)</li> <li>nb (Allan Nordhøy on weblate)</li> <li>ru (Igor on weblate)</li> <li>zh_CN (庄秋彬 on weblate)</li> <li>cs (Pavel Borecki on weblate)</li> <li>de (Robin Bauknecht on weblate)</li> <li>fr (Gaetan Semet)</li>
</ul><h3>3.3.3</h3> <h3>Release Summary</h3>
<p>This release adds a big rewrite of the Terminal underlying mechanism by Mario Aichinger. It will serve as a foundation layer for long-awaiting features such as Split Terminal &lt;https://github.com/Guake/guake/issues/71&gt;, Find Text &lt;https://github.com/Guake/guake/issues/116&gt;, Save/Load Session &lt;https://github.com/Guake/guake/issues/114&gt;, and so on.</p> <h3>New Features</h3> <ul> <li>add a new option in the context menu (copy url)</li> <li>support for per terminal context menus</li> <li>new more fullscreen handeling</li> <li>load default font via python Gio and not via cli call</li> <li>add json example for custom commands in the code</li> <li>port screen selectino (use_mouse) to Gdk</li> <li>add notification for failed show-hide key rebindings</li> <li>add one-click key binding editing</li> <li>port word character exceptions for newer vte versions</li> <li>use Gtk.Box instead of Gtk.HBox</li> <li>use Gtk.Notebook's tabs implementation</li> <li>enable tab switching by scrolling (mouse wheel) over the tabs/tab-bar</li>
</ul><h3>Bug Fixes</h3> <ul> <li>fixes Settings schema 'guake.general' does not contain a key named 'display_n'</li> <li>fixes <b>guake --fgcolor/--bgcolor</b> error (#1376).</li>
</ul><h3>Translation Updates</h3> <ul> <li>fr (thanks samuelorsi125t and ButterflyOfFire)</li> <li>ru (thanks Igor)</li> <li>pl (thanks Piotr Drąg)</li> <li>cz (thanks Pavel Borecki)</li> <li>de (thanks Dirk den Hoedt and Mario Aichinger)</li> <li>gl (thanks Nacho Vidal)</li>
</ul><h3>Notes for Package Maintainers</h3> <dl> 
<dt>•</dt> 
<dd>Please note <b>libutempter0</b> should now be considered as a mandatory dependency of Guake. It solves the frozen terminal issue on exit (#1014)</dd>
</dl><h3>3.3.2</h3> <h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 
<dd>Travis build cleaned build artifacts before deployment, leading to missing files when built in the CI.</dd>
</dl><h3>3.3.1</h3> <h3>Release Summary</h3>
<p>This minor release mainly fix some issues when installing Guake though <b>pip install --user --upgrade guake</b>. A big thanks also to everyone who contributed to the translations on Weblate &lt;https://hosted.weblate.org/projects/guake/guake/&gt;.</p> <h3>Bug Fixes</h3> <ul> <li>Don't translate application icon (this finally fixes Guake application icon not being displayed with German locale, which was only partially resolved with #1320)</li> <li>Install of Guake through pip install was broken (missing <b>paths.py</b>). Now fixed. Discarded generation of bdist. (fix</li>
</ul><h3>Translation Updates</h3> <ul> <li>sv (thanks to @MorganAntonsson)</li> <li>de (thanks to @rzimmer)</li> <li>fr</li> <li>ru (thanks Igor &quot;f2404&quot; on Weblate)</li> <li>cz (thanks Pavel Borecki on Weblate)</li> <li>pl (thanks Piotr Drąg on Weblate)</li> <li>it (thanks Maurizio De Santis on Weblate)</li>
</ul><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>Update about screen's credits</dd>
</dl><h3>3.3.0</h3> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd><b>pip install guake</b> now compiles the gsettings schema and finds its languages automatically.</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Wayland is a bit more well supported. The X11 backend is now used by default for GDK and it seems to make the shortcut works under most situation. <p>A more cleaner solution would be to develop a GAction (vote for this feature here &lt;https://feathub.com/Guake/guake/+29&gt;])</p> </li> <li>A new command has been added: <b>guake-toggle</b>, should be faster than <b>guake -t</b>. You can use it when you register the global shortcut manually (X11 or Wayland).</li>
</ul><h3>3.2.2</h3> <h3>Bug Fixes</h3> <ul> <li>Fix transparency regression on ubuntu composite (#1333)</li> <li>Fix transparency issue</li> <li>Fix right-click on link</li> <li>Fix bad css override on check tab background (#1326)</li> <li>Fix Guake application icon not displayed with German locale</li> <li>fix ctrl+click on hyperlinks on VTE 0.50 (#1295)</li> <li>Fixed &quot;Gruvbox Dark&quot; color palette (swapped foreground and background)</li> <li>Swapped foreground and background colors for palettes added in commit #58842e9.</li>
</ul><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>Add option groupes to the bootstrap scripts</dd>
</dl><h3>3.2.1</h3> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>Thanks to @arcticicestudio, a new nice, clean new palette theme is available for Guake users: Nord (#1275)</dd>
</dl><h3>Known Issues</h3> <ul> <li>Multiline url are sometimes not handled correctly.</li> <li>Users of Byobu or Tmux as default shell should disable the &quot;login shell&quot; option (in the &quot;Shell&quot; panel). This uses an option, <b>--login</b>, that does not exist on these two tools.</li>
</ul><h3>Bug Fixes</h3> <ul> <li>Fix duplication in theme list (#1304)</li> <li>Fix right click selection in Midnight Commander</li> <li>Corrected usage of <b>Vte.Regex.new_for_match</b> to fix regular expression matching (hyperlinks, quick open) on VTE &gt;0.50 (#1295)</li> <li>URL with <b>'</b> (simple quote) and <b>()</b> (parenthesis) are now captured by hyperlink matcher. This may causes some issues with log and so that use parenthesis <i>around</i> hyperlinks, but since parenthesis and quotes are valid characters inside a URL, like for instance URL created by Kibana, they deserve the right to be shown as proper url in Guake. <p>User can still select the URL in the terminal if he wishes to capture the exact url, before doing a Ctrl+click or a right click.</p> <p>For developers, it is advised to end the URL with a character that cannot be used in URL, such as space, tab, new line. Ending with a dot (<b>.</b>) or a comma (<b>,</b>) will not be seen as part of the URL by Guake, so most logs and traces that adds a dot or a comma at the end of the URL might still work.</p> </li> <li>Fix &quot;Grubbox Dark&quot; theme</li>
</ul><h3>Translation Updates</h3> <ul> <li>fr</li> <li>pl</li> <li>ru</li>
</ul><h3>Other</h3> <dl> 
<dt>•</dt> 
<dd>Rework the documentation. The README grew up a lot and was hard to use. It has been cut into several user manual pages in the official online documentation.</dd>
</dl><h3>3.2.0</h3> <h3>New Features</h3> <ul> <li>Allow user to select the theme within the preference UI</li> <li>Selected tab use &quot;selected highlight&quot; color from theme (#1036)</li>
</ul><h3>Translation Updates</h3> <dl> 
<dt>•</dt> 
<dd>fr</dd>
</dl><h3>3.1.1</h3> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>Quick open displays a combobox with predefined settings for Visual Studio Code, Atom and Sublime Text.</dd>
</dl><h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix hyperlink VTE</dd>
</dl><h3>3.1.0</h3> <h3>Release Summary</h3>
<p>This version of Guake brings mostly bug fixes, and some new features like &quot;Quick Open on selection&quot;. I have also reworked internally the Quick Open so that it can automatically open files from logs from pytest and other python development tools output. However, there might still some false positive on the hovering of the mouse in the terminal, the most famous being the output of <b>ls -l</b> which may have the mouse looks like it sees hyperlinks on the terminal everywhere. Click does nothing but its an annoying limitation. Package maintainers should read the &quot;Notes for Package Maintainers&quot; of this release note carefully.</p> <h3>New Features</h3> <ul> <li>New &quot;start at login&quot; option in the settings (only for GNOME) #251</li> <li>Add <b>--verbose</b>/<b>-v</b> parameter to enable debug logging. Please note the existing <b>-v</b> (for version number) has been renamed <b>-V</b>.</li> <li>Support for hyperlink VTE extension (described here &lt;https://gist.github.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda&gt; ) #945 (Untested, as it requires VTE 0.50)</li> <li>Add great color palettes from Guake Color Scheme &lt;https://github.com/ziyenano/Guake-Color-Schemes&gt;, thanks for @ziyenano :</li>
</ul> <ul> <li><i>Aci</i>,</li> <li><i>aco</i>,</li> <li><i>Azu</i>,</li> <li><i>Bim</i>,</li> <li><i>Cai</i>,</li> <li><i>Elementary</i>,</li> <li><i>Elic</i>,</li> <li><i>Elio</i>,</li> <li><i>Freya</i>,</li> <li><i>Gruvbox Dark</i>,</li> <li><i>Hemisu Dark</i>,</li> <li><i>Hemisu Light</i>,</li> <li><i>Jup</i>,</li> <li><i>Mar</i>,</li> <li><i>Material</i>,</li> <li><i>Miu</i>,</li> <li><i>Monokai dark</i>,</li> <li><i>Nep</i>,</li> <li><i>One Light</i>,</li> <li><i>Pali</i>,</li> <li><i>Peppermint</i>,</li> <li><i>Sat</i>,</li> <li><i>Shel</i>,</li> <li><i>Tin</i>,</li> <li><i>Ura</i>,</li> <li><i>Vag</i>.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Allow application to capture right click (ex: Midnight commander). #1096. It is still possible to show the contextual menu with Shift+right click.</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>delete tab even without libutempter (#1198)</li> <li>Fix crash when changing command file #1229</li> <li>fix <b>import sys</b> in <b>simplegladeapp.py</b></li> <li>change scope of <b>which_align</b> variable in <b>pref.py</b> (#1225)</li> <li>Fix several issues on Quick Edit:</li>
</ul> <ul> <li>quick open freezes guake</li> <li>support for systems with PCRE2 (regular expression in terminal) disabled for VTE, like Ubuntu 17.10 and +. <p>This might disable quick open and open url on direct Ctrl+click. User can still select the wanted url or text and Cltr+click or use contextual menu.</p> <p>See this discussion on Tilix &lt;https://github.com/gnunn1/tilix/issues/916&gt;, another Terminal emulator that suffurs the same issue.</p> </li> <li>quick open now appears in contextual menu (#1157)</li> <li>bad translation update on the contextual menu. This causes new strings that was hidden to appear for translators.</li> <li>Fix quick open on pattern &quot;&lt;File:line&gt;&quot; line that was not opening the wanted file.</li>
</ul>
<ul> <li>Fix user interface translations #1228</li> <li>Some systems such as Ubuntu did displayed Guake with a translated interface (#1209). The locale system has been reworked to fix that.</li> <li>There might be broken translations, or not up-to-date language support by Guake. A global refresh of all existing translations would be welcomed. Most has not been updated since the transition to Guake 3, so these languages support might probably be unfunctional or at least partialy localized.</li> <li>A big thank you for all the volunteers and Guake enthousiats would often update their own translation to help guake being used world-wide. - Help is always welcomed for updating translations !</li> <li>Support for vte 2.91 (0.52) #1222</li>
</ul><h3>Translation Updates</h3> <ul> <li>fr_FR</li> <li>pl</li> <li>de</li>
</ul><h3>Notes for Package Maintainers</h3> <dl> 
<dt>•</dt> 
<dd>The setup mechanism has changed a little bit. Some maintainers used to patch the source code of Guake to change the pixmap, Gtk schema or locale paths directly in the <b>guake/globals.py</b> file. This was due to a lack of flexibility of the installation target of the <b>Makefile</b>. <p>The <b>make install</b> target looks now a little bit more familiar, allowing distribution packager to set the various paths directly with make flags.</p> <p>For example:</p> </dd>
</dl> 
<pre>sudo make install \
    prefix=/usr \
    DESTDIR=/path/for/packager \
    PYTHON_SITE_PACKAGE_NAME=site-package \
    localedir=/usr/share/locale
</pre>
<p>The main overrides are:</p> <ul> <li><b>IMAGE_DIR</b>: where the pixmap should be installed. Default: <b>/usr/local/share/guake/pixmaps</b></li> <li><b>localedir</b>: where locales should be installed. Default: <b>/usr/local/share/locale</b></li> <li><b>GLADE_DIR</b>: where the Glade files should be installed. Default: <b>/usr/local/share/guake</b></li> <li><b>gsettingsschemadir</b>: where gsettings/dconf schema should be installed. Default: <b>/usr/local/share/glib-2.0/schemas/</b></li>
</ul>
<p>I invite package maintainers to open tickets on Github about any other difficulties encountered when packaging Guake.</p><h3>3.0.6</h3> <h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 
<dd>Hotfix of #1198 (Ctrl+D in the terminal does not close) and #1014 (guake hangs on exit)</dd>
</dl><h3>3.0.5</h3> <h3>Bug Fixes</h3> <ul> <li>Apply cursor blinking to new tabs as well, not only on settings change.</li> <li>Fix window losefocus hotkey #1080</li> <li>Fix refocus if open #1188</li> <li>fix preferences window header color, align the close button more nicely and change borders to margins</li> <li>Implements a timestamp for wayland (#1215)</li>
</ul><h3>3.0.4</h3> <h3>New Features</h3> <ul> <li>Add window displacement options to move guake away from the screen edges</li> <li>User can manually enter the name of the GTK theme it wants Guake to use. Note there is no Preference settings yet, one needs to manually enter the name using <b>dconf-editor</b>, in the key <b>/apps/guake/general/gtk-theme-name</b>. Use a name matching one the folders in <b>/usr/share/themes</b>. Please also considere this is a early adopter features and has only been tested on Ubuntu systems. Dark theme preference can be se with the key <b>/apps/guake/general/gtk-prefer-dark-theme</b>.</li> <li>Allow make install-system to be run as non root user and print a message if so.</li> <li>Quick open can now open file under selection. Simply select a filename in the current terminal and do a Ctrl+click, if the file path can be found, it will be open in your editor. It allows to virtually open any file path in your terminal (if they are on your local machine), but requires the user to select the file path first, compared to the Quick Open feature that finds file names using regular expression. <p>Also notes that is it able to look in the current folder if the selected file name exists, allowing Ctrl+click on relative paths as well.</p> <p>Line number syntax is also supported: <b>filename.txt:5</b> will directly on the 5th line if your Quick Open is set for.</p> </li>
</ul><h3>Bug Fixes</h3> <ul> <li>fixes issue with vertically stacked dual monitors #1162</li> <li>Quick Open functionality is restored #1121</li> <li>Unusable Guake with &quot;hide on focus lose&quot; option #1152</li> <li>Speed up guake D-Bus communication (command line such as <b>guake -t</b>).</li>
</ul><h3>3.0.3</h3> <h3>Release Summary</h3>
<p>This minor release mainly focus on fixing big problems that was remaining after the migration to GTK3. I would like to akwonledge the work of some contributors that helped testing and reporting issues on Guake 3.0.0. Thanks a lot to @egmontkob and @aichingm.</p>
<p>The Preference window has been deeply reworked and the hotkey management has been rewritten. This was one the the major regression in Guake 3.0.</p> <h3>New Features</h3> <ul> <li>[dev env] automatically open reno slug after creation for editing</li> <li>[dev env]: Add the possibility to terminate guake with <b>Ctrl+c</b> on terminal where Guake has been launched</li> <li>Add &quot;Infinite scrolling&quot; option in &quot;Scrolling&quot; panel #274</li> <li>Added hotkey for showing and focusing Guake window when it is opened or closed. It is convenient when Guake window are overlapped with another windows and user needs to just showing it without closing and opening it again. #1133</li>
</ul><h3>Known Issues</h3> <dl> 
<dt>•</dt> 
<dd>Quick Edit feature is not working (#1121)</dd>
</dl><h3>Deprecations</h3> <dl> 
<dt>•</dt> 
<dd>Remove visible bell feature #1081</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Command options do not work, crash when disabling keybinding #1111</li> <li>Do not open Guake window upon startup #1113</li> <li>Fix crash on increase/decrease main window height shortcut #1099</li> <li>Resolved conflicting default shortcut for <b>Ctrl+F2</b> (now, rename current tab is set to <b>Ctrl+Shift+R</b>) #1101, #1098</li> <li>The hotkey management has been rewritten and is now fully functional</li> <li>Rework the Preference window and reorganize the settings. Lot of small issues has been fixed. The Preference window now fits in a 1024x768 screen.</li> <li>Fix 'Failed to execute child process &quot;-&quot;' - #1119</li> <li>History size spin is fixed and now increment by 1000 steps. Default history value is now set to 1000, because &quot;1024&quot; has no real meaning for end user. #1082</li>
</ul><h3>Translation Updates</h3> <ul> <li>de</li> <li>fr</li> <li>ru</li>
</ul><h3>Other</h3> <ul> <li>The dependencies of the Guake executable has been slightly better described in README. There is an example for Debian/Ubuntu in the file <b>bootstrap-dev-debian.sh</b> which is the main environment where Guake is developed and tested.</li> <li>Package maintainers are encouraged to submit their <b>bootstrap-dev-[distribution].sh</b>, applicable for other distributions, to help users install Guake from source, and other package maintainers.</li>
</ul><h3>3.0.2</h3> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>Preliminary Dark theme support. To use it, install the 'numix' theme in your system. For example, Ubuntu/Debian users would use <b>sudo apt install numix-gtk-theme</b>.</dd>
</dl><h3>Known Issues</h3> <dl> 
<dt>•</dt> 
<dd>Cannot enable or disable the GTK or Dark theme by a preference setting.</dd>
</dl><h3>Deprecations</h3> <dl> 
<dt>•</dt> 
<dd>Resizer discontinued</dd>
</dl><h3>Bug Fixes</h3> <ul> <li>Fix <b>sudo make uninstall/install</b> to work only with <b>/usr/local</b></li> <li>Fix translation <b>mo</b> file generation</li> <li>Fix crash on Wayland</li> <li>Fix quick open and open link in terminal</li> <li>Fixed Guake initialization on desktop environment that does not support compositing.</li>
</ul><h3>3.0.1</h3> <h3>Release Summary</h3>
<p>Minor maintenance release.</p> <h3>Bug Fixes</h3> <dl> 
<dt>•</dt> 
<dd>Code cleaning and GNOME desktop file conformance</dd>
</dl><h3>3.0.0</h3> <h3>Release Summary</h3>
<p>Guake has been ported to GTK-3 thanks to the huge work of @aichingm. This also implies Guake now uses the latest version of the terminal emulator component, VTE 2.91. Guake is now only working on Python 3 (version 3.5 or 3.6). Official support for Python 2 has been dropped. This enables new features in upcoming releases, such as &quot;find in terminal&quot;, or &quot;split screen&quot;.</p> <h3>New Features</h3> <dl> 
<dt>•</dt> 
<dd>Ported to GTK3:</dd>
</dl> <ul> <li>cli arguments</li> <li>D-Bus</li> <li>context menu of the terminal, the tab bar and the tray icon</li> <li>scrollbar of the terminal</li> <li><b>ctrl+d</b> on terminal</li> <li>fix double click on the tab bar</li> <li>fix double click on tab to rename</li> <li>fix clipboard from context menu</li> <li>notification module</li> <li>keyboard shortcuts</li> <li>preference screen</li> <li>port <b>gconfhandler</b> to <b>gsettingshandler</b></li> <li>about dialog</li> <li>pattern matching</li> <li><b>Guake.accel*</b> methods</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Guake now use a brand new build system:</dd>
</dl> <ul> <li><b>pipenv</b> to manage dependencies in <i>Pipfile</i></li> <li>enforced code styling and checks using Pylint, Flake8, Yapf, ISort.</li> <li>simpler release management thanks to PBR</li>
</ul>
<ul> <li>[dev env] reno &lt;https://docs.openstack.org/reno/latest/&gt; will be used to generate release notes for Guake starting version 3.0.0. It allows developers to write the right chunk that will appear in the release note directly from their Pull Request.</li> <li></li>
</ul> <dl> 
<dt><b>Update Guake window title when:</b></dt> 

</dl> <ul> <li>the active tab changes</li> <li>the active tab is renamed</li> <li>the vte title changes</li>
</ul>
<h3>Known Issues</h3> <ul> <li>Translation might be broken in some language, waiting for the translation file to be updated by volunteers</li> <li>Resizer does not work anymore</li> <li>Package maintainers have to rework their integration script completely</li> <li>quick open and open link in terminal is broken</li> <li><b>Note for package maintainers</b>: Guake 3 has a minor limitation regarding Glib/GTK Schemas files. Guake looks for the gsettings schema inside its data directory. So you will probably need install the schema twice, once in <b>/usr/local/lib/python3.5/dist-packages/guake/data/</b> and once in <b>/usr/share/glib-2.0/schemas</b> (see #1064 &lt;https://github.com/Guake/guake/issues/1064&gt;). This is planned to be fixed in Guake 3.1</li>
</ul><h3>Upgrade Notes</h3> <dl> 
<dt>•</dt> 
<dd>Minor rework of the preference window.</dd>
</dl><h3>Deprecations</h3> <ul> <li>Background picture is no more customizable on each terminal</li> <li>Visual Bell has been deprecated</li>
</ul><h3>Translation Updates</h3> <dl> 
<dt>•</dt> 
<dd>fr-FR</dd>
</dl><h3>Version 0.8.11</h3>
<p>Maintenance release with bug fixes and translation updates.</p> <ul> <li>#885 revert to the old fixed-width tabs behavior</li> <li>move the startup script setting to the hooks tab</li> <li>#977 Add a configuration toggle to disable windows refocus</li> <li>#970 Right-click tab options don't work properly</li> <li>#995 Russian translation</li> <li>#983 French translation</li> <li>#986 Update German translation</li>
</ul><h3>Version 0.8.10</h3>
<p>Minors Bug fixes and new Ocean and Oceanic Next color schemes.</p> <h3>Version 0.8.9</h3>
<p>Thanks for guakers for the following contibutions:</p>
<p>New features:</p> <ul> <li>#793, #876: Execute a script on display event</li> <li>#864: Add preference dialog checkbox for toggling 'resizer' visibility</li> <li>#885: tabs share the full screen width</li> <li>#942: Quick open also matches <i>/home</i> path</li> <li>#933: Add <i>-l</i> option to get tab label</li>
</ul><p>Bug Fixes</p> <ul> <li>#934: Quick open does not work with dash</li> <li>#893, #896, #888: another Unity screen size fix</li> <li>Translation update: ja (#875), cn (#955), nl (#931), pt (#895),</li>
</ul><h3>Version 0.8.8</h3>
<p>Thank to these contribution from Guake users, I am happy to announce a new minor fix release of Guake.</p>
<p>Features:</p> <dl> 
<dt>•</dt> 
<dd>Close a tab with the middle button of the mouse</dd>
</dl><p>Bug Fixes:</p> <ul> <li>Fix error when toggle key was disabled</li> <li>Update change news</li> <li>Uppercase palette name</li> <li>Fix pylint errors</li> <li>Convert README badge to SVG</li> <li>Update Japanese translation</li> <li>update Russian translation</li> <li>updated CS translation</li> <li>Update zh_CN translation</li>
</ul><h3>Version 0.8.7</h3>
<p>Do not forget to update the software version</p> <h3>Version 0.8.6</h3>
<p>Lot of bug fixes in this release. Thanks for all contributors !</p>
<p>Please note that it is not tested on dual screen set ups.</p>
<p>Bug fixes:</p> <ul> <li>Terminal geometry fixes (#773 @koter84, #775 RedFlames, b36295 myself)</li> <li>Fix &quot;changing max tab length&quot; set all tab to same title</li> <li>Fix on terminal kill (#636, @coderstephen)</li> <li>Typo/Cosmetics (#761, @thuandt)</li> <li>Fix the bottom of tab buttons being cut off in Gnome (#786 @lopsided98)</li> <li>Fix fullscreen follow mouse (#774 @koter84)</li> <li>Option to shorten VTE tab name (#798 @versusvoid)</li> <li>Updated translations:</li>
</ul> <ul> <li>french (b071b4, myself)</li> <li>russian (#787 @vantu5z),</li> <li>corean (#766 @nessunkim),</li> <li>polish (#799 @piotrdrag)</li>
</ul>
<h3>Version 0.8.5</h3>
<p>Minor version today, mostly minor bug fixes and translation update.</p>
<p>I did have time to work on GTK3, maintaining Guake to keep using GTK2 is more and more difficult, Travis kind of abandoned the compatibility of PyGtk2.</p> <ul> <li>Add a shortcut to open the last tab (#706, thanks @evgenius)</li> <li>Fix icon size on Ubuntu (#734)</li> <li>Add tab UUID and selection by UUID (#741, thanks @SoniEx2, @Ozzyboshi)</li> <li>Updated Polish (#705), Chinese (#711), German (#732), Brazil Portuguese (#744), Czech (#747)</li> <li>Fixed doc (#709, #706)</li> <li>Fix some Pep8 issue</li>
</ul><h3>Version 0.8.4</h3>
<p>Bug fixes:</p> <ul> <li>Very big icon tray (#598, @thardev)</li> <li>Feature keyboard shorcut hide on lose focus (#650, #262, #350, @thardev)</li> <li>Endless transparency and small rework of hide on lose focus (#651, @thardev)</li> <li>fix tray icon does not align in center (#663, @wuxinyumrx)</li> <li>Updated pt_BR translation (#686, @matheus-manoel)</li> <li>improved Bluloco theme readability (#693, @uloco)</li> <li>ensure gsettings process is well kill (#636)</li> <li>fix exception in preference panel</li>
</ul>
<h3>Version 0.8.3</h3>
<p>Quick fix about missing svg file</p> <h3>Version 0.8.2</h3>
<p>Bug fix version. Thanks for external contributions!</p>
<p>Feature:</p> <dl> 
<dt>•</dt> 
<dd>new palette 'Bluloco' (my default one now!) (@uloco)</dd>
</dl><p>Bug fixes:</p> <ul> <li>tab bar width (@ozzyboshi)</li> <li>open new tab in current directory (#578, @Xtreak)</li> <li>fix default interpreter (#619, @Xtreak)</li> <li>fix use VTE title (#524, @Xtreak)</li> <li>Russian translation (@vantu5z), german (@Airfunker), spanish (@thardev) chinese (@Xinyu Ng)</li> <li>fix guake cannot restore fullscreen (#628, @thardev)</li>
</ul><h3>Version 0.8.1</h3> <p>I started working on Guake 1.0.0, and not in a dedicated branch. It is now in its own source folder. We clearly need to move to gtk3 soon, since GTK2 is being discontinued, the VTE is no more maintained for GTK2-Python, and adds lot of cool features.</p><p>So I am now starting to work on a complete rewrite of Guake, so don't expect 0.8.x to see lot of new features, unfortunately. But Guake 1.0.0 will add features such as:</p> <ul> <li>line wrap in terminal</li> <li>search in terminal</li> <li>dconf/gsettings to store configuration</li> <li>GTK3 look and feel</li> <li>much cleaner build and translation systems</li>
</ul>
<p>But, this means I cannot work too much on 0.8.x. I still do some bug fixes, and thanks to external contributors that share the love for Guake, Guake 0.8 still moves on!</p>
<p>So don't hesitate to have a look in the code to fix any bug you are experiencing and submit a Pull Request.</p>
<p>New features:</p> <ul> <li>a-la guake-indicator custom commands (#564) - by @Ozzyboshi!</li> <li>Add option to allow/disallow bold font (#603) - by @helix84!</li> <li>Clean current terminal item in contextual menu (#608) - by @Denis Subbotin</li>
</ul>
<p>Bug fixes:</p> <ul> <li>Terminal widget disappears at random times (#592)</li> <li>Typo - by @selivan, @Ruined1</li>
</ul>
<h3>Version 0.8.0</h3> <p>I have been extremely busy the previous 3 months, so I have almost not worked on Guake. I wanted to introduce in the next version some major features heavily asked, like session save and split terminal. They will have to wait a bit more.</p><p>As a result, most of the contribution are from external contributors. Thank you very much for all these patches!</p>
<p>This releases introduces two major changes in the project, thus the minor version change.</p>
<p>First, the new homepage is now online:</p> <p>&lt;http://guake-project.org/&gt;</p><p>As I remind you, Guake has <i>not</i> control over the old domain guake.org. So far the content is still one of the old content of this domain. So please use &lt;http://guake-project.org&gt; to reference Guake.</p>
<p>Source code of the Web site can be found here:</p> <p>&lt;https://github.com/Guake/guake-website&gt;</p><p>The second major change in the project is the abandon of our internal hotkey manager <b>globalhotkey</b>, which was responsible for binding hotkeys globally to the window manager. This piece of code was extremely old and hard to maintain. This was also unnecessarily complexifying the build process of Guake. Thanks to the contribution of @jenrik, we are now using a pretty common package <b>keybinder</b> (Ubuntu: <b>python-keybinder</b>).</p>
<p>Bug fixes:</p> <ul> <li>Guake fails to start due to a GlobalHotkey related C call fixed by replacing GlobalHotkeys with keybinder. Fixed by @jenrik. (#558, #510)</li> <li>Fix icon issue with appindicator (#591)</li> <li>swap terms correctly when moving tabs (#473, #512, #588)</li> <li>Remove last reference to --show-hide (#587)</li> <li>fixed and completed german translation (#585)</li> <li>Drop duplicated man page (a526046a)</li> <li>use full path to tray icon with libappindicator (#591)</li>
</ul>
<h3>Version 0.7.2 (2015.05.20)</h3> <p>Bug fixes:</p>
<ul> <li>Fix Ctrl+D regression (#550)</li> <li>update Quick Open Preference Window</li>
</ul>
<h3>Version 0.7.1 (2015.05.18):</h3> <p>Some bug fixes, and cleared issues with new palette colors.</p><p>As side note, our domain 'guake.org' has been squatted by an outsider that seems only interested in getting money to release the domain. Since Guake is a small project, based on 100% OpenSource spirit, we do not want to loose more time on this subject. The guake website will be deployed soon on a new URL:</p> <p>&lt;http://guake-project.org&gt;</p><p>Please do <b>NOT</b> use guake.org anymore, until we can retrieve it. We cannot be hold responsible for any content on guake.org anymore.</p>
<p>Bug fixes:</p> <ul> <li>Background and font color inversed for some color schemes (#516)</li> <li>Guake width wrong on non-Unity Ubuntu desktop (#517)</li> <li>Add get_gtktab_name dbus interface (#529, #530)</li> <li>Fix issue with selection copy (#514)</li> <li>I18n fixes and updated Polish translation (#519). Thanks a lot @piotrdrag!</li> <li>Remove add and guake icon in tab (#543)</li> <li>prompt_on_close_tab option (#546) Thanks a lot @tobz1000!</li> <li>Fix default shortcuts for move tabs</li>
</ul>
<h3>Version 0.7.0 (2015.05.02):</h3> <p>I had more time working on Guake recently, so I fixed some long term issues, and exposed some internal settings into the preference window.</p><p>Thanks for the external contribution: @varemenos, @seraff and others!</p>
<p>Here is the complete changelog for this release:</p> <ul> <li>Reorganised palette definition, add a demo terminal in preference panel (#504, #273, #220)</li> <li>Plenty of other new color palettes (thanks again @varemenos ! #504)</li> <li>don't propagate COLORTERM environment variable in terminal (#488)</li> <li>Force $TERM environment variable to 'xterm-256color' in terminals (#341)</li> <li>Fix issue with the quit confirmation dialog box (#499)</li> <li>Add shortcut for transparency level (#481)</li> <li>Add label to tell user how to disable a shortcut (#488)</li> <li>Expose cursor_shape and blink cursor method in pref window (#505)</li> <li>Expose Guake startup script to the pref window (#198)</li> <li>Some window management bug fixes (#506, #445)</li> <li>Fix &quot;Not focused on opening if tab was moved&quot; (#441)</li> <li>Add contextual menu item 'Open Link' on right click on a link (5476653)</li> <li>Fix compatibility with Ubuntu 15.04 (#509)</li> <li>Fix Guake Turns Gray sometimes (#473, #512)</li>
</ul>
<h3>Version 0.6.2 (2015.04.20):</h3> <dl> 
<dt>•</dt> 
<dd>Packaging issue fixes</dd>
</dl>
<h3>Version 0.6.1 (2015.04.19):</h3> <dl> 
<dt>•</dt> 
<dd>bug fixes</dd>
</dl>
<h3>Version 0.6.0 (2015.04.18):</h3> <p>This version is poor in new feature, I just don't have time to work on Guake. I got a lot of incompatibility reports on new systems, such as Wayland. Port to gtk3 is still a must have, but all features of the VTE component does not seem to have been ported.</p><p>Features:</p> <ul> <li>Save current terminal buffer to file</li> <li>Hotkeys for moving tab</li> <li>plenty of color palettes (thanks @varemenos !)</li> <li>bug fixes</li>
</ul>
<h3>Version 0.5.2 (2014.11.23):</h3> <ul> <li>bug fixes</li> <li>Disable the 'focus_if_open' feature (hidden trigger, true per default). Restaure focus does not work in all systems.</li> <li>lot of &quot;componentization&quot; of the code, in preparation to the rebase of 'gtk3' branch.</li>
</ul>
<h3>Version 0.5.1 (2014.11.06):</h3> <dl> 
<dt>•</dt> 
<dd>minor bug fixes release</dd>
</dl>
<h3>Version 0.5.0 (2014.02.22):</h3> <ul> <li>Tab can be moved</li> <li>Add change tab hotkey (F1-F10 by default) and is display on tab</li> <li>Add &quot;New tab&quot; menu item</li> <li>Quick open file path within the terminal output</li> <li>gconf only settings:</li>
</ul> <ul> <li>startup scripts</li> <li>vertical aligments</li>
</ul>
<ul> <li>minor bug fixes</li> <li>New maintainer:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Gaetan Semet &lt;&lt;gaetan@xeberon.net&gt;&gt;</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Contributors:</dd>
</dl> <ul> <li>@koter84</li> <li>@kneirinck</li>
</ul>
<h3>Versions &lt; 0.5.0</h3>
<p>changes since 0.4.4:</p> <ul> <li>Custom tab titles are no longer overridden by VTE ones (rgaudin)</li> <li>Absent notifications daemon is no longer fatal</li> <li>Fix for &lt;Ctrl&gt;key hotkeys being recorded as &lt;Primary&gt;key (Ian MacLeod)</li> <li>Font resizing using &lt;Ctrl&gt;+ and &lt;Ctrl&gt;- (Eiichi Sato)</li> <li>D-Bus and commandline interface improvements</li> <li>L10n:</li>
</ul> <ul> <li>Norwegian Bokmål po file renamed to nb_NO.po (Bjørn Lie)</li> <li>Added translations: Croatian, Czech, Dutch, Galician, Indonesian, Ukrainian.</li> <li>Updated translations: Catalan, French, German, Hungarian, Spanish, Swedish.</li>
</ul>
<p>changes since 0.4.3:</p> <ul> <li>New icon for both guake and guake-prefs</li> <li>Improved build scripts for themable icon installation</li> <li>Updated some autotools files</li> <li>Fixing a typo in the guake-prefs.desktop file (Zaitor)</li> <li>wm_class can't be get by gnome-shell css #414</li> <li>Add the missing &quot;System&quot; category required by FDO menu specification (Jekyll Wu)</li> <li>Do not install the system-wide autostart file (Jekyll Wu)</li> <li>Call window.move/resize only when not in fullscreen mode #403 (Empee584)</li> <li>Terminal scrolls to the wrong position when hiding and unhiding in fullscreen mode #258 (Empee584)</li> <li>Toggle fullscreen malfunction #371 (Empee584 &amp; Sylvestre)</li> <li>Guake overlapped the second screen in a dual-monitor setup with a sidepanel (Sylvestre)</li> <li>Tree items in Keyboard shortcuts tab of preferences window not localized #280 (Robertd)</li> <li>Add option to start in fullscreen mode #408 (Dom Sekotill)</li> <li>Refactoring of the fullscreen logic and addition of the --fullscreen flag (Marcel Partap)</li>
</ul>
<p>changes since 0.4.2:</p> <ul> <li>Better tab titling, based on VTE title sequences (Aleksandar Krsteski &amp; Max Ulidtko)</li> <li>Some drag &amp; drop support (Max Ulidtko)</li> <li>Fix for the many times reported &quot;gconf proxy port as int&quot; issue (Pingou)</li> <li>Better file layout which doesn't modify PYTHONPATH (Max Ulidtko)</li>
</ul>
<p>Updated translation and new translation:</p> <ul> <li>Russian (Vadim Kotov)</li> <li>Spanish (Ricardo A. Hermosilla Carrillo)</li> <li>Japanese (kazutaka)</li> <li>Catalan (el_libre como el chaval)</li>
</ul>
<p>changes since 0.4.1:</p>
<p>Updated translations and new translations (unsorted):</p> <ul> <li>Norwegian (wty)</li> <li>Turkish (Berk Demirkır)</li> <li>Swedish (Daniel Nylander)</li> <li>Persian (Kasra Keshavarz)</li> <li>French (Bouska and Pingou)</li> <li>Russian (Pavel Alexeev and vkotovv)</li> <li>Polish (Piotr Drąg)</li> <li>Spanish, Castilian (dmartinezc)</li> <li>Italian (Marco Leogrande a.k.a. dark)</li> <li>Chinese simplified (甘露, Gan Lu)</li> <li>Portuguese/Brazilian (Djavan Fagundes)</li> <li>Japanese (kazutaka)</li> <li>Punjabi (A S Alam)</li>
</ul>
<p>Bugs/Features:</p> <ul> <li>Calling the hide() method when closing main window: #229 (Lincoln)</li> <li>Fixing dbus path and name for the RemoteControl object: #202 (Lincoln)</li> <li>Setting http{s,}_proxy vars before calling fork_command: #172 (Lincoln)</li> <li>Adding the <pre>`</pre> fr' lang to ALL_LINGUAS: #189 (Lincoln)</li> <li>Option to configure the color palette: #51 (Eduardo Grajeda)</li> <li>Do not hide when showing rename dialog (Aleksandar Krsteski)</li> <li>Fixing the tab renaming feature: #205 (Lincoln)</li>
</ul>
<p>changes since 0.4.0:</p>
<p>Updated translation and new translation:</p> <ul> <li>Italian</li> <li>French</li> <li>Portuguese/Brazilian</li> <li>Novergian</li> <li>German</li> <li>Polish</li> <li>Greek</li> <li>Hungarian</li>
</ul>
<p>Bugs/Features:</p> <ul> <li>Change start message #168</li> <li>Add an option to the preference windows to create new tab in cwd #146</li> <li>Preferences windows are resizable #149</li> <li>Guake's windows not shown when ran for the first time #174</li> <li>Implement dbus interface to script with guake #150, #138, #105, #126, #128, #109</li> <li>Command line arguments implemented -n create a new tab -e execute a command on a defined tab -r rename a tab -t toggle visibility</li> <li>Improve regex to use character classes (improve the support of certain locales) #156</li> <li>Ask user if he really wants to quit when there is a child process #158</li> <li>Double click on a tab allows you to rename the tab #165</li> <li>Add more information on the INSTALL file</li> <li>Tray icon position fixed #161</li>
</ul>
<p>Infrastructure:</p> <ul> <li>Move from guake-terminal.org to guake.org</li> <li>Set up a mailing-list at: &lt;http://lists.guake.org/cgi-bin/mailman/listinfo/guake&gt;</li>
</ul>
<p>changes since 0.2</p> <ul> <li>Making prefs dialog window better, including a better title, fixing some paddings and spaces.</li> <li>Added backspace and delete compatibility options (thanks to gnome-terminal guys =)</li> <li>Cleanup of data files (images and glade files), mostly images.</li> <li>Complete rewrite of tab system in the main window.</li> <li>Fixing all issues (I think =) in close tab feature.</li> <li>Adding tab rename feature.</li> <li>Making easier to grab keybinging shortcuts from the prefs screen by using eggcellrendererkeys lib.</li> <li>Now we look for more python interpreters when filling interpreters combo.</li> <li>Fixing a lot of bugs.</li>
</ul>
<h3>License</h3>
<p>GNU GENERAL PUBLIC LICENSE</p>
<p>Version 2, June 1991</p>
<p>Copyright (C) 1989, 1991 Free Software Foundation, Inc. 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
<p>Everyone is permitted to copy and distribute verbatim copies of this license document, but changing it is not allowed.</p> <h2>CONTRIBUTING TO GUAKE</h2> <h3>Basic Details</h3>
<p>If you would like to contribute to the development of Guake, here are some general information.</p> <h3>Found a Bug?</h3>
<p>Before opening a new issue, please read the following:</p> <ul> <li>A Bountysource page &lt;https://www.bountysource.com/teams/guake&gt; exists for requesting new features for Guake.</li> <li>before opening <b>a new bug</b>, please search for a similar one in the GitHub Issues &lt;https://github.com/Guake/guake/issues&gt; .</li>
</ul><h3>Submitting a Pull Request</h3>
<p>Please follow these steps before submitting a new Pull Request to Guake:</p> <ul> <li>rebase on latest HEAD with <b>git pull rebase upstream master</b></li> <li>describe your change in the pull request</li> <li>execute the code styling, checks and unit tests using: <b>$ make style check reno-lint test</b></li> <li>add a slug in release note using <b>$ make reno SLUG=&lt;short_name_of_my_feature&gt;</b> and edit the created file in <i>releasenotes/notes/</i>. <p>You can see how <i>reno</i> works using <i>pipenv run reno --help</i>. Please use a generic slug (eg, for translation update, use <i>translation</i>)</p> </li>
</ul><h3>Release Procedure</h3> <ul> <li>Ensure <b>requirements.txt</b> is up to date with the Pipfile.lock, or we will have <b>dev0</b> version generated</li> <li>Merge all translation from Weblate</li> <li>Generate the release notes, and updates NEWS.rst with the upcoming release.</li> <li>Ensure this pull request build.</li> <li>Merge</li> <li>Tag with the same version</li>
</ul><h3>Setting up the development environment</h3>
<p>Before building the code, please ensure the dependencies are installed:</p> <ul> <li>GTK: &gt;=3.18</li> <li>VTE: 2.91</li> <li><b>libkeybinder3</b></li>
</ul><p>See full list of dependencies on the Dependencies page.</p>
<p>The following section describes how to install these dependencies on some systems, please be aware it might not be applicable to yours directly.</p> <h3>Install System dependencies</h3> <h3>Ubuntu</h3>
<p>Execute the following command to bootstrap all needed system dependencies:</p> 
<pre>$ ./scripts/bootstrap-dev-debian.sh
</pre>
<h3>Fedora</h3>
<p>Execute:</p> 
<pre>$ ./scripts/bootstrap-dev-fedora.sh
</pre>
<h3>Arch Linux</h3>
<p>Execute:</p> 
<pre>$ ./scripts/bootstrap-dev-arch.sh
</pre>
<h3>Setup development environment</h3>
<p>Install the dependencies of your system and use the following commands:</p> 
<pre>$ make dev
$ sudo make install-schemas  # still required even for local execution
</pre>
<p>You can force the interpreter version using the PYTHON_INTERPRETER variable:</p> 
<pre>$ make dev PYTHON_INTERPRETER=python3.6
</pre>
<p>Local execution of guake (without system-wide install):</p> 
<pre>$ make run
</pre>
<h3>Install on system</h3>
<p>Use the following command to build and install on your system (in <b>/usr/local/</b>):</p> 
<pre>$ make dev &amp;&amp; make &amp;&amp; sudo make install
</pre>
<p>You can reinstall easily in your environment (only validated for Debian/Ubuntu) with:</p> 
<pre>$ make reinstall  # will execute `sudo`
</pre>
<h3>Git hook</h3>
<p>This project uses <i>pre-commit &lt;https://pre-commit.com/&gt;</i> to automatically execute some codestyle tools. It should be automatically installed by the <b>make dev</b> command, you can use <b>make style</b> if you want to run it manually. If you want to pass more options, you can use:</p> 
<pre>$ pipenv run pre-commit run --all-files
</pre>
<h3>Hacking Guake</h3> <h3>Contributing</h3>
<p>First, be sure to use a version of Python 3 where GTK and GObjects works in your system. For instance, under Ubuntu 17.04, PyGtk and <b>python3-gi</b> does not work well if the default python 3 interpreter is forced to Python 3.6.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Operating System</td> <td style="border-right-style: solid;">Recommended Python version</td> <td>Notes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Ubuntu 14.04 LTS</td> <td style="border-right-style: solid;">Python 3.4 (UNTESTED)</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Ubuntu 16.04 LTS</td> <td style="border-right-style: solid;">Python 3.5 (TESTED)</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Ubuntu 17.04</td> <td style="border-right-style: solid;">Python 3.5 (TESTED)</td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Ubuntu 17.10</td> <td style="border-right-style: solid;">Python 3.6 (TESTED)</td> <td>Quick Open disabled (#1230)</td> </tr>
</table> <h3>Validate your code</h3>
<p>We are strict on code styling, with pep8 and pylint running automatically in GitHub Actions in order to reject badly shaped patches. Please use the following command to validate all python files:</p> 
<pre>$ make style  # fix the style of python files
$ make check  # static code analysis
$ make test   # unit test campaign
$ make dists  # make distribution packages
</pre>
<h3>Update translation</h3>
<p>Update all translation files:</p> 
<pre>$ make update-po
</pre>
<p>Install the translations files:</p> 
<pre>$ sudo make install-locale
</pre>
<p>Then use your favorite po editor, such as <b>poedit</b>.</p>
<p>Start Guake with a different locale (locales should be installed):</p> 
<pre>$ LC_ALL=fr_FR.UTF8 make run
</pre>
<h3>Update NEWS</h3>
<p>Update the <i>NEWS</i> file using the followng command:</p> 
<pre>make release-note-news
</pre>
<p>The <b>ChangeLog</b> files is not maintained but instead automatically generated by PBR when building the distribution packages.</p>
<p>Same goes for the <i>ChangeLog</i> file.</p> <h3>Versioning</h3>
<p>Versioning is automatically done using git tags. When a semver tag is pushed, a new version is automatically created by PBR.</p>
<p>PBR also has some magic to generate the version automatically from <b>sem-ver</b> tag found in the commit message. See the <b>Makefile</b>'s <b>tag-pbr</b> target.</p> <h3>GitHub Actions build</h3>
<p>GitHub Actions automatically check pull requests are compiling and check for code style.</p>
<p>Status of the latest build: &lt;https://github.com/Guake/guake/actions&gt;</p> <h3>Help for Package maintainers</h3>
<p>This page is primarily targeted to package maintainers, willing to build and distribute Guake inside a Linux Distribution, such as Debian, Arch, Fedora, and so on.</p>
<p>It gives some information about how Guake is built.</p> <h3>Dependencies</h3> <h3>System dependencies</h3>
<p>Here are the system dependencies of Guake for its execution:</p> <ul> <li>GTK: &gt;=3.18</li> <li>VTE: 2.91 (&gt;=`0.42 &lt;&lt;https://packages.ubuntu.com/xenial/gir1.2-vte-2.91&gt;&gt;`_). See doc here &lt;https://lazka.github.io/pgi-docs/#Vte-2.91&gt;</li> <li><b>gir1.2-keybinder-3.0</b></li> <li><b>gir1.2-notify-0.7</b></li> <li><b>gir1.2-vte-2.91</b></li> <li><b>libkeybinder3</b></li> <li><b>python3-cairo</b></li> <li><b>python3-dbus</b></li> <li><b>python3-gi</b></li>
</ul><p>Optional dependencies:</p> <ul> <li><b>libutempter0</b>: compatibility with <b>wall</b> or <b>screen</b> commands</li> <li>Any GTK theme: <b>numix-gtk-theme</b>, ...</li>
</ul><h3>Python dependencies</h3>
<p>The complete list of Python packages Guake requires for its execution is descripbed in the <b>Pipfile</b>, section <b>packages</b>.</p> <h3>Compatibility</h3>
<p>The Team is willing to see Guake available on every major Linux distribution. Do not hesitate to contact us through GitHub Issue or directly by email (<b>gaetan [at] xeberon.net)</b> if you see any issue when packageing Guake.</p>
<p>The major compatibility issues we experience if with the different version of VTE. We try to integrate new cool VTE features when they are ready, and protect them with test on the version installed on the user's environment, but there may still be mistakes made, breaking the software for a given environment. Do not hesitate to warn us for that!</p> <ul> <li>Source Code available on GitHub &lt;https://github.com/Guake/guake/&gt;.</li> <li>Official Homepage: &lt;https://guake.github.io&gt;</li> <li>Online Documentation is hosted on ReadTheDocs &lt;http://guake.readthedocs.io/&gt;.</li> <li></li>
</ul> <dl> 
<dt><b>If you are not a developer, you can still contribute to Guake by</b></dt> 
<dd>improving its translations in your language &lt;https://hosted.weblate.org/projects/guake/guake/&gt;. Guake users are welcome to support Weblate &lt;https://weblate.org/donate/&gt; in providing this service for free for OpenSource Projects.</dd>
</dl>
<p><b>Important note</b>: Do <b>NOT</b> use the domain guake.org, it has been registered by someone outside the team. We cannot be held responsible for the content on that web site.</p> <h2>Author</h2>
<p>Gaetan Semet</p> <h2>Copyright</h2>
<p>2018, Gaetan Semet</p>
