---
title: "fvwm3-menu-directory(1)"
name: "fvwm3-menu-directory"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3-menu-directory/"
description: "fvwm-menu-directory – builds a directory browsing menu for fvwm"
---

<p>fvwm-menu-directory – builds a directory browsing menu for fvwm</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm-menu-directory [ --help|-h|-? ] [ --version|-V ] [ --name|-na NAME ] [ --title|-t NAME ] [ --item|-it NAME ] [ --icon-title|-icon-t XPM ] [ --icon-dir|-icon-d XPM ] [ --icon-file|-icon-f XPM ] [ --icon-app|-icon-a XPM ] [ --wm-icons ] [ --dir|-d NAME ] [ --order|-o NUM ] [ --[no]all|-a ] [ --[no]links|-l ] [ --xterm|-x CMD ] [ --exec-title|-exec-t CMD ] [ --exec-file|-exec-f CMD ] [ --exec-app|-exec-a [CMD] ] [ --command-title|-command-t CMD ] [ --command-file|-command-f CMD ] [ --command-app|-command-a CMD ] [ --[no]reuse|-r ] [ --[no]check-subdirs|-ch ] [ --special-dirs|-s [VALUE] ] [ --[no]memory-for-speed|-mem ] [ --menu-style|-men NAME ] [ --func-name|-f NAME ]</code></pre><h2>DESCRIPTION</h2>
<p>A perl script which provides an output to read in with PipeRead to build an fvwm menu containing a directory listing. Almost everything can be configured.</p> <h2>HINTS</h2>
<p>The title item with its own attached action is usually added to the menu. This may be used to define an action for the directory for which the menu is built, such as starting a terminal in this directory (the default). However, this may annoy some users. To disable the title action use <b>--command-title &quot;&quot;</b>, to remove the title completely use <b>--title &quot;&quot;</b>.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show the usage and exit.</p>
<p><b>--version</b></p>
<p>Show version and exit.</p>
<p><b>--name</b> <i>name</i></p>
<p>Menu name, used only with <b>--reuse</b>, default is MenuBrowser.</p>
<p><b>--title</b> <i>title</i></p>
<p>Menu title format, default is '%*-40p' - last 40 characters of the current full path. TAB can be specified as '\t', but in .fvwm2rc you should specify a double backslash or a real TAB.</p><p>Format specifiers: %d - the current directory name %p - the current directory full path.</p>
<p>These specifiers can receive an optional integer size, positive for right adjusted string or negative for left adjusted, example: %8x; and optional *num or *-num, which means to leave only the first or last (if minus) num of chars, the num must be greater than 3, since the striped part is replaced with ..., example: %*30x. Both can be combined: %-10*-20x, this instructs to get only the 20 last characters, but if the length is less then 10 - to fill with up to 10 spaces on the right.</p> <p><b>--item</b> <i>format</i></p>
<p>Menu item format, default is '%n'. TAB and width modifiers for %n, %N and %s can be specified as described in <b>--title</b> above. Note, specifying a non default format slows the script.</p><p>Format specifiers:</p>
 <pre>%n - file/dir name (without the path)
