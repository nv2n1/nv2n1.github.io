---
title: "i3-dmenu-desktop(1)"
name: "i3-dmenu-desktop"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-dmenu-desktop/"
description: "i3-dmenu-desktop is a script which extracts the (localized) name from application .desktop files, offers the user a choice via dmenu(1) and then starts the chosen application..."
---

<pre>    i3-dmenu-desktop - run .desktop files with dmenu
</pre> <h2>SYNOPSIS</h2>
<pre><code>    i3-dmenu-desktop [--dmenu='dmenu -i'] [--entry-type=name] [--show-duplicates]</code></pre><h2>DESCRIPTION</h2>
<p>i3-dmenu-desktop is a script which extracts the (localized) name from application .desktop files, offers the user a choice via <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1) and then starts the chosen application via i3 (for startup notification support). The advantage of using .desktop files instead of <b>dmenu_run</b>(1) is that dmenu_run offers <b>all</b> binaries in your $PATH, including non-interactive utilities like &quot;sed&quot;. Also, .desktop files contain a proper name, information about whether the application runs in a terminal and whether it supports startup notifications.</p>
<p>The .desktop files are searched in $XDG_DATA_HOME/applications (by default $HOME/.local/share/applications) and in the &quot;applications&quot; subdirectory of each entry of $XDG_DATA_DIRS (by default /usr/local/share/:/usr/share/).</p>
<p>Files with the same name in $XDG_DATA_HOME/applications take precedence over files in $XDG_DATA_DIRS, so that you can overwrite parts of the system-wide .desktop files by copying them to your local directory and making changes.</p>
<p>i3-dmenu-desktop displays the &quot;Name&quot; value in the localized version depending on LC_MESSAGES as specified in the Desktop Entry Specification.</p>
<p>You can pass a filename or URL (%f/%F and %u/%U field codes in the .desktop file respectively) by appending it to the name of the application. E.g., if you want to launch &quot;GNU Emacs 24&quot; with the patch /tmp/foobar.txt, you would type &quot;emacs&quot;, press TAB, type &quot; /tmp/foobar.txt&quot; and press ENTER.</p>
<p>.desktop files with Terminal=true are started using <b>i3-sensible-terminal</b>(1).</p>
<p>.desktop files with NoDisplay=true or Hidden=true are skipped.</p>
<p>UTF-8 is supported, of course, but dmenu does not support displaying all glyphs. E.g., xfce4-terminal.desktop's Name[fi]=Pääte will be displayed just fine, but not its Name[ru]=Терминал.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dmenu=command</b></dt> 
<dd>Execute command instead of 'dmenu -i'. This option can be used to pass custom parameters to dmenu, or to make i3-dmenu-desktop start a custom (patched?) version of dmenu.</dd> 
<dt><b>--entry-type=type</b></dt> 
<dd>Display the (localized) &quot;Name&quot; (type = name), the command (type = command) or the (*.desktop) filename (type = filename) in dmenu. This option can be specified multiple times. Duplicates will be removed, see '--show-duplicates'. <p>Examples are &quot;GNU Image Manipulation Program&quot; (type = name), &quot;gimp&quot; (type = command), and &quot;libreoffice-writer&quot; (type = filename).</p> </dd> 
<dt><b>--show-duplicates</b></dt> 
<dd>Show duplicates if '--entry-type' is specified multiple times.</dd>
</dl> <h2>VERSION</h2>
<p>Version 1.5</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at i3wm.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Michael Stapelberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the BSD license.</p>
