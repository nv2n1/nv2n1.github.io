---
title: "fluxbox-menu(5)"
name: "fluxbox-menu"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fluxbox-menu/"
description: "fluxbox-menu – fluxbox(1) menu syntax"
---

<p>fluxbox-menu – <a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) menu syntax</p> <h2>SYNOPSIS</h2>
<p>/usr/local/share/fluxbox/menu</p><p>~/.fluxbox/menu</p><p>~/.fluxbox/windowmenu</p><h2>SYNTAX</h2>
<p>Variable parameters are shown in emphasis: <i>argument</i></p>
<p>All other characters shown are required verbatim. Whitespace is only required to delimit words, but it is fine to add more whitespace.</p> <h2>DESCRIPTION</h2>
<p>There are two types of menus in fluxbox which can be configured.</p>
<p>The first is the root menu, which normally appears when you right-click on the desktop.</p>
<p>The first is the <b>ROOT MENU</b> (Or right-click menu), is usually bound to a right-click on the desktop, though this binding can be changed in the ‘keys’ file (<b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b>). This same syntax is used for the <b>CustomMenu</b> command, also mentioned in <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b>.</p>
<p>Fluxbox installs a default root menu file in <b>/usr/local/share/fluxbox/menu</b>. You can also use fluxbox -i to confirm this location. Of course this system-wide menu can be customized for all users at once, but it is also possible to create an individual menu file for each user. By convention, users create a menu file in <b>~/.fluxbox/menu</b>. Once you’ve created your own menu file, you’ll want to make sure that you properly declare this location in your ‘init’ file so that fluxbox knows where to look. See <b>RESOURCES</b>, below for details.</p>
<p>The second type is the <b>WINDOW MENU</b>, which defines the contents of the menu which appears when you right-click on a window’s titlebar or iconbar. This opens a menu file as defined by <b>~/.fluxbox/windowmenu</b>. If this file does not exist, fluxbox will copy in the default from <b>/usr/local/share/fluxbox/windowmenu</b>.</p>
<p>You do not need to “reload” fluxbox after editing the apps file, the changes should be taken into account the next time you open the menu.</p> <h2>ROOT MENU</h2>
<p>The root menu must begin with a <b>[begin]</b> tag and end with an <b>[end]</b> tag, and every tag must be on its own line.</p>
<p>There are up to four fields in a menu line. They are of the form</p>
<p>[<i>tag</i>] (<i>label</i>) {<i>command</i>} &lt;'icon'&gt;</p>
<p>The &lt;'icon'&gt; field is always optional when shown below. If specified, the <i>icon</i> will be scaled down and displayed in the menu alongside the text label of the item. It must be in .xpm or .png format.</p>
<p>Any line that starts with a <i>#</i> or <i>!</i> is considered a comment and ignored by fluxbox. Also, in the label/command/filename fields you can escape any character. Using <i>\\</i> inserts a literal back-slash into the label/command/filename field.</p>
<p>You may enter labels, commands, and icons using characters from any <b><a href="/docs/linux/man/1-iconv/">iconv</a>(1)</b> language/locale by specifying the encoding used via the <b>[encoding]</b> tag, detailed below.</p> <h3>Structural Tags</h3>
<p><b>[begin]</b> (<i>title</i>)</p>
<p>This tells fluxbox to start parsing the menu file. This tag is required for fluxbox to read your menu file. If it cannot find it, the system default menu is used in its place. The <i>title</i> appears at the top of the menu. And <b>[end]</b> tag is required to end the menu.</p>
<p><b>[submenu]</b> (<i>label</i>) {<i>title</i>} &lt;'icon'&gt;</p>
<p>This tells fluxbox to create and parse a new menu, which is inserted as a submenu into the parent menu. These menus are parsed recursively, so there is no limit to the number of levels or nested submenus you can have. The <i>label</i> is the text that will appear in the parent menu, and the <i>title</i> is shown at the top of the submenu. If omitted, the <i>title</i> will be the same as the <i>label</i>. An <b>[end]</b> tag is required to end the submenu.</p>
<p><b>[end]</b></p>
<p>This tells fluxbox that it is at the end of a menu. This can either be a <b>[submenu]</b> or the <b>[begin]</b> tag of the main root menu. There must be at least one of these tags in your menu to correspond to the required <b>[begin]</b> tag, and one for each <b>[submenu]</b>.</p>
<p><b>[encoding]</b> {<i>encoding</i>}</p>
<p>This begins an <b>[encoding]</b> section and specifies the string encoding of all strings until the matching <b>[endencoding]</b> tag. For a list of available encodings on your system, run <b>iconv -l</b>.</p>
<p><b>[endencoding]</b></p>
<p>This ends an <b>[encoding]</b> section.</p>
<p><b>[include]</b> (<i>path</i>)</p>
<p>Parses the file specified by filename inline with the current menu. The <i>path</i> can be the full path to a file or it can begin with <b>~/</b>, which will be expanded into your home directory. If <i>path</i> is a directory, then all files in that directory are included.</p>
<p><b>[separator]</b></p>
<p>This will create a nice separation line. Useful for splitting up sections in a “pretty” way. The optional <i>comment</i> is not displayed, but can be useful for internal documentation or script parsing of menu files.</p>
<p><b>[nop]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>Insert a non-operational item into the current menu. This is much like <b>[separator]</b>, but instead of a line, it inserts a <i>label</i>. This can be used to help format the menu into blocks or sections if so desired. The <i>label</i> is optional, and if omitted a blank item will be inserted.</p> <h3>Applications</h3>
<p><b>[exec]</b> (<i>label</i>) {<i>command...</i>} &lt;'icon'&gt;</p>
<p>Inserts a command item into the menu. When you select the menu item from the menu, fluxbox runs <i>command...</i> in your <b>$SHELL</b> (or /bin/sh if $SHELL is not set). You can use this to launch applications, run shell scripts, etc. Since all arguments are passed verbatim to the shell, you can use environment variables, pipes, or anything else the shell can do. Note that processes only see environment variables that were set before fluxbox started (such as in ~/.fluxbox/startup).</p> <h3>Fluxbox Functions</h3>
<p><b>[config]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>Inserts a fluxbox native submenu item, containing numerous configuration options concerning window placement, focus style, window moving style, etc. See <b>Configuration Menu</b> in <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> for details.</p>
<p><b>[reconfig]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>When selected this item re-reads the current style and menu files and applies any changes. This is useful for creating a new style or theme, as you don’t have to constantly restart fluxbox every time you save your style. However, fluxbox automatically rereads the menu whenever it changes.</p>
<p><b>[restart]</b> (<i>label</i>) {<i>command</i>} &lt;'icon'&gt;</p>
<p>This tells fluxbox to restart. If <i>command</i> is supplied, it shuts down and runs the command (which is commonly the name of another window manager). If <i>command</i> is omitted, fluxbox restarts itself.</p>
<p><b>[exit]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>Inserts an item that shuts down and exits fluxbox. Any open windows are reparented to the root window before fluxbox exits.</p>
<p><b>[style]</b> (<i>label</i>) {<i>filename</i>} &lt;'icon'&gt;</p>
<p>This tells fluxbox to insert an item that, when selected, reads style file named filename and apply the new textures, colors and fonts to the current running session.</p>
<p><b>[stylesmenu]</b> (<i>directory</i>) &lt;'icon'&gt;</p>
<p>Reads all filenames from the specified directory, assuming that they are all valid style files, and creates inline menu items in the current menu for every filename, that, when selected by the user will apply the selected style file to the current session. The labels that are created in the menu are the filenames of the style files.</p>
<p><b>[stylesdir]</b> (<i>label</i>) {<i>directory</i>} &lt;'icon'&gt;</p>
<p>Creates a submenu entry with <i>label</i> (that is also the title of the new submenu), and inserts in that submenu all filenames in the specified <i>directory</i>, assuming that they are all valid style files (directories are ignored) in the same way as the <b>[stylesdir]</b> command does. Both <b>[stylesdir]</b> and <b>[stylesmenu]</b> commands make it possible to install style files without editing your init file.</p>
<p><b>[wallpapers]</b> (<i>directory</i>) {<i>command</i>} &lt;'icon'&gt;</p>
<p>This inserts a menu item to set the wallpaper for each file in the given directory. The <i>command</i> is optional, and defaults to <b>fbsetbg</b>.</p>
<p><b>[workspaces]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>This tells fluxbox to insert a link to the workspaces menu directly into your menu. See <b>Workspace Menu</b> in <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> for details.</p>
<p><b>[</b><i>command</i><b>]</b> (<i>label</i>) &lt;'icon'&gt;</p>
<p>In addition to the commands above, any legal keys file <i>command</i> may be used as a menu item. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> for more information.</p> <h2>WINDOW MENU</h2>
<p>Like the <b>ROOT MENU</b>, this menu file must start with <b>[begin]</b> and end with <b>[end]</b>. However, this file consists of only one <b>[</b><i>tag</i><b>]</b> per line with no labels, commands, or icons.</p>
<p>The available tags in this menu are:</p>
<p><b>[shade]</b></p>
<p>Provides a menu item to shade or unshade (or, roll-up) the window. This is equivalent to the shade titlebar button.</p>
<p><b>[stick]</b></p>
<p>Provides a menu item to stick or unstick the window. Stuck windows are displayed on all workspaces. This is equivalent to the stick titlebar button.</p>
<p><b>[maximize]</b></p>
<p>Provides a menu item to maximize or unmaximize the window, equivalent to the maximize titlebar button. The button with which you click alters the behaviour of this item as follows:</p>
<p>•Button 1 (Un)Maximize as normal.</p>

