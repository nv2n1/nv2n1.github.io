---

title: "ibus-setup(1)"
name: "ibus-setup"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibus-setup/"
description: "ibus-setup – configuration program for ibus"
---

<p><b>ibus-setup</b> - configuration program for ibus</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibus-setup</code></pre><h2>DESCRIPTION</h2>
<p>IBus is an Intelligent Input Bus. It is a new input framework for Linux OS. It provides full featured and user friendly input method user interface. It also may help developers to develop input method easily.</p>

<p><b>ibus-setup</b> is the configuration program for IBus.</p>

<p>Homepage: https://github.com/ibus/ibus/wiki</p>
 <h2>ADVANCED</h2>
<dl> 
<dt><b>Use system keyboard layout</b></dt> 
<dd>If this option is enabled, use your system keymap instead and IBus does not change it with any input method engines. The system keymap is decided by your desktop session. IBus calls <b>setxkbmap (1)</b> command internally to set the selected keymap and override the system keymap if this options is disabled. You can check the current keymap with <b>setxkbmap -query</b> command.</dd> 
<dt><b>Share the same input method among all applications</b></dt> 
<dd>If this option is disabled, You can choose an input metod engine by input context.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/ibus/ibus/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ibus/">ibus</a></b>(1)</p>
