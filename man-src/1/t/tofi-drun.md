---
title: "tofi-drun(1)"
name: "tofi-drun"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tofi-drun/"
description: "tofi – Tiny dynamic menu for Wayland, inspired by rofi(1) and dmenu(1)."
---

<p>tofi – Tiny dynamic menu for Wayland, inspired by <b>rofi</b>(1) and <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1).</p> <h2>SYNOPSIS</h2>
<p>tofi [options...]</p><p>tofi-run [options...]</p><p>tofi-drun [options...]</p><h2>DESCRIPTION</h2>
<p><b>tofi</b> is a tiny dynamic menu for Wayland compositors supporting the layer-shell protocol. It reads newline-separated items from stdin, and displays a graphical selection menu. When a selection is made, it is printed to stdout.</p>
<p>When invoked via the name <b>tofi-run</b>, <b>tofi</b> will not accept items on stdin, instead presenting a list of executables in the user's $PATH.</p>
<p>When invoked via the name <b>tofi-drun</b>, <b>tofi</b> will not accept items on stdin, and will generate a list of applications from desktop files as described in the Desktop Entry Specification.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Print help and exit.</p>
<p><b>-c, --config</b> &lt;path&gt;</p>
<p>Specify path to custom config file.</p>
<p>All config file options described in <b>tofi</b>(5) are also accepted, in the form <b>--key=value</b>.</p> <h2>KEYS</h2>
<p>&lt;Up&gt; | &lt;Left&gt; | &lt;Ctrl&gt;-k | &lt;Ctrl&gt;-p</p>
<p>Move the selection back one entry.</p>
<p>&lt;Down&gt; | &lt;Right&gt; | &lt;Ctrl&gt;-j | &lt;Ctrl&gt;-n | &lt;Tab&gt;</p>
<p>Move the selection forward one entry.</p>
<p>&lt;Page Up&gt;</p>
<p>Move the selection back one page.</p>
<p>&lt;Page Down&gt;</p>
<p>Move the selection forward one page.</p>
<p>&lt;Ctrl&gt;-u</p>
<p>Delete line.</p>
<p>&lt;Ctrl&gt;-w | &lt;Ctrl&gt;-&lt;Backspace&gt;</p>
<p>Delete word.</p>
<p>&lt;Enter&gt;</p>
<p>Confirm the current selection and quit.</p>
<p>&lt;Escape&gt;</p>
<p>Quit without making a selection.</p> <h2>FILES</h2>
<p><i>/etc/xdg/tofi/config</i></p>
<p>Example configuration file.</p>
<p><i>$XDG_CONFIG_HOME/tofi/config</i></p>
<p>The default configuration file location.</p>
<p><i>$XDG_CACHE_HOME/tofi-compgen</i></p>
<p>Cached list of executables under $PATH, regenerated as necessary.</p>
<p><i>$XDG_CACHE_HOME/tofi-drun</i></p>
<p>Cached list of desktop applications, regenerated as necessary.</p>
<p><i>$XDG_STATE_HOME/tofi-history</i></p>
<p>Numeric count of commands selected in <b>tofi-run</b>, to enable sorting results by run count.</p>
<p><i>$XDG_STATE_HOME/tofi-drun-history</i></p>
<p>Numeric count of commands selected in <b>tofi-drun</b>, to enable sorting results by run count.</p> <h2>AUTHORS</h2>
<p>Philip Jones &lt;philj56@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>tofi</b>(5), <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1) <b>rofi</b>(1)</p>
