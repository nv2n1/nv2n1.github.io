---
title: "obex_test(1)"
name: "obex_test"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obex_test/"
description: "obex_test – interactive test application for the openobex library"
---

<p>obex_test – interactive test application for the openobex library</p> <h2>SYNOPSIS</h2>
<pre><code>obex_test [[-s port] | [-r port] | [-i] | [-b [address] [channel]] | [-u interface]]</code></pre><h2>DESCRIPTION</h2>
<p>obex_test is a test application for the openobex library. It uses an interactive mode but the access method is selcted with command line arguments.</p>
<p>This program is designed to be an example application for the openobex library.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>This is the default. It selects cable obex. The port argument is optional (default: /dev/ttyS0)</p>
<p><b>-r</b></p>
<p>Select cable obex for the Ericsson R320 mobile phone. The port argument is optional (default: /dev/ttyS0)</p>
<p><b>-i</b></p>
<p>Select obex over IrDA.</p>
<p><b>-b</b></p>
<p>Select obex over bluetooth. Both, address and channel are actually optional. Default channel is 4, default address is ANY.</p>
<p><b>-u</b></p>
<p>Select usb obex (CDC). If the interface argument is omitted, a list of available interface is written to stdout.</p> <h2>INTERACTIVE MODE: COMMANDS</h2>
<p><b>c</b></p>
<p>connect to the remote side (client mode)</p>
<p><b>d</b></p>
<p>disconnect from the remote side</p>
<p><b>g</b></p>
<p>issue a GET request</p>
<p><b>p</b></p>
<p>issue a PUT request</p>
<p><b>q</b></p>
<p>quit the program</p>
<p><b>s</b></p>
<p>go into server mode</p>
<p><b>t</b></p>
<p>change the path on the remote side</p>
<p><b>x</b></p>
<p>issue a PUSH request</p> <h2>AUTHOR</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>initial version of manpage</p>
