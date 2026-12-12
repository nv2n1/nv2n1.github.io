---

title: "gatttool(1)"
name: "gatttool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gatttool/"
description: "gatttool – tool for Bluetooth Low Energy device"
---

<p> gatttool &#8211; tool for Bluetooth Low Energy device </p>
<h2>SYNOPSIS</h2>
<p> <code>gatttool</code></p>
<h2>DESCRIPTION</h2>
<p> <code>gatttool</code> is tool that can be used to manipulate these attributes with a Bluetooth Low Energy device.</p>
<h2>USAGE</h2>
<p>&nbsp;&nbsp;gatttool&nbsp;[OPTION&#8230;] </p>
<p> Help Options:<br/>
&nbsp;&nbsp;<code>-h</code>,&nbsp;<code>--help</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help options<br/>
&nbsp;&nbsp;<code>-h</code>,&nbsp;<code>--help</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show help options<br/>
&nbsp;&nbsp;<code>--help-all</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show all help options<br/>
&nbsp;&nbsp;<code>--help-gatt</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show all GATT commands<br/>
&nbsp;&nbsp;<code>--help-params</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show all Primary Services/Characteristics arguments<br/>
&nbsp;&nbsp;<code>--help-char-read-write</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show all Characteristics Value/Descriptor Read/Write arguments </p>
<p> Application Options:<br/>
&nbsp;&nbsp;<code>--i</code>,&nbsp;<code>&#8212;adapter=hciX</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify local adapter interface<br/>
&nbsp;&nbsp;<code>--b</code>,&nbsp;<code>&#8212;device=MAC</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify remote Bluetooth address<br/>
&nbsp;&nbsp;<code>--t</code>,&nbsp;<code>&#8212;addr-type=[public | random]</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set LE address type. Default: public<br/>
&nbsp;&nbsp;<code>--m</code>,&nbsp;<code>&#8212;mtu=MTU</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify the MTU size<br/>
&nbsp;&nbsp;<code>--p</code>,&nbsp;<code>&#8212;psm=PSM</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify the PSM for GATT/ATT over BR/EDR<br/>
&nbsp;&nbsp;<code>--l</code>,&nbsp;<code>&#8212;sec-level=[low | medium | high]</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set security level. Default: low<br/>
&nbsp;&nbsp;<code>--I</code>,&nbsp;<code>&#8212;interactive</code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use interactive mode </p>
<h2>AUTHOR</h2>
<p> This manual page was written by Nobuhiro Iwamatsu &lt;iwamatsu [at] debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). </p>
