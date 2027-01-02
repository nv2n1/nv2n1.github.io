---
title: "atemswitch(1)"
name: "atemswitch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atemswitch/"
description: "atemswitch – CLI client for the OpenSwitcher proxy HTTP api"
---

<p>atemswitch – CLI client for the OpenSwitcher proxy HTTP api</p> <h2>SYNOPSIS</h2>
<pre><code>atemswitch [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The atemswitch utility provides a convenient way to use the OpenSwitcher Proxy http api module to trigger switches from your own scripts. This only implements the CUT and AUTO functionality to have minimal easy to use command line interface.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help message and quit</p>
<p><b>-s URI, --proxy URI</b></p>
<p>HTTP uri to the root of the openswitcher proxy http API, required</p>
<p><b>-t INPUT, --to-source INPUT</b></p>
<p>Input number or name of the source to switch to, required</p>
<p><b>-u USERNAME, --username USERNAME</b></p>
<p>Authentication username for the proxy http api</p>
<p><b>-p PASSWORD, --password PASSWORD</b></p>
<p>Authentication password for the proxy http api</p>
<p><b>-a, --auto</b></p>
<p>Do an AUTO transition instead of a CUT transition</p>
<p><b>-i INDEX, --index INDEX</b></p>
<p>Use a different M/E index, the M/E units are zero-indexed and this utility defaults to the first M/E</p> <h2>AUTHOR</h2>
<p>Written by Martijn Braam</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Martijn Braam and the OpenSwitcher contributors GPL version 3 only. &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
