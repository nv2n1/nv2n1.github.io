---
title: "pkcs11-register(1)"
name: "pkcs11-register"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs11-register/"
description: "pkcs11-register – Simple tool to install PKCS#11 modules to known applications."
---

<p>pkcs11-register – Simple tool to install PKCS#11 modules to known applications.</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs11-register [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcs11-register</b> utility can be used from the command line to register PKCS#11 modules to various applications</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print the OpenSC package release version.</p>
<p><b>--module</b> <i>filename</i>, <b>-m</b> <i>filename</i></p>
<p>Path to the PKCS#11 module to load. The default is OpenSC PKCS#11 module.</p>
<p><b>--skip-chrome</b></p>
<p>Don't install module for Chrome browser. By default, the tool attempts to install the module for Chrome browser.</p>
<p><b>--skip-firefox</b></p>
<p>Don't install module for Firefox browser. By default, the tool attempts to install the module for Firefox browser.</p>
<p><b>--skip-thunderbird</b></p>
<p>Don't install module for Thunderbird mail client. By default, the tool attempts to install the module for Thunderbird mail client.</p>
<p><b>--skip-seamonkey</b></p>
<p>Don't install module for Seamonkey. By default, the tool attempts to install the module Seamonkey.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkcs11-tool/">pkcs11-tool</a></b>(1) <b>opensc.conf</b>(5)</p> <h2>AUTHORS</h2>
<p><b>pkcs11-register</b> was written by Frank Morgner &lt;frankmorgner@gmail.com&gt;.</p>
