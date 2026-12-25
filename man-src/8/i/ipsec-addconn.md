---
title: "ipsec-addconn(8)"
name: "ipsec-addconn"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-addconn/"
description: "ipsec-addconn – load a given policy into the pluto IKE daemon"
---

<p>ipsec-addconn – load a given policy into the pluto IKE daemon</p> <h2>SYNOPSIS</h2>
<p>ipsec addconn [--configsetup] [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--verbose] [--noexport] [--warningsfatal]</p><p>ipsec addconn --liststack [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--verbose] [--noexport] [--warningsfatal]</p><p>ipsec addconn --checkconfig [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--verbose] [--warningsfatal]</p><p>ipsec addconn --autoall [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--verbose] [--warningsfatal]</p><p>ipsec addconn [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--verbose] [--warningsfatal] connection [connection ...]</p><p>ipsec addconn [--config /etc/ipsec.conf] [--ctlsocket /run/pluto/pluto.ctl] [--listadd] [--listall] [--listignore] [--listroute] [--liststart] [--verbose] [--warningsfatal]</p><p>ipsec addconn --help</p><h2>DESCRIPTION</h2>
<p><b>ipsec addconn</b> takes a config file (or stdin) containing the format of ipsec.conf, or the format of individual &quot;conn&quot; sections, and uses that information to load named or all connections defined in that configuration file into the running libreswan pluto IKE daemon. If no configuration file is specified, the default configuration file is used. If no pluto socket is specified, the default socket location will be used.</p>
<p>When <b>--autoall</b> is specified, all connections that include the <b>auto=</b> configuration option are processed as follows:</p>
<p><b>auto=add</b>, <b>auto=keep</b></p>
<p>the <i>connection</i> is loaded</p>
<p><b>auto=route</b>, <b>auto=ondemand</b></p>
<p>the <i>connection</i> is loaded and routed</p>
<p><b>auto=up</b>, <b>auto=start</b></p>
<p>the <i>connection</i> is loaded, routed, marked as needing to stay up, and initiated</p>
<p>If the <i>connection</i> is already loaded then it is first removed.</p>
<p>When one or more <i>connections</i> are specified, those connections are loaded. Any <b>auto=</b> in the configuration is ignored.</p>
<p>When <b>--configsetup</b> is specified, the configuration file is parsed for the <i>config setup</i> section and printed to the terminal usable as a shell script. These are prefaced with <i>export </i> unless <b>--noexport</b> is specified.</p>
<p>When <b>--checkconfig</b> is specified, the configuration file is parsed and all sections are checked for correct syntax. If an error is found, information about it is printed to the terminal.</p>
<p>When <b>--listroute</b> or <b>--liststart</b> is specified, no connections are added or replaced, only shown. This command can be used to verify which connections the addcon command would act upon, without actually performing any action.</p> <h2>HISTORY</h2>
<p>Man page written for the Libreswan project &lt;<b>https://libreswan.org/</b>&gt; by Paul Wouters</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