<p>•Button 2 (Un)Maximize window vertically.</p>

<p>•Button 3 (Un)Maximize window horizontally.</p> <p><b>[iconify]</b></p>
<p>Provides a menu item to iconify (or, minimize) the window, equivalent to the iconify titlebar button.</p>
<p><b>[close]</b></p>
<p>Closes the window gracefully, equivalent to the titlebar button.</p>
<p><b>[kill]</b></p>
<p>Kills the window’s process, like <b><a href="/docs/linux/man/1-xkill/">xkill</a>(1)</b>.</p>
<p><b>[raise]</b></p>
<p>Raise the window to the top of the stack within its layer.</p>
<p><b>[lower]</b></p>
<p>Lower the window to the bottom of the stack within its layer.</p>
<p><b>[settitledialog]</b></p>
<p>Opens a dialog which can be used to set the window’s title. Some applications may re-set their own title from time-to-time, wiping out your setting.</p>
<p><b>[sendto]</b></p>
<p>Sends the window to a different workspace. When you select the workspace with a middle-click, fluxbox will also change to the new workspace. A regular click only sends the window.</p>
<p><b>[layer]</b></p>
<p>Adds a “Layer...” submenu which lets you change the layer of this window.</p>
<p><b>[alpha]</b></p>
<p>Adds a “Transparency...” submenu which lets you change the focused and unfocused transparency of this window.</p>
<p><b>[extramenus]</b></p>
<p>Adds the “Remember...” menu item, which allows you to specify which settings should be stored in the ‘apps’ file (See <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for more details).</p>
<p><b>[separator]</b></p>
<p>Adds a horizontal line to the menu</p> <h2>FILES</h2>
<p><b>~/.fluxbox/menu</b></p>
<p>This is the default location for the user’s root menu.</p>
<p><b>/usr/local/share/fluxbox/menu</b></p>
<p>This is the system-wide root menu file. It will be used if the user’s root menu is missing or unparseable.</p>
<p><b>~/.fluxbox/windowmenu</b></p>
<p>This is the user’s window menu definition file</p>
<p><b>/usr/local/share/fluxbox/menu</b></p>
<p>This is the default window menu. If the user does not have this file, it will be copied to <b>~/.fluxbox/windowmenu</b> on fluxbox startup.</p> <h2>RESOURCES</h2>
<p><b>session.menuFile:</b> <i>location</i></p>
<p>This may be set to override the location of the user’s root menu.</p> <h2>ENVIRONMENT</h2>
<p>The <i>comand...</i> field of the <b>[exec]</b> tag can take advantage of other environment variables if they are set before fluxbox is started.</p> <h2>EXAMPLES</h2>
<p><b>Root Menu</b>.</p>
 <pre># fluxbox menu file
