---

title: "gatttool(1)"
name: "gatttool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gatttool/"
description: "gatttool – tool for Bluetooth Low Energy device"
---

<p>gatttool – tool for Bluetooth Low Energy device</p> <h2>SYNOPSIS</h2>
<pre><code>gatttool</code></pre><h2>DESCRIPTION</h2>
<p><b>gatttool</b> is tool that can be used to manipulate these attributes with a Bluetooth Low Energy device.</p> <h2>USAGE</h2><p> gatttool [OPTION...]</p>
<p>Help Options: <br/> <b>-h</b>, <b>--help</b> Show help options <br/> <b>-h</b>, <b>--help</b> Show help options <br/> <b>--help-all</b> Show all help options <br/> <b>--help-gatt</b> Show all GATT commands <br/> <b>--help-params</b> Show all Primary Services/Characteristics arguments <br/> <b>--help-char-read-write</b> Show all Characteristics Value/Descriptor Read/Write arguments</p>
<p>Application Options: <br/> <b>--i</b>, <b>---adapter=hciX</b> Specify local adapter interface <br/> <b>--b</b>, <b>---device=MAC</b> Specify remote Bluetooth address <br/> <b>--t</b>, <b>---addr-type=[public | random]</b> Set LE address type. Default: public <br/> <b>--m</b>, <b>---mtu=MTU</b> Specify the MTU size <br/> <b>--p</b>, <b>---psm=PSM</b> Specify the PSM for GATT/ATT over BR/EDR <br/> <b>--l</b>, <b>---sec-level=[low | medium | high]</b> Set security level. Default: low <br/> <b>--I</b>, <b>---interactive</b> Use interactive mode</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Nobuhiro Iwamatsu &lt;iwamatsu@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
