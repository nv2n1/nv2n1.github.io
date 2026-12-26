---
title: "wpa_supplicant(8)"
name: "wpa_supplicant"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wpa_supplicant/"
description: "wpa_supplicant – Wi-Fi Protected Access client and IEEE 802.1X supplicant"
---

<p>wpa_supplicant – Wi-Fi Protected Access client and IEEE 802.1X supplicant</p> <h2>SYNOPSIS</h2>
<pre><code>wpa_supplicant [ -BddfhKLqqsTtuvW ] [
    -iifname ] [ -cconfig file ] [
    -Ddriver ] [ -PPID_file ] [
    -foutput file ] [ -Iadditional config
    file ]</code></pre><h2>OVERVIEW</h2>
<p>Wireless networks do not require physical access to the network equipment in the same way that wired networks do. This makes it easier for unauthorized users to passively monitor a network and capture all transmitted frames. In addition, unauthorized use of the network is much easier. In many cases, this can happen even without user's explicit knowledge since the wireless LAN adapter may have been configured to automatically join any available network.</p>
<p>Link-layer encryption can be used to provide a layer of security for wireless networks. The original wireless LAN standard, IEEE 802.11, included a simple encryption mechanism, WEP. However, that proved to be flawed in many areas and networks protected with WEP cannot be considered secure. IEEE 802.1X authentication and frequently changed dynamic WEP keys can be used to improve the network security, but even that has inherited security issues due to the use of WEP for encryption. Wi-Fi Protected Access and the IEEE 802.11i amendment to the wireless LAN standard introduce a much improved mechanism for securing wireless networks. IEEE 802.11i enabled networks that are using CCMP (an encryption mechanism based on the strong cryptographic algorithm AES) can finally be called secure and used for applications which require efficient protection against unauthorized access.</p>
<p><b>wpa_supplicant</b> is an implementation of the WPA Supplicant component, i.e., the part that runs in the client stations. It implements WPA key negotiation with a WPA Authenticator and EAP authentication with Authentication Server. In addition, it controls the roaming and IEEE 802.11 authentication/association of the wireless LAN driver.</p>
<p><b>wpa_supplicant</b> is designed to be a &quot;daemon&quot; program that runs in the background and acts as the backend component controlling the wireless connection. <b>wpa_supplicant</b> supports separate frontend programs and an example text-based frontend, <b>wpa_cli</b>, is included with wpa_supplicant.</p>
<p>Before wpa_supplicant can do its work, the network interface must be available. That means that the physical device must be present and enabled, and the driver for the device must be loaded. The daemon will exit immediately if the device is not already available.</p>
<p>After <b>wpa_supplicant</b> has configured the network device, higher level configuration of the device, such as DHCP, may proceed. There are a variety of ways to integrate wpa_supplicant into a machine's networking scripts, a few of which are described in sections below.</p>
<p>The following steps are used when associating with an AP using WPA:</p>
<dl> 
<dt>•</dt> 
<dd><b>wpa_supplicant</b> requests the kernel driver to scan neighboring BSSes (Basic Service Set)</dd> 
<dt>•</dt> 
<dd><b>wpa_supplicant</b> selects a BSS based on its configuration</dd> 
<dt>•</dt> 
<dd><b>wpa_supplicant</b> requests the kernel driver to associate with the chosen BSS</dd> 
<dt>•</dt> 
<dd>If WPA-EAP: integrated IEEE 802.1X Supplicant completes EAP authentication with the authentication server (proxied by the Authenticator in the AP)</dd> 
<dt>•</dt> 
<dd>If WPA-EAP: master key is received from the IEEE 802.1X Supplicant</dd> 
<dt>•</dt> 
<dd>If WPA-PSK: <b>wpa_supplicant</b> uses PSK as the master session key</dd> 
<dt>•</dt> 
<dd><b>wpa_supplicant</b> completes WPA 4-Way Handshake and Group Key Handshake with the Authenticator (AP)</dd> 
<dt>•</dt> 
<dd><b>wpa_supplicant</b> configures encryption keys for unicast and broadcast</dd> 
<dt>•</dt> 
<dd>normal data packets can be transmitted and received</dd>
</dl> <h2>SUPPORTED FEATURES</h2>
<p>Supported WPA/IEEE 802.11i features:</p>
<dl> 
<dt>•</dt> 
<dd>WPA-PSK (&quot;WPA-Personal&quot;)</dd> 
<dt>•</dt> 
<dd>WPA with EAP (e.g., with RADIUS authentication server) (&quot;WPA-Enterprise&quot;) Following authentication methods are supported with an integrate IEEE 802.1X Supplicant:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>EAP-TLS</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>EAP-PEAP/MSCHAPv2 (both PEAPv0 and PEAPv1)</dd> 
<dt>•</dt> 
<dd>EAP-PEAP/TLS (both PEAPv0 and PEAPv1)</dd> 
<dt>•</dt> 
<dd>EAP-PEAP/GTC (both PEAPv0 and PEAPv1)</dd> 
<dt>•</dt> 
<dd>EAP-PEAP/OTP (both PEAPv0 and PEAPv1)</dd> 
<dt>•</dt> 
<dd>EAP-PEAP/MD5-Challenge (both PEAPv0 and PEAPv1)</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/EAP-MD5-Challenge</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/EAP-GTC</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/EAP-OTP</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/EAP-MSCHAPv2</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/EAP-TLS</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/MSCHAPv2</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/MSCHAP</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/PAP</dd> 
<dt>•</dt> 
<dd>EAP-TTLS/CHAP</dd> 
<dt>•</dt> 
<dd>EAP-SIM</dd> 
<dt>•</dt> 
<dd>EAP-AKA</dd> 
<dt>•</dt> 
<dd>EAP-PSK</dd> 
<dt>•</dt> 
<dd>EAP-PAX</dd> 
<dt>•</dt> 
<dd>LEAP (note: requires special support from the driver for IEEE 802.11 authentication)</dd> 
<dt>•</dt> 
<dd>(following methods are supported, but since they do not generate keying material, they cannot be used with WPA or IEEE 802.1X WEP keying)</dd> 
<dt>•</dt> 
<dd>EAP-MD5-Challenge</dd> 
<dt>•</dt> 
<dd>EAP-MSCHAPv2</dd> 
<dt>•</dt> 
<dd>EAP-GTC</dd> 
<dt>•</dt> 
<dd>EAP-OTP</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>key management for CCMP, TKIP, WEP104, WEP40</dd> 
<dt>•</dt> 
<dd>RSN/WPA2 (IEEE 802.11i)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>pre-authentication</dd> 
<dt>•</dt> 
<dd>PMKSA caching</dd>
</dl> <h2>AVAILABLE DRIVERS</h2>
<p>A summary of available driver backends is below. Support for each of the driver backends is chosen at wpa_supplicant compile time. For a list of supported driver backends that may be used with the -D option on your system, refer to the help output of wpa_supplicant (<b>wpa_supplicant -h</b>).</p>
<dl> 
<dt><b>nl80211</b></dt> 
<dd>Uses the modern Linux nl80211/cfg80211 netlink-based interface (most new drivers).</dd> 
<dt><b>wext</b></dt> 
<dd>Uses the legacy Linux wireless extensions ioctl-based interface (older hardware/drivers).</dd> 
<dt><b>wired</b></dt> 
<dd>wpa_supplicant wired Ethernet driver</dd> 
<dt><b>macsec_linux</b></dt> 
<dd>MACsec Ethernet driver for Linux</dd> 
<dt><b>roboswitch</b></dt> 
<dd>wpa_supplicant Broadcom switch driver</dd> 
<dt><b>none</b></dt> 
<dd>no driver (RADIUS server/WPS ER only)</dd> 
<dt><b>bsd</b></dt> 
<dd>BSD 802.11 support (Atheros, etc.).</dd> 
<dt><b>ndis</b></dt> 
<dd>Windows NDIS driver.</dd>
</dl> <h2>COMMAND LINE OPTIONS</h2>
<p>Most command line options have global scope. Some are given per interface, and are only valid if at least one <b>-i</b> option is specified, otherwise they're ignored. Option groups for different interfaces must be separated by <b>-N</b> option.</p>
<dl> 
<dt><b>-b br_ifname</b></dt> 
<dd>Optional bridge interface name. (Per interface)</dd> 
<dt><b>-B</b></dt> 
<dd>Run daemon in the background.</dd> 
<dt><b>-c filename</b></dt> 
<dd>Path to configuration file. (Per interface)</dd> 
<dt><b>-C ctrl_interface</b></dt> 
<dd>Path to ctrl_interface socket (Per interface. Only used if <b>-c</b> is not).</dd> 
<dt><b>-i ifname</b></dt> 
<dd>Interface to listen on. Multiple instances of this option can be present, one per interface, separated by <b>-N</b> option (see below).</dd> 
<dt><b>-I filename</b></dt> 
<dd>Path to additional configuration file.</dd> 
<dt><b>-d</b></dt> 
<dd>Increase debugging verbosity (<b>-dd</b> even more).</dd> 
<dt><b>-D driver</b></dt> 
<dd>Driver to use (can be multiple drivers: nl80211,wext). (Per interface, see the available options below.)</dd> 
<dt><b>-e entropy file</b></dt> 
<dd>File for <b>wpa_supplicant</b> to use to maintain its internal entropy store in over restarts.</dd> 
<dt><b>-f output file</b></dt> 
<dd>Log output to specified file instead of stdout. (This is only available if <b>wpa_supplicant</b> was built with the CONFIG_DEBUG_FILE option.)</dd> 
<dt><b>-g global ctrl_interface</b></dt> 
<dd>Path to global ctrl_interface socket. If specified, interface definitions may be omitted.</dd> 
<dt><b>-K</b></dt> 
<dd>Include keys (passwords, etc.) in debug output.</dd> 
<dt><b>-h</b></dt> 
<dd>Help. Show a usage message.</dd> 
<dt><b>-L</b></dt> 
<dd>Show license (BSD).</dd> 
<dt><b>-o override driver</b></dt> 
<dd>Override the driver parameter for new interfaces.</dd> 
<dt><b>-O override ctrl_interface</b></dt> 
<dd>Override the ctrl_interface parameter for new interfaces.</dd> 
<dt><b>-p</b></dt> 
<dd>Driver parameters. (Per interface)</dd> 
<dt><b>-P PID_file</b></dt> 
<dd>Path to PID file.</dd> 
<dt><b>-q</b></dt> 
<dd>Decrease debugging verbosity (<b>-qq</b> even less).</dd> 
<dt><b>-s</b></dt> 
<dd>Log output to syslog instead of stdout. (This is only available if <b>wpa_supplicant</b> was built with the CONFIG_DEBUG_SYSLOG option.)</dd> 
<dt><b>-T</b></dt> 
<dd>Log output to Linux tracing in addition to any other destinations. (This is only available if <b>wpa_supplicant</b> was built with the CONFIG_DEBUG_LINUX_TRACING option.)</dd> 
<dt><b>-t</b></dt> 
<dd>Include timestamp in debug messages.</dd> 
<dt><b>-u</b></dt> 
<dd>Enable DBus control interface. If enabled, interface definitions may be omitted. (This is only available if <b>wpa_supplicant</b> was built with the CONFIG_CTRL_IFACE_DBUS_NEW option.)</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd> 
<dt><b>-W</b></dt> 
<dd>Wait for a control interface monitor before starting.</dd> 
<dt><b>-N</b></dt> 
<dd>Start describing new interface.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In most common cases, <b>wpa_supplicant</b> is started with:</p>
 
