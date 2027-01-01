---

title: "irxevent(1)"
name: "irxevent"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irxevent/"
description: "irxevent – infrared X-event sender"
---

<p><b>irxevent</b> - infrared X-event sender</p> <h2>SYNOPSIS</h2>
<pre><code>irxevent [option]... [config file]</code></pre><h2>DESCRIPTION</h2>
<p>Irxevent is a program to send button clicks and key presses to X applications triggered by a LIRC driven remote control. You can control your favorite CD/MP3 player, your TV tuner program or any other X application that responds to keyboard or mouse input. If you like to you can send emacs ^X^S from your armchair.</p>
<p>Irxevent is a complement to <a href="/docs/linux/man/1-irexec/">irexec</a>(1) and <a href="/docs/linux/man/1-irpty/">irpty</a>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <b>--daemon</b></dt> 
<dd>Fork and run in background</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Display version</dd>
</dl> <h2>FILES</h2>
<p>Irxevent works with the same config file as irexec and irpty (~/.config/lircrc). For a complete sample lircrc look at examples/lircrc.</p>
<p>Part of your .lircrc could look like this:</p>

<pre>begin
        prog = irxevent
        button = VIDEO_UP
        config = Key SHIFT-KP_Add CurrentWindow
end
begin
        prog = irxevent
        button = VIDEO_DOWN
        config = Key SHIFT-KP_Subtract CurrentWindow
end
begin
        prog = irxevent
        button = STOP
        config = Key ctrl-c CurrentWindow
end
begin
        prog = irxevent
        button = 0
        config = Key f xawtv
        config = Key f xawtv
end
begin
        prog = irxevent
        button = POWER
        config = Key q xawtv
end
begin
        prog = irxevent
        button = CH_DOWN
        config = Button 1 329 92 kscd
end
begin
        prog = irxevent
        button = UP
        config = Button 1 110 80 GQmpeg
end
begin
        prog = irxevent
        button = DOWN
        config = Button 1 130 80 GQmpeg
end</pre>
<p>Simply said <i>config</i> = lines may look like this:</p>

<pre>config = Key [shift-][ctrl-][alt-]&lt;key&gt; [Focus] &lt;windowname&gt;
        | WindowID &lt;id&gt; | CurrentWindow | RootWindow
config = Button &lt;button&gt; &lt;x&gt; &lt;y&gt; [Focus] &lt;windowname&gt; | WindowID &lt;id&gt;
        | CurrentWindow | RootWindow
config = xy_Key &lt;x&gt; &lt;y&gt; [shift-][ctrl-][alt-]&lt;key&gt; [Focus]
        &lt;windowname&gt; | WindowID id | CurrentWindow | RootWindow</pre>
<p>Some more examples:</p>

<pre>config = Key Up xawtv
config = Key Down xawtv
config = Button 1 50 110 xclickme
config = Key q xawtv
config = Key ctrl-c mpg123
config = Key shift-Page_Up rxvt</pre>
<p>In BNF this looks like:</p>
 <pre>LINE    = &quot;config =&quot; &lt;KEY|BUTTON|XYKEY&gt; &lt;TARGET&gt; |
          &quot;config =&quot; &lt;KEY|BUTTON|XYKEY&gt; &quot;Focus&quot; &lt;TARGET&gt;
XYKEY   = &quot;xy_Key&quot; &lt;x_position&gt; &lt;y_position&gt; &lt;MOD&gt;&lt;KEYSPEC&gt;
KEY     = &quot;Key&quot; &lt;MOD&gt;&lt;KEYSPEC&gt;
MOD     = [&quot;shift-&quot;][&quot;numlock-&quot;][&quot;ctrl-&quot;][&quot;alt-&quot;][&quot;meta-&quot;]
          [&quot;numlock-&quot;][&quot;mod3-&quot;][&quot;mod4-&quot;][&quot;mod5-&quot;][&quot;altgr-&quot;][&quot;scrlock-&quot;]
