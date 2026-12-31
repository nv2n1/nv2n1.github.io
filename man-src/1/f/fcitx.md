---

title: "fcitx(1)"
name: "fcitx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcitx/"
description: "fcitx – Free Chinese Input Toy of X - a Chinese IME for XIM"
---

<p>fcitx – Free Chinese Input Toy of X - a Chinese IME for XIM</p> <h2>SYNOPSIS</h2>
<pre><code>fcitx [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fcitx</b> command.</p>
<p><b>fcitx</b> is a Chinese IME for XIM intentionally designed not to depend on any Desktop Environment. It includes Pinyin and Table for input by default, but it can also support other Input Method.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>replace existing fcitx</dd> 
<dt><b>-d</b></dt> 
<dd>run as daemon(default)</dd> 
<dt><b>-D</b></dt> 
<dd>don't run as daemon</dd> 
<dt><b>-s</b>[<i>sleep time</i>]</dt> 
<dd>override delay start time in config file, 0 for immediate start</dd> 
<dt><b>-u, --ui</b>[<i>ui name</i>]</dt> 
<dd>force to use specified user interface</dd> 
<dt><b>--enable</b>[<i>addon A,addon B</i>]</dt> 
<dd>specify a comma separated list for addon that will override the enable option</dd> 
<dt><b>--disable</b>[<i>addon A,addon B</i>]</dt> 
<dd>specify a comma separated list for addon that will explicitly disabled, priority is higher than --enable</dd> 
<dt><b>-v</b></dt> 
<dd>display the version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>display help and exit</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XMODIFIERS</b></dt> 
<dd>If $<b>XMODIFIERS</b> is set, fcitx will run with the name that specified in $<b>XMODIFIERS</b> , otherwise it will run with im name fcitx.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please see the homepage at <b>https://fcitx-im.org/</b></p>
