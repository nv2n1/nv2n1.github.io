---
title: "update_wdm_wmlist(8)"
name: "update_wdm_wmlist"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update_wdm_wmlist/"
description: "update_wdm_wmlist – updates the window manager list for wdm"
---

<p>update_wdm_wmlist – updates the window manager list for wdm</p> <h2>SYNOPSIS</h2>
<pre><code>update_wdm_wmlist [ window managers ]</code></pre><h2>DESCRIPTION</h2>
<p><b>update_wdm_wmlist</b> uses <b>update-alternatives</b> to see which window-managers are available and updates the DisplayManager*wdmWm resource in the wdm configuration file (<i>/etc/X11/wdm/wdm-config</i>)</p>
<p>You can pass a list of window managers as arguments.</p> <h2>SEE ALSO</h2>
<p><b>wdm</b>(1x)</p> <h2>AUTHOR</h2>
<p>The script and this manpage were written by Marcelo Magallon <a href="mailto:mmagallo@debian.org">&lt;mmagallo@debian.org&gt;</a> and later rewritten to use update-alternatives by Wichert Akkerman <a href="mailto:wakkerma@debian.org">&lt;wakkerma@debian.org&gt;.</a> wdm was written by Gene Czarcinski <a href="mailto:genec@mindspring.com">&lt;genec@mindspring.com&gt;</a>.</p>
