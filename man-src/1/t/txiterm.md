---
title: "txiterm(1)"
name: "txiterm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txiterm/"
description: "txiterm – X terminal emulator for Thai (TIS-620) environments"
---

<p>txiterm – X terminal emulator for Thai (TIS-620) environments</p> <h2>SYNOPSIS</h2>
<pre><code>txiterm [xiterm+thai-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>txiterm</b> is a wrapper around the <b>xiterm+thai(1)</b> program that invokes the latter program with proper Thai environment and font setup.</p>
<p>All arguments to <b>txiterm</b> are passed as-is to xiterm+thai with additional preset -fn option, so that you do not need to set it again.</p>
<p>See the xiterm+thai manual page for more information on <i>xiterm+thai-options</i>.</p>
<p><b>Note: txiterm</b> needs <b>nectec18</b> - Thai TIS-620 X font from the <b>xfonts-thai-nectec</b> package to allow the program to render Thai TIS-620 text properly in the terminal.</p> <h2>SEE ALSO</h2>
<p><b>xiterm+thai(1)</b></p> <h2>AUTHOR</h2>
<p>txiterm was written by Chanop Silpa-Anan &lt;chanop@debian.org&gt;.</p>
<p>This manual page was written by Neutron Soutmun &lt;neo.neutron@gmail.com&gt;, for the Debian project (but may be used by others).</p>
