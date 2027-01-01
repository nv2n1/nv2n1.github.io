---

title: "xbindkeys(1)"
name: "xbindkeys"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbindkeys/"
description: "xbindkeys – a grabbing keys program for X"
---

<p>xbindkeys – a grabbing keys program for X</p> <h2>SYNOPSIS</h2>
<pre><code>xbindkeys [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>XbindKeys</i> is a program that grabs key and mouse button events in X and starts associated shell commands.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<p>Available command line options are as follows:</p>
<dl> 
<dt><b>-d, --defaults</b></dt> 
<dd>Print a default rc file</dd> 
<dt><b>-f, --file</b></dt> 
<dd>Use an alternative rc file</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Short help on options plus version/author info.</dd> 
<dt><b>-X, --display</b></dt> 
<dd>Set X display to use</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>More information on xbindkeys when it runs  </dd> 
<dt><b>-k, --key</b></dt> 
<dd>Identify one key pressed (useful for configuration)  </dd> 
<dt><b>-mk, --multikey</b></dt> 
<dd>Identify multi key pressed (useful for configuration)  </dd> 
<dt><b>-g, --geometry</b></dt> 
<dd>size and position of window with -k|-mk option  </dd> 
<dt><b>-n, --nodaemon</b></dt> 
<dd>don't start as daemon  </dd>
</dl>
<p>If guile support has not been disabled:</p>
<dl> 
<dt><b>-dg, --defaults-guile</b></dt> 
<dd>Print a default guile configuration file  </dd> 
<dt><b>-fg, --file-guile</b></dt> 
<dd>Use an alternative guile configuration file  </dd>
</dl> <h2>XBINDKEYSRC</h2>
<p>XBindKeys default configuration file is at $HOME/.xbindkeysrc, used only for one user.</p>
<p>The configuration file consists of commands in double quotes, and associated keys in the next line.</p>
<p>Comments are started with a pound (#) and extend to the end of the line.</p>
<p>You can see a default configuration with --defaults</p>

 <h2>KEYSYMS</h2>
<p>The program expects combinations of keysyms to be used by using plus (+) characters to combine them together.</p>
<p>The format of a command line is:</p>
<pre>    &quot;command to start &amp;&quot;

       associated key</pre>
<p>To specify an associated key, you can use `xbindkeys --key` or
<br/> `xbindkeys --multikey` and put one of the two lines in the configuration file.</p><p>A list of keys is in /usr/include/X11/keysym.h and in /usr/include/X11/keysymdef.h. The XK_ is not needed.</p>
<p>List of modifiers:</p>
<pre>    Release, Control, Shift, Mod1 (Alt), Mod2 (NumLock),

    Mod3 (CapsLock), Mod4, Mod5 (Scroll).</pre>
<p>The release modifier is not a standard X modifier, but you can use it if you want to catch release events instead of press events. Modifiers are not case sensitive.</p><p>By defaults, xbindkeys does not pay attention to the modifiers NumLock, CapsLock and ScrollLock. Add the lines below in the configuration file if you want to pay attention to them.</p>
<p> <br/> keystate_numlock = enable</p>
<pre>    keystate_capslock = enable

    keystate_scrolllock= enable
</pre> <h2>EXAMPLES</h2>
<p># control+shift+q starts xterm</p>
<pre>&quot;xterm&quot;

  control+shift + q</pre>
<pre># Menu key starts xbindkeys_show
&quot;xbindkeys_show&quot;

  Menu</pre>
<pre># Control + mouse button 1 starts xterm
&quot;xterm&quot;

  Control + b:1</pre>
<pre># Control+Shift+a  release event starts rxvt
&quot;rxvt&quot;

  release+control+shift + a</pre>
<pre># Control + mouse button 2 release event starts rxvt
&quot;rxvt&quot;

  Control + b:2 + Release
</pre> <h2>SCHEME CONFIGURATION STYLE</h2>
<p>A scheme configuration can be used if guile support has not been disabled. The standard configuration is loaded only if the scheme configuration is not available.</p>
<p>For more details, please see here</p>
<pre>  http://www.gnu.org/software/guile/guile.html</pre>
<pre><b>Note: The guile configuration file is prefered for non trivial</b>
<b>configurations, for example double click, timed click or key combinations.</b></pre>
<pre>The default location is ~/.xbindkeysrc.scm</pre>
<pre>Use xbindkeys --defaults-guile for more details.</pre>
<pre>And xbindkeys --defaults-guile &gt; ~/.xbindkeysrc.scm to use this method.
</pre> <h2>NOTE</h2>
<p>xbindkeys reloads the configuration file if modified. Send a HUP signal to force reloading:</p>
<p>killall -HUP xbindkeys</p>
<p>When a HUP signal is sent to xbindkeys, changes take effect only after moving the mouse.</p>
 <h2>BUGS</h2>
<p>If you find a bug, please send mail to &lt;xbindkeys-devel@nongnu.org&gt;</p> <h2>HOMEPAGE</h2>
<pre>https://www.nongnu.org/xbindkeys/</pre>
 <h2>AUTHOR</h2>
<p>Philippe Brochard &lt;hocwp@free.fr&gt;</p>
<pre>Marcello Mathias Herreshoff for guile support &lt;marcello@hummer.stanford.edu&gt;
</pre> <h2>FILES</h2>
<pre>$HOME/.xbindkeysrc
        The users configuration file.</pre>
<pre>$HOME/.xbindkeysrc.scm
        The users configuration file in scheme
        (if guile support has not been disabled).</pre>
 <h2>SEE ALSO</h2>
<pre><b>xbindkeys_show</b>
    Utility for showing the actual keybinding with xbindkeys
<b>xmodmap(1x)</b>
    Utility for modifying keymap &amp; button mappings in X.
<b>xev(1x)</b>
    Print contents of X events.
<b>/usr/include/X11/keysymdef.h</b>
    X11 KeySym definitions.
</pre>