<pre>wpa_supplicant -B -c/etc/wpa_supplicant.conf -iwlan0</pre> <p>This makes the process fork into the background.</p>
<p>The easiest way to debug problems, and to get a debug log for bug reports, is to start <b>wpa_supplicant</b> in the foreground with debugging enabled:</p>
 
<pre>wpa_supplicant -c/etc/wpa_supplicant.conf -iwlan0 -d</pre> <p>If the specific driver wrapper is not known beforehand, it is possible to specify multiple comma separated driver wrappers on the command line. <b>wpa_supplicant</b> will use the first driver wrapper that is able to initialize the interface.</p>
 
<pre>wpa_supplicant -Dnl80211,wext -c/etc/wpa_supplicant.conf -iwlan0</pre> <p><b>wpa_supplicant</b> can control multiple interfaces (radios) either by running one process for each interface separately or by running just one process and list of options at command line. Each interface is separated with -N argument. As an example, following command would start wpa_supplicant for two interfaces:</p>
 
<pre>wpa_supplicant \
	-c wpa1.conf -i wlan0 -D nl80211 -N \
	-c wpa2.conf -i ath0 -D wext</pre> <h2>OS REQUIREMENTS</h2>
<p>Current hardware/software requirements:</p>
<dl> 
<dt>•</dt> 
<dd>Linux kernel 2.6.30 or higher with nl80211/cfg80211 support</dd> 
<dt>•</dt> 
<dd>Linux kernel 2.4.x or higher with Linux Wireless Extensions v15 or newer</dd> 
<dt>•</dt> 
<dd>FreeBSD 6-CURRENT</dd> 
<dt>•</dt> 
<dd>Microsoft Windows with WinPcap (at least WinXP, may work with other versions)</dd>
</dl> <h2>SUPPORTED DRIVERS</h2>
<dl> 
<dt><b>Linux nl80211/cfg80211</b></dt> 
<dd>This is the preferred driver for Linux.</dd> 
<dt><b>Linux wireless extensions</b></dt> 
<dd>In theory, any driver that supports Linux wireless extensions can be used with IEEE 802.1X (i.e., not WPA) when using ap_scan=0 option in configuration file.</dd> 
<dt><b>Wired Ethernet drivers</b></dt> 
<dd>Use ap_scan=0.</dd> 
<dt><b>BSD net80211 layer (e.g., Atheros driver)</b></dt> 
<dd>At the moment, this is for FreeBSD 6-CURRENT branch.</dd> 
<dt><b>Windows NDIS</b></dt> 
<dd>The current Windows port requires WinPcap (http://winpcap.polito.it/). See README-Windows.txt for more information.</dd>
</dl>
<p>wpa_supplicant was designed to be portable for different drivers and operating systems. Hopefully, support for more wlan cards and OSes will be added in the future. See developer.txt for more information about the design of wpa_supplicant and porting to other drivers. One main goal is to add full WPA/WPA2 support to Linux wireless extensions to allow new drivers to be supported without having to implement new driver-specific interface code in wpa_supplicant.</p> <h2>ARCHITECTURE</h2>
<p>The <b>wpa_supplicant</b> system consists of the following components:</p>
<dl> 
<dt><b></b><i>wpa_supplicant.conf</i><b> </b></dt> 
<dd>the configuration file describing all networks that the user wants the computer to connect to.</dd> 
<dt><b>wpa_supplicant</b></dt> 
<dd>the program that directly interacts with the network interface.</dd> 
<dt><b>wpa_cli</b></dt> 
<dd>the client program that provides a high-level interface to the functionality of the daemon.</dd> 
<dt><b>wpa_passphrase</b></dt> 
<dd>a utility needed to construct <i>wpa_supplicant.conf</i> files that include encrypted passwords.</dd>
</dl> <h2>QUICK START</h2>
<p>First, make a configuration file, e.g. <i>/etc/wpa_supplicant.conf</i>, that describes the networks you are interested in. See <b><a href="/docs/linux/man/5-wpa_supplicant-conf/">wpa_supplicant.conf</a></b>(5) for details.</p>
<p>Once the configuration is ready, you can test whether the configuration works by running <b>wpa_supplicant</b> with following command to start it on foreground with debugging enabled:</p>
 
<pre>wpa_supplicant -iwlan0 -c/etc/wpa_supplicant.conf -d
    </pre> <p>Assuming everything goes fine, you can start using following command to start <b>wpa_supplicant</b> on background without debugging:</p>
 
<pre>wpa_supplicant -iwlan0 -c/etc/wpa_supplicant.conf -B
    </pre> <p>Please note that if you included more than one driver interface in the build time configuration (.config), you may need to specify which interface to use by including -D&lt;driver name&gt; option on the command line.</p> <h2>INTERFACE TO PCMCIA-CS/CARDMRG</h2>
<p>For example, the following small changes to pcmcia-cs scripts can be used to enable WPA support:</p>
<p>Add MODE=&quot;Managed&quot; and WPA=&quot;y&quot; to the network scheme in <i>/etc/pcmcia/wireless.opts</i>.</p>
<p>Add the following block to the end of <b>start</b> action handler in <i>/etc/pcmcia/wireless</i>:</p>
 
<pre>if [ &quot;$WPA&quot; = &quot;y&quot; -a -x /usr/local/bin/wpa_supplicant ]; then
    /usr/local/bin/wpa_supplicant -B -c/etc/wpa_supplicant.conf -i$DEVICE
fi
    </pre> <p>Add the following block to the end of <b>stop</b> action handler (may need to be separated from other actions) in <i>/etc/pcmcia/wireless</i>:</p>
 
<pre>if [ &quot;$WPA&quot; = &quot;y&quot; -a -x /usr/local/bin/wpa_supplicant ]; then
    killall wpa_supplicant
fi
    </pre> <p>This will make <b>cardmgr</b> start <b>wpa_supplicant</b> when the card is plugged in.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-wpa_background/">wpa_background</a></b>(8) <b><a href="/docs/linux/man/5-wpa_supplicant-conf/">wpa_supplicant.conf</a></b>(5) <b><a href="/docs/linux/man/8-wpa_cli/">wpa_cli</a></b>(8) <b><a href="/docs/linux/man/8-wpa_passphrase/">wpa_passphrase</a></b>(8)</p> <h2>LEGAL</h2>
<p>wpa_supplicant is copyright (c) 2003-2022, Jouni Malinen &lt;j@w1.fi&gt; and contributors. All Rights Reserved.</p>
<p>This program is licensed under the BSD license (the one with advertisement clause removed).</p>
