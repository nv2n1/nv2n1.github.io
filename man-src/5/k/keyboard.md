---
title: "keyboard(5)"
name: "keyboard"
section: "5"
letter: "k"
url: "/docs/linux/man/5-keyboard/"
description: "keyboard – keyboard configuration file"
---

<p>keyboard – keyboard configuration file</p> <h2>DESCRIPTION</h2>
<p>The <b>keyboard</b> file describes the properties of the keyboard. It is read by <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1) in order to configure the keyboard on the console. In Debian systems the default keyboard layout is described in <i>/etc/default/keyboard</i> and it is shared between X and the console.</p>
<p>The specification of the keyboard layout in the <b>keyboard</b> file is based on the <small>XKB</small> options XkbModel, XkbLayout, XkbVariant and XkbOptions. Unfortunately, there is little documentation how to use them. Description of all possible values for these options can be found in the file <i>base.lst</i>.</p>
<p>You might want to read “The XKB Configuration Guide” by Kamil Toman and Ivan U. Pascal:</p>
<dl> 
 
<dd>http://www.xfree86.org/current/XKB-Config.html</dd>
</dl>
<p>Other possible readings are:</p>
<dl> 
 
<dd>https://wiki.archlinux.org/index.php/X_KeyBoard_extension <br/> http://pascal.tsu.ru/en/xkb/ <br/> http://www.charvolant.org/~doug/xkb/</dd>
</dl>
<p>The complete XKB-specification can be found on</p>
<dl> 
 
<dd>http://xfree86.org/current/XKBproto.pdf</dd>
</dl>
<p>The file <b>keyboard</b> consists of variable settings in <small>POSIX</small> format:</p>
<dl> 
 
<dd><i>VARIABLE</i>=<i>VALUE</i></dd>
</dl>
<p>Only one assignment is allowed per line. Comments (starting with '#') are also allowed.</p>
 <h2>OPTIONS</h2>
<p>The following variables can be set.</p>

<dl> 
<dt><b>XKBMODEL</b></dt> 
<dd>Specifies the <small>XKB</small> keyboard model name. Default: <b>pc105</b> on most platforms.  </dd> 
<dt><b>XKBLAYOUT</b></dt> 
<dd>Specifies the <small>XKB</small> keyboard layout name. This is usually the country or language type of the keyboard. Default: <b>us</b> on most platforms  </dd> 
<dt><b>XKBVARIANT</b></dt> 
<dd>Specifies the <small>XKB</small> keyboard variant components. These can be used to further specify the keyboard layout details. Default: not set.  </dd> 
<dt><b>XKBOPTIONS</b></dt> 
<dd>Specifies the <small>XKB</small> keyboard option components. Options usually relate to the behavior of the special keys <small>(&lt;Shift&gt;, &lt;Control&gt;, &lt;Alt&gt;, &lt;CapsLock&gt;, etc.)</small> Default: not set.  </dd> 
<dt><b>BACKSPACE</b></dt> 
<dd>Determines the behavior of <small>&lt;BackSpace&gt;</small> and <small>&lt;Delete&gt;</small> keys on the console. Allowed values: <b>bs</b>,<b> del </b>and<b> guess</b>. In most cases you can specify <b>guess</b> here, in which case the current terminal settings and the kernel of your operating system will be used to determine the correct value. Value <b>bs</b> specifies VT100-conformant behavior: <small>&lt;BackSpace&gt;</small> will generate <b>^H</b> <small>(ASCII BS)</small> and <small>&lt;Delete&gt;</small> will generate <b>^?</b> <small>(ASCII DEL).</small> Value <b>del</b> specifies VT220-conformant behavior: <small>&lt;BackSpace&gt;</small> will generate <b>^?</b> <small>(ASCII DEL)</small> and <small>&lt;Delete&gt;</small> will generate a special function sequence.  </dd> 
<dt><b>KMAP</b></dt> 
<dd>Usually this variable will be unset but if you don't want to use a <small>XKB</small> layout on the console, you can specify an alternative keymap here. Specify a file that is suitable as input for <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) on Linux or for <b>kbdcontrol</b>(1) on FreeBSD.  </dd>
</dl> <h2>FILES</h2>
<p>The standard location of the <b>keyboard</b> file is <i>/etc/default/keyboard</i>. Description of all available keyboard models, layouts, variants and options is available in <i>/usr/share/X11/xkb/rules/base.lst</i>. In most cases, in <i>/usr/share/keymaps/</i> or <i>/usr/share/syscons/keymaps/</i> you will find several keymaps that can be used with the variable <b>KMAP</b>.</p>
 <h2>NOTES</h2>
<p>In Debian systems, changes in <i>/etc/default/keyboard</i> do not become immediately visible to X. You should either reboot the system, or use <br/>
</p>
<pre>udevadm trigger --subsystem-match=input --action=change
</pre><p>In order to activate the changes on the console, run <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1)<b>.</b></p>
 <h2>BUGS</h2>
<p>When a triple-layout is used on the console, i.e. a layout with three <small>XKB</small> groups, then the group toggling happens in the following way: Group1 -&gt; Group2 -&gt; Group1 -&gt; Group3.</p>
<p>On FreeBSD triple- and quadruple-layouts are not supported on the console (only the first and the second layout are taken into account).</p>
<p>The option <b>grp:shifts_toggle</b> is not supported on the console.</p>
 <h2>EXAMPLES</h2>
<p>The following configuration will give you the standard <small>US QWERTY</small> layout (<b>us</b>). The key <small>&lt;Menu&gt;</small> will act as a compose key (<b>compose:menu</b>) and <small>&lt;CapsLock&gt;</small> will act as third control key (<b>ctrl:nocaps</b>). <br/>
</p>
<pre>XKBLAYOUT=us
XKBVARIANT=
XKBOPTIONS=compose:menu,ctrl:nocaps
</pre><p>In the following configuration the right <small>&lt;Alt&gt;</small> key (<b>grp:toggle</b>) will toggle between <small>US QWERTY</small> layout (<b>us</b>) and Greek (<b>gr</b>) layout. The option <b>grp_led:scroll</b> is ignored on the console but in X in means to use the ScrollLock keyboard led as indicator for the current layout (US or Greek). <br/>
</p>
<pre>XKBLAYOUT=us,gr
XKBVARIANT=
XKBOPTIONS=grp:toggle,grp_led:scroll
</pre><p>In the following configuration the <small>&lt;Control&gt;+&lt;Shift&gt;</small> key combination will toggle (<b>grp:ctrl_shift_toggle</b>) between French keyboard (<b>fr</b>) without dead keys (<b>nodeadkeys</b>) and British (<b>gb</b>) “Dvorak” (<b>dvorak</b>) keyboard. The right <small>&lt;Win&gt;</small> key will be a compose-key (<b>compose:rwin</b>) and the right <small>&lt;Alt&gt;</small> key will function as AltGr (<b>lv3:lalt_switch</b>). <br/>
</p>
<pre>XKBLAYOUT=fr,gb
XKBVARIANT=nodeadkeys,dvorak
XKBOPTIONS=grp:ctrl_shift_toggle,compose:rwin,lv3:ralt_switch
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1), <b><a href="/docs/linux/man/1-ckbcomp/">ckbcomp</a></b>(1), <b><a href="/docs/linux/man/5-console-setup/">console-setup</a></b>(5), <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b>kbdcontrol</b>(1)</p>
