---
title: "ipv6pref(1)"
name: "ipv6pref"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipv6pref/"
description: "ipv6pref – set IPv6 address selection preference"
---

<p>ipv6pref -- set IPv6 address selection preference</p> <h2>SYNOPSIS</h2>
<p>ipv6pref [-p | -t] &lt;cmd&gt;</p><p>v6pub &lt;cmd&gt;</p><p>v6tmp &lt;cmd&gt;</p><h2>DESCRIPTION</h2>
<p>This program is a wrapper script that preloads the ipv6pref library, allowing the user to select its preference for the IPv6 address selection. It is usually called using the symlinks <b>v6pub</b> or <b>v6tmp</b> that advice the supplied command to use either the public IPv6 address for outgoing connections or the temporary address assigned when using the IPv6 Privacy Extensions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Instruct the called program to use the public IPv6 address for outgoing connections. This is the default if the wrapper is called by the name <b>v6pub</b>.</dd> 
<dt><b>-t</b></dt> 
<dd>Instruct the called program to use the temporary, randomly generated IPv6 addresses for outgoing connections. This is the default if the wrapper is called by the name <b>v6tmp</b>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stefan Tomanek &lt;stefan.tomanek@wertarbyte.de&gt;</p>
