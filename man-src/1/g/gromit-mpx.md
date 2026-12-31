---

title: "gromit-mpx(1)"
name: "gromit-mpx"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gromit-mpx/"
description: "Gromit-MPX – Presentation helper to make annotations on screen"
---

<p>Gromit-MPX – Presentation helper to make annotations on screen</p> <h2>SYNOPSIS</h2>
<pre><code>gromit-mpx [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gromit-MPX</b> enables you to make multi-pointer annotations on your screen. It can run in the background and be activated on demand to let you draw over all your currently running applications. The drawing will stay on screen as long as you want, you can continue to use your applications while the drawing is visible. <br/> <b>Gromit-MPX</b> is XInput-Aware, so if you have a graphic tablet you can draw lines with different strength, colour, erase things, etc. <br/> Since you typically want to use the program you are demonstrating and highlighting something is a short interruption of you workflow, Gromit-MPX is activated by either a hotkey or a repeated invocation of Gromit-MPX (the latter can e.g. used by other applications or your windowmanager).</p> <h2>KEYBOARD CONTROL</h2>
<p>By default, Gromit-MPX grabs the &quot;F9&quot; key (this can be changed using the &quot;--key&quot; option), making it unavailable to other application. The available shortcuts are:</p>
<dl> 
<dt><b>F9</b></dt> 
<dd>toggle painting</dd> 
<dt><b>SHIFT-F9</b></dt> 
<dd>clear screen</dd> 
<dt><b>CTRL-F9</b></dt> 
<dd>toggle visibility</dd> 
<dt><b>ALT-F9</b></dt> 
<dd>quit Gromit-MPX</dd>
</dl> <h2>OPTIONS (STARTUP)</h2>
<p>A short summary of the available commandline arguments for invoking Gromit-MPX, see below for the options to control an already running Gromit-MPX process:</p>
<dl> 
<dt><b>-a, --active</b></dt> 
<dd>start Gromit-MPX and immediately activate it.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>gives some debug output.</dd> 
<dt><b>-k &lt;keysym&gt;, --key &lt;keysym&gt;</b></dt> 
<dd>will change the key used to grab the mouse. &lt;keysym&gt; can e.g. be &quot;F9&quot;, &quot;F12&quot;, &quot;Control_R&quot; or &quot;Print&quot;. To determine the keysym for different keys you can use the <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) command. You can specify &quot;none&quot; to prevent Gromit-MPX from grabbing a key.</dd> 
<dt><b>-K &lt;keycode&gt;, --keycode &lt;keycode&gt;</b></dt> 
<dd>will change the key used to grab the mouse. Under rare circumstances identifying the key with the keysym can fail. You can then use the keycode to specify the key uniquely. To determine the keycode for different keys you can use the <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) command.</dd> 
<dt><b>-o, --opacity &lt;value&gt;</b></dt> 
<dd>will set the initial opacity of the window using a floating point value between 0 and 1.</dd> 
<dt><b>-u &lt;keysym&gt;, --undo-key &lt;keysym&gt;</b></dt> 
<dd>will change the key used to undo/redo strokes. &lt;keysym&gt; can e.g. be &quot;F9&quot;, &quot;F12&quot;, &quot;Control_R&quot; or &quot;Print&quot;. To determine the keysym for different keys you can use the <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) command. You can specify &quot;none&quot; to prevent Gromit-MPX from grabbing a key.</dd> 
<dt><b>-U &lt;keycode&gt;, --undo-keycode &lt;keycode&gt;</b></dt> 
<dd>will change the key used to undo/redo strokes. Under rare circumstances identifying the key with the keysym can fail. You can then use the keycode to specify the key uniquely. To determine the keycode for different keys you can use the <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) command.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>will show the Gromit-MPX version.</dd>
</dl> <h2>OPTIONS (CONTROL)</h2>
<p>A sort summary of the available commandline arguments to control an already running Gromit-MPX process, see above for the options available to start Gromit-MPX.</p>
<dl> 
<dt><b>-c, --clear</b></dt> 
<dd>will clear the screen.</dd> 
<dt><b>-q, --quit</b></dt> 
<dd>will cause the main Gromit-MPX process to quit.</dd> 
<dt><b>-t, --toggle</b></dt> 
<dd>will toggle the grabbing of the cursor.</dd> 
<dt><b>-v, --visibility</b></dt> 
<dd>will toggle the visibility of the window.</dd> 
<dt><b>-y, --redo</b></dt> 
<dd>will redo the last undone drawing stroke.</dd> 
<dt><b>-z, --undo</b></dt> 
<dd>will undo the last drawing stroke.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_CURRENT_DESKTOP</b></dt> 
<dd>Gromit-MPX uses this to determine which desktop environment it is running on.</dd> 
<dt><b>XDG_CURRENT_SESSION</b></dt> 
<dd>Gromit-MPX uses this to determine whether is is running under X11 or Wayland.</dd> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>Directory to search for user's custom configuration file, defaults to <b>~</b><i>/.config/</i><b>.</b></dd> 
<dt><b>GDK_CORE_DEVICE_EVENTS</b></dt> 
<dd>If set, GDK does not use the XInput extension and only reacts to core X input events. This renders Gromit-MPX unusable, it will detect this and bail out with an error message.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>gromit-mpx.cfg</i></dt> 
<dd>Configuration file which defines pens and maps mouse buttons and modifiers to them. Searched for in user's custom configuration file directory and, if not found there, in <i>/etc/gromit-mpx/</i>.</dd>
</dl> <h2>BUGS</h2>
<p>When there is no compositing manager such as Compiz, xcompmgr or Mutter running, Gromit-MPX falls back to a legacy drawing mode. This may drastically slow down your X-Server, especially when you draw very thin lines. It makes heavy use of the shape extension, which is quite expensive if you paint a complex pattern on screen. Especially terminal-programs tend to scroll incredibly slow if something is painted over their window.</p>
<p>XFCE per default grabs Ctrl-F1 to Ctrl-F12 (switch to workspace 1-12) and Alt-F9 (minimize window) which renders Gromit-MPX's default hotkey mapping unusable. Gromit-MPX detects XFCE and changes the default hotkeys to Home and End. Those can can still be overridden by the user.</p>
 <h2>AUTHORS</h2>
<p>Simon Budig &lt;simon@gimp.org&gt; Christian Beier &lt;info@christianbeier.net&gt;</p>
<p>This manual page was written by Pierre Chifflier &lt;chifflier@cpe.fr&gt; and Simon Budig for the original Gromit and extended for Gromit-MPX by Christian Beier.</p>
