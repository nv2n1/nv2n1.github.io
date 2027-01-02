---
title: "subtle(1)"
name: "subtle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subtle/"
description: "subtle – a grid-based manual tiling window manager"
---

<p><b>subtle</b> - a grid-based manual tiling window manager</p> <h2>SYNOPSIS</h2>
<pre><code>subtle OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p><b>subtle</b> is a <b>manual</b> tiling window manager with a rather uncommon approach of tiling: Instead of relying on predefined layouts, subtle divides the screen into a grid with customizeable slots (called gravities). For better understanding, the default config uses a 3x3 grid and maps each gravity to one key of the numpad. With those keys, windows can be moved directly to the desired gravity - the same can be done with tagging rules in the config.</p>
<p>Another unique concept is the <b>strict</b> tagging: Unlike other tiling window managers, subtle doesn´t allow <b>weak</b> tagging and always maps windows to virtual desktops (called views) with matching tags, <b>regardless</b> of the current active view.</p> <h2>OPTIONS</h2>
<ul> <li><b>-c</b>, <b>--config</b>=CONFIG <br/> Load config</li> <li><b>-d</b>, <b>--display</b>=DISPLAY <br/> Connect to DISPLAY</li> <li><b>-h</b>, <b>--help</b> <br/> Show this help and exit</li> <li><b>-k</b>, <b>--check</b> <br/> Check config syntax</li> <li><b>-n</b>, <b>--no-randr</b> <br/> Disable RandR extension (required for Twinview)</li> <li><b>-r</b>, <b>--replace</b> <br/> Replace current window manager</li> <li><b>-s</b>, <b>--sublets</b>=DIR <br/> Load sublets from DIR</li> <li><b>-v</b>, <b>--version</b> <br/> Show version info and exit</li> <li><b>-l</b>, <b>--level</b>=LEVEL[,LEVEL] Set logging levels</li> <li><b>-D</b>, <b>--debug</b> <br/> Print debugging messages</li>
</ul>
<dl> 
 

</dl> <h2>LOGLEVELS</h2>
<p><b>subtle</b> uses a loglevel system to distinguish between messages and to be able to turn certain messages off. The level can be set with the -l or --level= options, multiple values are comma separated without any whitespace.</p>
<ul> <li><b>subtle -l ruby,subtlext</b></li> <li><b>subtle --level=ruby,subtlext</b></li>
</ul>
<dl> 
 

</dl>
<p>Default levels:</p>
<ul> <li><b>warnings</b> Warning messages</li> <li><b>sublet</b> Sublet warnings</li> <li><b>error</b> Error messages</li> <li><b>deprecated</b> Deprecation warnings</li>
</ul>
<dl> 
 

</dl>
<p>Debugging levels:</p>
<ul> <li><b>events</b> Information about handled events</li> <li><b>ruby</b> Ruby debugging messages</li> <li><b>xerror</b> X11 error messages</li> <li><b>subtlext</b> Debugging messages of subtlext</li> <li><b>subtle</b> Subsystem messages of subtle</li> <li><b>debug</b> General debugging messages</li>
</ul>
<dl> 
 

</dl> <h2>GETTING STARTED</h2>
<p>To get started with subtle just follow the install instructions, have a look in the <b>INSTALL</b> file in the tarball or check if there is a package for your distribution. If no package is available and you want to supply one you are welcome.</p>
<p>Next step after installing is configuring. <b>subtle</b> follows the <b>XDG</b> specifications, therefore can the default system config be found in <i>$XDG_CONFIG_DIRS/subtle</i> or in <i>/etc/xdg/subtle</i>. If you prefer a user based config just copy the system config to <i>$XDG_CONFIG_HOME/subtle</i> or to <i>$HOME/.config/subtle</i>.</p>
<p>If you update the config please check it with <b>subtle -k</b> first before starting subtle.</p>
<p>Inside of <b>subtle</b> just press <b>Win+Return</b> to launch a xterm which usually starts at center gravity. Once you have a client you can play with gravites to get used to the system. It´s really easy and straight forward, just try the various combinations of <b>Win+Numpad</b> number.</p> <h2>BUGS</h2>
<p>Report bugs at http://subforge.org/projects/subtle/issues <br/> Homepage: http://subtle.subforge.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Christoph Kappel <i>unexist@subforge.org</i></p> <h2>SEE ALSO</h2>
<p>subtle(1), subtler(1), subtlext(1), sur(1), surserver(1)</p>