%N - file/dir name (full with the path)
%d - file/dir date (yyyy-mm-dd HH:MM:SS)
%D - file/dir date (yyyy-mm-dd)
%s - file/dir size (in bytes)
%t - file/dir type (File|Dir |Link|Sock|Blck|Char|Pipe)
%T - file/dir type (F|D|L|S|B|C|P)</pre> <p>Example: --title '%*-40p\tDate, Type\tSize' --item '%*40n\t%d %t\t%s'</p> <p><b>--icon-title</b> <i>icon</i></p>
<p>Menu title icon, default is none.</p>
<p><b>--icon-dir</b> <i>icon</i></p>
<p>Menu dir icon, default is none.</p>
<p><b>--icon-file</b> <i>icon</i></p>
<p>Menu file icon, default is none.</p>
<p><b>--icon-app</b> <i>icon</i></p>
<p>Menu application icon, default is none.</p>
<p><b>--wm-icons</b></p>
<p>Define icon names suitable for use with wm-icons package. Currently this is equivalent to: --icon-title menu/folder-open.xpm --icon-item menu/file.xpm --icon-dir menu/folder.xpm --icon-app menu/utility.xpm.</p>
<p><b>--dir</b> <i>dir</i></p>
<p>Starting dir, default is ${HOME-.}.</p>
<p><b>--order</b> <i>number</i></p>
<p>In the range (-6 .. 6), default is 5:</p> <pre>1 - do not sort
2 - dirs first
3 - files first
4 - sort by name
5 - dirs first
6 - files first</pre> <p>Negative number represents reverse order.</p> <p><b>--[no]all</b></p>
<p>Show hidden files, like in 'ls -A', default is <b>--noall</b>.</p>
<p><b>--[no]links</b></p>
<p>Follow linked directories, default is <b>--nolinks</b>.</p>
<p><b>--xterm</b> <i>command</i></p>
<p>X terminal call, default is 'xterm -e'.</p>
<p><b>--exec-title</b> <i>command</i></p>
<p>An fvwm Exec command on directory title (usually the shell), default is ${SHELL-/bin/sh}. '-' means no Exec command, i.e. Nop. If the command is not started with '^' X terminal call is prepended. The command is started in the currently browsed directory.</p>
<p><b>--exec-file</b> <i>command</i></p>
<p>An fvwm Exec command on regular files, default is ${EDITOR-vi}. '-' means no Exec command, i.e. Nop. If the command is not started with '^' X terminal call is prepended. The actual file name is appended to the command.</p>
<p><b>--exec-app</b> [<i>command</i>]</p>
<p>An fvwm Exec command on +x files, default is '-', which means the same command as on regular files. If no command is given, it is assumed to be empty - simply run the +x file. If the command is not started with '^' X terminal call is prepended. The actual file name is appended to the command.</p>
<p><b>--command-title</b> <i>command</i></p>
<p>An fvwm command to execute on title. If this option is not given (or command is '-'), the <b>--exec-title</b> is used instead. In the command, %d is substituted with the full directory path.</p><p>In fact, <i>--exec-title=tcsh</i> is equivalent to <i>--command-title='Exec cd %d; xterm</i> <i>-e tcsh'</i>.</p>
<p>The empty value disables the title action.</p> <p><b>--command-file</b> <i>command</i></p>
<p>An fvwm command to execute on regular files. If this option is not given (or command is '-'), the <b>--exec-file</b> is used instead. In the command, %f is substituted with the full file path.</p><p>In fact, <i>--exec-file=vi</i> is equivalent to <i>--command-file='Exec xterm -e vi %f'</i>.</p> <p><b>--command-app</b> <i>command</i></p>
<p>An fvwm command to execute on x files. If this option is not given (or command is '-'), the *--command-app* is used instead. In the command, `%f+` is substituted with the full file path.</p><p>In fact, <i>--exec-app=^exec</i> is equivalent to <i>--command-app='Exec exec %f'</i>.</p> <p><b>--[no]reuse</b></p>
<p>No pop-up menus, reuse the same menu, default is <b>--noreuse</b>. When you specify this option the Menu action is used, not Popup. Also, the <b>--name</b> parameter is not ignored, and <b>--dir</b> parameter is ignored if there is ~/.fvwm/.fvwm-menu-directory.dir file. This file is only created or used with this option specified, it is the only solution for the current fvwm menu state.</p>
<p><b>--[no]check-subdirs</b></p>
<p>Check all subdirs for having execute (+x) permission and replace &quot;Popup&quot;/&quot;Menu&quot; command with Nop for these without permissions. This has a visual effect of disabling popup triangle in the subdirectory item. The default is <b>--nocheck-subdirs</b>, because: 1) enabling this slows a bit the script, 2) with this option enabled, if no icons used and no dir/file separate sorting used there is no way to know that the item is directory and not file.</p>
<p><b>--special-dirs</b> <i>value</i></p>
<p>Add .. or ~ or / special directories according to given optional value. Without with option these directories are not added. Default value if not specified is &quot;1,2&quot;. The value is comma separated ordered special directory indexes, where 1 is parent directory, 2 is home directory, 3 is root directory. If minus is prepended to the value, special directories are added at the bottom of menu instead of top. Value 0 or any bad value is equivalent to non-specifying this option at all.</p>
<p><b>--[no]memory-for-speed</b></p>
<p>Use speed optimization, i.e. use previously created directory menus without destroying it when closed, default is <b>--nomemory-for-speed</b>.</p><p>Warning: speed optimization takes up a lot of memory that is never freed again while fvwm is running.</p> <p><b>--menu-style</b> <i>name</i></p>
<p>Assign MenuStyle name to the menus.</p>
<p><b>--func-name</b> <i>name</i></p>
<p>Overwrite the default MissingSubmenuFunction name that is FuncFvwmMenuDirectory.</p>
<p>Option parameters can be specified either using '=' or in the next argument. Short options are ok if not ambiguous: -a, -x, -icon-f; but be careful with short options, what is now unambiguous, can become ambiguous in the next versions.</p> <h2>USAGE</h2>
<p>Put this into your fvwm configuration file to invoke the script:</p>
 <pre>AddToFunc FuncFvwmMenuDirectory
+ I PipeRead &quot;fvwm-menu-directory -d $0&quot;</pre> <p>More complex example:</p>
 <pre>AddToFunc FuncFvwmMenuDirectory
+ I PipeRead &quot;fvwm-menu-directory -d '$0' -x 'Eterm -g 80x40 -e' \\
    -a -l -o 6 --exec-app --exec-title 'tcsh -l' \\
    --exec-file 'vim -R' -t 'Go to: %d' --wm-icons&quot;</pre> <p>And put this in the menu from which you want to pop-up the directory menus:</p>
 <pre>AddToMenu SomeMenu MissingSubmenuFunction FuncFvwmMenuDirectory
+ &quot;Home Directory&quot; Popup $[HOME]
+ &quot;Httpd Directory&quot; Popup /home/httpd</pre> <p>Note: please use absolute path names.</p>
<p>It is a good idea to set the menu pop-up delay to something positive and enable busy cursor</p>
 <pre>MenuStyle * PopupDelayed, PopupDelay 200
BusyCursor DynamicMenu True</pre> <p>in your configuration file when using this script for better results.</p>
<p>Another interesting usage ('--reuse' or '-r' is mandatory for this):</p>
 <pre>AddToMenu Browser
+ DynamicPopupAction PipeRead \\
  &quot;fvwm-menu-directory -r -na Browser -d / -s&quot;
AddToMenu SomeMenu &quot;My Browser&quot; Menu Browser</pre> <p>Here the '--dir' parameter (starting directory) is ignored if there is ~/.fvwm/.fvwm-menu-directory.dir file, which you can delete.</p> <h2>AUTHORS</h2>
<p>Inspired on 1999-06-07 by Dominik Vogt <i></i> &lt;domivogt@fvwm.org&gt;.</p>
<p>Rewritten on 1999-08-05 by Mikhael Goikhman <i></i> &lt;migo@homemail.com&gt;.</p> <h2>COPYING</h2>
<p>The script is distributed by the same terms as fvwm itself. See GNU General Public License for details.</p> <h2>BUGS</h2>
<p>Report bugs to <i></i> &lt;fvwm-workers@fvwm.org&gt; or <i></i> &lt;https://github.com/fvwmorg/fvwm3&gt;.</p>
