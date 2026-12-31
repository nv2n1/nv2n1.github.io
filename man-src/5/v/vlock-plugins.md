---
title: "vlock-plugins(5)"
name: "vlock-plugins"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vlock-plugins/"
description: "vlock-plugins – plugin support for vlock"
---

<p>vlock-plugins – plugin support for vlock</p> <h2>DESCRIPTION</h2>
<p>If <a href="/docs/linux/man/8-vlock-main/">vlock-main</a>(8) is compiled with plugin support its default features are very limited: it can only lock the current session and ask for authenticiaton. However it is possible to extend this functions through plugins. These plugins are loaded when vlock-main starts and can provide hooks that are called at certain points during the lifetime of the vlock-main process.</p> <h2>DEFAULT PLUGINS</h2>
<p>The following plugins are provided when installing vlock with default options:</p>
<p><b>all</b></p>
<dl> 
 
<dd>This plugin locks all sessions by disabling console switching. It is also loaded when giving the <b>-a,--all</b> option to <a href="/docs/linux/man/1-vlock/">vlock</a>(1).  </dd>
</dl>
<p><b>nosysrq</b></p>
<dl> 
 
<dd>Linux only. This plugin disables the Linux SysRQ mechanism before the console switching is locked by the &quot;all&quot; plugin. It is also loaded when giving the <b>-s,--disable-sysrq</b> option to <a href="/docs/linux/man/1-vlock/">vlock</a>(1).</dd>
</dl> <h2>ADDITIONAL PLUGINS</h2>
<p>The following plugins are only available if explicitly selected at build time:</p>
<p><b>caca</b></p>
<dl> 
 
<dd>This plugin runs a random libcaca screensaver when the screen is locked.</dd>
</dl> <h2>WRITING PLUGINS</h2>
<p>For information about writing plugins see the PLUGINS file in the vlock source distribution.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vlock/">vlock</a></b>(1), <b><a href="/docs/linux/man/8-vlock-main/">vlock-main</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Frank Benkstein &lt;frank-vlock@benkstein.net&gt;</p>
