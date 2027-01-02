---
title: "openbsd-cwm(1)"
name: "openbsd-cwm"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openbsd-cwm/"
description: "cwm – a lightweight and efficient window manager for X11"
---

<p><code>cwm</code> – a lightweight and efficient window manager for X11</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cwm</code></td> <td>[<code>-nv</code>] [<code>-c</code> <var>file</var>] [<code>-d</code> <var>display</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>cwm</code> is a window manager for X11 which contains many features that concentrate on the efficiency and transparency of window management, while maintaining the simplest and most pleasant aesthetic.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>file</var></dt> 
<dd>Specify an alternative configuration file. By default, <code>cwm</code> loads ~/.cwmrc, if present. Any error messages from lines in the configuration file will be sent to <i>stderr</i>; however, <code>cwm</code> will continue to process the rest of the configuration file.</dd> 
<dt><code>-d</code> <var>display</var></dt> 
<dd>Specify the display to use.</dd> 
<dt><code>-n</code></dt> 
<dd>Configtest mode. Only check the configuration file for validity.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Multiple <code>-v</code> options increase the verbosity.</dd>
</dl>
<p><code>cwm</code> actions are initiated either via key or mouse bindings. The following notations are used throughout this page:</p>
 <dl> 
<dt><code>C</code></dt> 
<dd>Control key.</dd> 
<dt><code>M</code></dt> 
<dd>Meta key.</dd> 
<dt><code>S</code></dt> 
<dd>Shift key.</dd> 
<dt><code>4</code></dt> 
<dd>Mod4 (windows) key.</dd> 
<dt><code>M1</code></dt> 
<dd>Left mouse button.</dd> 
<dt><code>M2</code></dt> 
<dd>Middle mouse button.</dd> 
<dt><code>M3</code></dt> 
<dd>Right mouse button.</dd>
</dl> <p>The default key bindings are:</p>
 <dl> 
<dt><code>CM-Return</code></dt> 
<dd>Spawn a new terminal.</dd> 
<dt><code>CM-Delete</code></dt> 
<dd>Lock the screen.</dd> 
<dt><code>M-Return</code></dt> 
<dd>Hide current window.</dd> 
<dt><code>M-Down</code></dt> 
<dd>Lower current window.</dd> 
<dt><code>M-Up</code></dt> 
<dd>Raise current window.</dd> 
<dt><code>M-slash</code></dt> 
<dd>Search for windows.</dd> 
<dt><code>C-slash</code></dt> 
<dd>Search for applications.</dd> 
<dt><code>CM-n</code></dt> 
<dd>Label current window.</dd> 
<dt><code>M-Tab</code></dt> 
<dd>Cycle through currently visible windows.</dd> 
<dt><code>MS-Tab</code></dt> 
<dd>Reverse cycle through currently visible windows.</dd> 
<dt><code>M-grave</code></dt> 
<dd>Cycle through currently visible windows of the same window class.</dd> 
<dt><code>MS-grave</code></dt> 
<dd>Reverse cycle through currently visible windows of the same window class.</dd> 
<dt><code>CM-x</code></dt> 
<dd>Close current window.</dd> 
<dt><code>CM-[n]</code></dt> 
<dd>Toggle visibility of group n, where n is 1–9.</dd> 
<dt><code>CM-a</code></dt> 
<dd>Toggle visibility of all groups.</dd> 
<dt><code>CM-g</code></dt> 
<dd>Toggle group membership of current window.</dd> 
<dt><code>M-Right</code></dt> 
<dd>Cycle through active groups.</dd> 
<dt><code>M-Left</code></dt> 
<dd>Reverse cycle through active groups.</dd> 
<dt><code>CMS-f</code></dt> 
<dd>Toggle freezing geometry of current window.</dd> 
<dt><code>CM-s</code></dt> 
<dd>Toggle stickiness of current window.</dd> 
<dt><code>CM-f</code></dt> 
<dd>Toggle full-screen mode of current window.</dd> 
<dt><code>CM-m</code></dt> 
<dd>Toggle maximization of current window.</dd> 
<dt><code>CM-equal</code></dt> 
<dd>Toggle vertical maximization of current window.</dd> 
<dt><code>CMS-equal</code></dt> 
<dd>Toggle horizontal maximization of current window.</dd> 
<dt><code>M-[hjkl]</code></dt> 
<dd>Move window by a small amount.</dd> 
<dt><code>MS-[hjkl]</code></dt> 
<dd>Move window by a large amount; see cwmrc(5).</dd> 
<dt><code>CM-[hjkl]</code></dt> 
<dd>Resize window by a small amount.</dd> 
<dt><code>CMS-[hjkl]</code></dt> 
<dd>Resize window by a large amount; see cwmrc(5).</dd> 
<dt><code>M-question</code></dt> 
<dd>Spawn “exec program” dialog.</dd> 
<dt><code>M-period</code></dt> 
<dd>Spawn “ssh to” dialog. This parses $HOME/.ssh/known_hosts to provide host auto-completion. <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will be executed via the configured terminal emulator.</dd> 
<dt><code>CM-w</code></dt> 
<dd>Spawn “exec WindowManager” menu, allowing a switch to another window manager.</dd> 
<dt><code>CMS-r</code></dt> 
<dd>Restart.</dd> 
<dt><code>CMS-q</code></dt> 
<dd>Quit.</dd>
</dl> <p>The default mouse bindings are:</p>
 <dl> 
<dt><code>M-M1</code></dt> 
<dd>Move current window.</dd> 
<dt><code>CM-M1</code></dt> 
<dd>Toggle group membership of current window.</dd> 
<dt><code>M-M2</code></dt> 
<dd>Resize current window</dd> 
<dt><code>M-M3</code></dt> 
<dd>Lower current window.</dd> 
<dt><code>CMS-M3</code></dt> 
<dd>Hide current window.</dd>
</dl> <p>The following key bindings may be used to navigate search and exec dialogs:</p>
 <dl> 
<dt><code>[Return]</code></dt> 
<dd>Select item.</dd> 
<dt><code>[Down], C-s</code> or <code>M-j</code></dt> 
<dd>Next item.</dd> 
<dt><code>[Up], C-r</code> or <code>M-k</code></dt> 
<dd>Previous item.</dd> 
<dt><code>[Backspace]</code> or <code>C-h</code></dt> 
<dd>Backspace.</dd> 
<dt><code>C-u</code></dt> 
<dd>Clear input.</dd> 
<dt><code>C-a</code></dt> 
<dd>List all available items.</dd> 
<dt><code>[Esc]</code></dt> 
<dd>Cancel.</dd>
</dl> <p><code>cwm</code> rereads its configuration file when it receives a hangup signal, <code>SIGHUP</code>, by executing itself with the name and arguments with which it was started. This is equivalent to the <var>restart</var> function.</p> <h2>SEARCH</h2>
<p><code>cwm</code> features the ability to search for windows by their current title, old titles, and by their label. The priority for the search results are: label, current title, old titles in reverse order, and finally window class name. <code>cwm</code> keeps a history of the 5 previous titles of a window.</p>
<p>When searching, the leftmost character of the result list may show a flag:</p>
 <dl> 
<dt>!</dt> 
<dd>Window is currently focused.</dd> 
<dt>&amp;</dt> 
<dd>Window is hidden.</dd>
</dl> <h2>APPLICATIONS</h2>
<p><code>cwm</code> manages a list of applications defined with the <code>command</code> configuration option.</p> <h2>GROUPS</h2>
<p><code>cwm</code> has the ability to group windows together, and use the groups to perform operations on the entire group instead of just one window. Together with the sticky option, this can be used to emulate virtual desktops.</p>
<p>To edit groups, use the group selection commands to toggle membership of a group. A blue border will be shown briefly on windows added to the current group, and a red border will be shown on those just removed.</p> <h2>MENUS</h2>
<p>Menus are recalled by clicking the mouse on the root window:</p>
 <dl> 
<dt><code>M1</code></dt> 
<dd>Show list of currently defined windows. Selecting an item will warp to that window, unhiding it if necessary.</dd> 
<dt><code>M2</code></dt> 
<dd>Show list of currently defined groups. Selecting an item will hide/unhide that group.</dd> 
<dt><code>M3</code></dt> 
<dd>Show list of applications as defined in the configuration file. Selecting an item will spawn that application.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DISPLAY</dt> 
<dd><code>cwm</code> starts on this display unless the <code>-d</code> option is given.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.cwmrc</dt> 
<dd>Default <code>cwm</code> configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cwmrc(5)</p> <h2>HISTORY</h2>
<p><code>cwm</code> was originally inspired by evilwm, but was rewritten from scratch due to limitations in the evilwm codebase. The from-scratch rewrite borrowed some code from 9wm, however that code has since been removed or rewritten.</p>
<p><code>cwm</code> first appeared in OpenBSD 4.2.</p> <h2>AUTHORS</h2>
<p><code>cwm</code> was developed by Marius Aamodt Eriksen ⟨marius@monkey.org⟩ with contributions from Andy Adamson ⟨dros@monkey.org⟩, Niels Provos ⟨provos@monkey.org⟩, and Antti Nykänen ⟨aon@iki.fi⟩. Ideas, discussion with many others.</p>
