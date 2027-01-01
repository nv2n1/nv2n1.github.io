---
title: "connman-vpn(8)"
name: "connman-vpn"
section: "8"
letter: "c"
url: "/docs/linux/man/8-connman-vpn/"
description: "ConnMan-VPN – VPN management daemon"
---

<p>ConnMan-VPN – VPN management daemon</p> <h2>SYNOPSIS</h2>
<p>connman-vpnd [--version|--help]</p><p>connman-vpnd [-c file] [-d [file[,...]]] [-p plugin[,...]] [-P plugin[,...]] [-n]</p><h2>DESCRIPTION</h2>
<p>The <i>ConnMan-VPN</i> provides a daemon for managing vpn connections together with <b>connmand</b>(8). The Connection Manager is designed to be slim and to use as few resources as possible. The VPN daemon supports <b><a href="/docs/linux/man/8-openconnect/">openconnect</a></b>(8), <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8), <b><a href="/docs/linux/man/8-vpnc/">vpnc</a></b>(8) and L2TP/PPTP (<b><a href="/docs/linux/man/5-xl2tpd-conf/">xl2tpd.conf</a></b>(5), <b><a href="/docs/linux/man/8-pptp/">pptp</a></b>(8), <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)).</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the ConnMan-VPN software version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print ConnMan-VPN's available options and exit.</dd> 
<dt><b>-c </b><i>file, <b>--config=</b></i><b><b></b><i>file</i></b></dt> 
<dd>Specify configuration file to set up various settings for ConnMan. If not specified, the default value of <i>/etc/connman/connman-vpn.conf</i> is used. See <b>connman-vpn.conf</b>(5) for more information on configuration file. The use of config file is optional and sane default values are used if config file is missing.</dd> 
<dt><b>-d </b>[<b><i>file</i></b><i>[,...]], </i><b><i>--debug</i></b><i>[=</i><b><i></i><i>file</i></b><i>[,...]]</i></dt> 
<dd>Sets how much information ConnMan-VPN sends to the log destination (usually syslog's &quot;daemon&quot; facility). If the file options are omitted, then debugging information from all the source files are printed. If file options are present, then only debug prints from that source file are printed. Example:</dd>
</dl>
<p> <br/> connman-vpnd --debug=vpn/vpn-provider.c,vpn/vpn-config.c</p>
<dl> 
<dt><b>-n</b>, <b>--nodaemon</b></dt> 
<dd>Do not daemonize. This is useful for debugging, and directs log output to the controlling terminal in addition to syslog.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-connmanctl/">connmanctl</a></b>(1),<b> connman-vpn.conf</b>(5),<b></b><b> connman-vpn-provider.config</b>(5),<b> connmand</b>(8)</p>