KEYSPEC = Keyname | &quot;KeySym:&quot;KeySym | &quot;KeyCode:&quot;KeyCode
BUTTON  = &quot;Button&quot; &lt;1..5&gt; &lt;x_position&gt; &lt;y_position&gt;
TARGET  = Windowname | &quot;WindowID&quot; id | &quot;CurrentWindow&quot; | &quot;RootWindow&quot;</pre>
<p><i>Keyname:</i></p>
<p>is the key symbol that is declared in X windows. E.g. &quot;Up&quot; refers to the cursor arrow pointing up. &quot;KP_Add&quot; is the plus sign on the key pad. Just take a look at irxevent.keys (in the documentation directory) if you are not sure about a symbol's name.</p><p><i>KeySym:</i></p><p>number as returned by <a href="/docs/linux/man/3-xstringtokeysym/">XStringToKeysym</a>(3x).</p><p><i>KeyCode:</i></p><p>number as returned by <a href="/docs/linux/man/3-xkeysymtokeycode/">XKeysymToKeycode</a>(3x).</p><p><i>Windowname:</i></p><p>can be the first characters of the window name displayed by the window manager or the name that is displayed below the icon. Some programs use the name displayed by the window manager to show a lot of status information but don't change the icon name (like xawtv). Others append information to the window name (&quot;GQmpeg - kill_windooz.mp3&quot;). If neither window name nor icon name match the given Windowname information from <a href="/docs/linux/man/3-xclasshint/">XClassHint</a>(3x) will be checked.</p><p><i>CurrentWindow:</i></p><p>refers to the active window as returned by <a href="/docs/linux/man/3-xgetinputfocus/">XGetInputFocus</a>(3x). Most times this is the window with your mouse pointer in it.</p><p><i>RootWindow:</i></p><p>refers to the <i>root</i> window as returned by <a href="/docs/linux/man/3-rootwindow/">RootWindow</a>(3x). You may need this to send events to the window manager.</p><p><i>WindowID id:</i></p><p>refers to the window with window identifier <i>id</i>. <i>id</i> should be a decimal number. It is useful when irxevent can't find the desired window by other means.</p><p><i>Focus:</i></p><p>will send the specified event to the given window only if it currently has the input focus. This of course does not make much sense when combined with CurrentWindow.</p> <h2>TROUBLESHOOTING</h2>
<p>If you have problems finding the coordinates for a button click you can try xev -id &lt;window_id&gt;. The window_id can be found using xwininfo.</p>
<p>There are programs that do not accept any synthetic X-events by default because they can cause security problems. Currently xterm and xemacs are known to ignore events simulated by irxevent.</p>
<p>You can however make xterm accept external events by enabling &quot;Allow SendEvents&quot; in the &quot;Main Options&quot; (hold down the Ctrl button and press the left mouse button inside the xterm window). You can as well place this line into your .Xresources file to change this permanently:</p>

<p>XTerm.vt100.allowSendEvents: true</p>
<p>Yet another possibility is to start xterm like this:</p>

<p>xterm -xrm &quot;XTerm.vt100.allowSendEvents: true&quot;</p>
<p>xemacs will accept events if you set a built-in variable. The following was taken from the online help:</p>

<p>`x-allow-sendevents' is a built-in boolean variable.</p><p>Value: t</p>
<p>Documentation:</p>
<p>*Non-nil means to allow synthetic events. Nil means they are ignored.</p>
<p>Beware: allowing emacs to process SendEvents opens a big security hole.</p>
<p>In order to allow events you have to evaluate this lisp code (press Meta-x and enter the following expression):</p>
<p> <br/> (setq x-allow-sendevents t)</p>
<p>Placing this line into your .xemacs-options file should have the same result.</p> <p>If you have problems sending events please drop me an email.</p> <h2>AUTHOR</h2>
<p>Written by Heinrich Langos &lt;heinrich@mad.scientist.com&gt;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-xdotool/">xdotool</a>(1)</b></dt> 
<dd>invoked from <a href="/docs/linux/man/1-irexec/">irexec</a>(1), xdotool provides a more flexible alternative to irxevent.</dd>
</dl>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