[begin] (fluxbox)
    [exec] (rxvt) {rxvt -ls} &lt;/usr/X11R6/share/icons/terminal.xpm&gt;
    [exec] (netscape) {netscape -install}
    [exec] (The GIMP) {gimp}
    [exec] (XV) {xv}
    [exec] (Vim) {rxvt -geometry 132x60 -name VIM -e screen vim}
    [exec] (Mutt) {rxvt -name mutt -e mutt}
    [submenu] (mozilla)
        [exec] (browser) {mozilla -browser}
        [exec] (news) {mozilla -news}
        [exec] (mail) {mozilla -mail}
        [exec] (edit) {mozilla -edit}
        [exec] (compose) {mozilla -compose}
    [end]
    [submenu] (Window Manager)
        [exec] (Edit Menus) {nedit ~/.fluxbox/menu}
        [submenu] (Style) {Which Style?}
            [stylesdir] (~/.fluxbox/styles)
            [stylesmenu] (fluxbox Styles) {/usr/local/share/fluxbox/styles}
        [end]
        [config] (Config Options)
        [reconfig] (Reconfigure)
        [restart] (Restart)
    [end]
    [exit] (Log Out)
[end]</pre> <p><b>Default Window Menu</b>.</p>
 <pre>[begin]
  [shade]
  [stick]
  [maximize]
  [iconify]
  [raise]
  [lower]
  [settitledialog]
  [sendto]
  [layer]
  [alpha]
  [extramenus]
  [separator]
  [close]
[end]</pre>  <h2>AUTHORS</h2>
<p>•Jim Ramsay &lt;i.am at jimramsay com&gt; (&gt;fluxbox-1.0.0)</p>

<p>•Curt Micol &lt;asenchi at asenchi com&gt; (&gt;fluxbox-0.9.11)</p>

<p>•Tobias Klausmann &lt;klausman at users sourceforge net&gt; (⟨fluxbox-0.9.11)</p>

<p>•Grubert &lt;grubert at users sourceforge net&gt; (fluxbox)</p>

<p>•Matthew Hawkins &lt;matt at mh dropbear id au&gt; (blackbox)</p>

<p>•Wilbert Berendsen &lt;wbsoft at xs4all nl&gt; (blackbox)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) <a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5) <a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5) <a href="/docs/linux/man/1-xkill/">xkill</a>(1) <a href="/docs/linux/man/1-iconv/">iconv</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
