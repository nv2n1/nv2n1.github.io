---
title: "icewm-keys(5)"
name: "icewm-keys"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-keys/"
description: "icewm-keys – The \"keys\" file defines global keybindings to launch applications."
---

<h3>NAME</h3>
<pre> icewm-keys - icewm keys configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/keys
 $XDG_CONFIG_HOME/icewm/keys
 $HOME/.icewm/keys
 /etc/X11/icewm/keys
 /usr/share/icewm/keys
</pre> <h3>DESCRIPTION</h3>
<p>The &quot;keys&quot; file defines global keybindings to launch applications. A keybinding has three parts: the word <b>key</b>, a double-quoted string with an X11 key combination and a program with its arguments. These are separated by one or more spaces. Empty lines are allowed. Comment lines start with a hash.</p>
<p>For example, the following defines a hotkey to restart <b>icewm</b>:</p>

<pre>    key &quot;Ctrl+Shift+r&quot;      icesh restart
</pre>
<p>See the output of &quot;xmodmap -pk&quot; for a list of the many keystroke names you can use in icewm key definitions. Since IceWM version 3.4.0, bindings can not only be defined by their keystroke name, but also by their key label. In addition, the shifted key is now definable as well. For example, the key with + and = can be bound in either of the following four ways, which are identical:</p>

<pre>    key &quot;Ctrl+Shift+equal&quot;  xterm
    key &quot;Ctrl+Shift+=&quot;      xterm
    key &quot;Ctrl+plus&quot;         xterm
    key &quot;Ctrl++&quot;            xterm
</pre>
<p>To bind the mouse, use &quot;Pointer_Button1&quot; for button 1, and so on. This only works when the mouse is over the root window. See below for examples.</p>
<p>Sometimes you may want to start an application just once. For this, use the &quot;runonce&quot; keyword, which accepts an additional resource argument.</p>
<p>The command &quot;icesh keys&quot; instructs icewm to reload this file.</p> <h3>FORMAT</h3>
<p>The syntax of the <i>keys</i> file is as follows:</p> <dl> 
<dt><b>key</b> <b>&quot;</b><i>key_combination</i><b>&quot;</b> <i>program</i> <i>options</i></dt> 

</dl> 
<p>Where,</p>
<dl> 
<dt><b>key</b></dt> 
<dd>The word <b>key</b> begins the definition of a keybinding.</dd> 
<dt><i>key_combination</i></dt> 
<dd>A combination of modifiers and a key, like &quot;Ctrl+Alt+Delete&quot;. Valid modifiers are Alt, AltGr, Ctrl, Hyper, Meta, Shift, Super. Each modifier must be followed by a single plus-sign. The key is either a keystroke name or a key label. Instead of a key, mouse pointer buttons can be specified by &quot;Pointer_Button1&quot; and up, like &quot;Shift+Pointer_Button3&quot;.</dd> 
<dt><i>program</i> <i>options</i></dt> 
<dd><i>program</i> is the name of the executable or its path. It may start with a tilde or an environment variable, which will be expanded. The <i>options</i> are passed as arguments to the <i>program</i>.</dd> 
<dt><b>runonce</b></dt> 
<dd>Is an alternative to <b>key</b>. Its syntax is:</dd>
</dl> <dl> 
<dt><b>runonce</b> <b>&quot;</b><i>hotkey</i><b>&quot;</b> <b>&quot;</b><i>wmclass</i><b>&quot;</b> <i>program</i> <i>options</i></dt> 

</dl>  <p>Here <i>wmclass</i> is the resource name and/or class. The class must be prefixed by a dot. The program is only run when no other application window with the same <i>wmclass</i> exists. Icewm ignores key repeat events for this hotkey.</p> <dl> 
<dt><b>switchkey</b></dt> 
<dd>Is an alternative to <b>key</b>. In this case the <i>program</i> must print on standard output the definition of a dynamic <b>icewm-menu</b>(1). This menu will presented as a popup menu.</dd>
</dl>
<p>To include a double quote literally, as part of your program arguments, escape it with a backslash. A double-quoted string can be continued on the next line using a backslash-newline, but this is unnecessary as lines can be of arbitrary length.</p> <h3>EXAMPLES</h3>
<p>Following is the example <i>keys</i> file that ships with <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1):</p>

<pre>    # This is an example for IceWM's hotkey definition file.
    #
    # A list of all valid keyboard symbols can be found in
    # /usr/include/X11/keysymdef.h, XF86keysym.h, ...
    # Omit the XK_ prefixs and replace XF86XK_ prefixes by XF86.
    # Valid modifiers are Alt, AltGr, Ctrl, Shift, Meta, Super, Hyper.
    #
    key &quot;Alt+Ctrl+t&quot; xterm
    key &quot;Alt+Ctrl+b&quot; xdg-open about:blank
    key &quot;Alt+Ctrl+s&quot; xdg-open https://www.google.com
    key &quot;Super+KP_Subtract&quot; amixer sset PCM 5%-
    key &quot;Super+KP_Add&quot; amixer sset PCM 5%+
    # &quot;Multimedia key&quot; bindings for XFree86. Gather the
    # keycodes of your advanced function keys by watching the
    # output of the xev command whilst pressing those keys
    # and map those symbols using xmodmap.
    key &quot;XF86AudioLowerVolume&quot; amixer sset PCM 5%-
    key &quot;XF86AudioRaiseVolume&quot; amixer sset PCM 5%+
    key &quot;XF86AudioMute&quot; amixer sset PCM 0%
    key &quot;XF86HomePage&quot; xdg-open about:blank
    key &quot;XF86Search&quot; xdg-open https://www.google.com
    key &quot;XF86Eject&quot; eject
    # display and select monitor setup configurations
    switchkey &quot;Super+p&quot; icewm-menu-xrandr
    # display and select from all terminals
    switchkey &quot;Super+q&quot;     icesh -Z switchmenu
</pre>
<p>Following shows how to add mouse button bindings on the root window to change the current workspace rolling the mouse wheel on the desktop:</p>

<pre>    key &quot;Pointer_Button4&quot;   icesh goto prev
    key &quot;Pointer_Button5&quot;   icesh goto next
</pre>
<p>These are key bindings for single window tile operations to replace the <i>KeyWinArrange</i> key bindings from the <i>preferences</i> file:</p>

<pre>    key &quot;Ctrl+Alt+KP_Home&quot;  icesh -f sizeto 49% 49% top left
    key &quot;Ctrl+Alt+KP_Up&quot;    icesh -f sizeto 100% 49% top left
    key &quot;Ctrl+Alt+KP_Prior&quot; icesh -f sizeto 49% 49% top right
    key &quot;Ctrl+Alt+KP_Right&quot; icesh -f sizeto 49% 100% top right
    key &quot;Ctrl+Alt+KP_Next&quot;  icesh -f sizeto 49% 49% bottom right
    key &quot;Ctrl+Alt+KP_Down&quot;  icesh -f sizeto 100% 49% bottom left
    key &quot;Ctrl+Alt+KP_End&quot;   icesh -f sizeto 49% 49% bottom left
    key &quot;Ctrl+Alt+KP_Left&quot;  icesh -f sizeto 49% 100% top left
    key &quot;Ctrl+Alt+KP_Begin&quot; icesh -f sizeto 49% 49% center
</pre> <h3>FILES</h3>
<p>Locations for the <i>keys</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/keys
 $XDG_CONFIG_HOME/icewm/keys
 $HOME/.icewm/keys
 /etc/X11/icewm/keys
 /usr/share/icewm/keys
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
