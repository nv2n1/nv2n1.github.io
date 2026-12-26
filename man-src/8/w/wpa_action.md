---
title: "wpa_action(8)"
name: "wpa_action"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wpa_action/"
description: "wpa_action – wpa_cli action script"
---

<p>wpa_action – wpa_cli action script</p> <h2>SYNOPSIS</h2>
<pre><code>wpa_action IFACE ACTION</code></pre><h2>DESCRIPTION</h2>
<p><b>wpa_action</b> is a shell script designed to control the <b>ifupdown</b> framework according to <i>ACTION</i> events received from <b>wpa_supplicant</b>. <b>wpa_cli</b> receives <i>CONNECTED</i> and <i>DISCONNECTED</i> events from <b>wpa_supplicant</b> via the crtl_iface socket and gives the <i>ACTION</i> event to the <b>wpa_action</b> script as an argument, along with the <i>IFACE</i> to be acted upon.</p>
<p><b>wpa_action</b> also receives an environment variable from <b>wpa_cli</b>, <i>WPA_ID_STR</i>, containing an alphanumeric identification string for the <i>CURRENT</i> network block. <i>WPA_ID_STR</i> is provided by the 'id_str' network block option of <b>wpa_supplicant.conf</b>, and provides a means to map the <i>ACTION</i> to a <i>LOGICAL</i> interface configured in the <b>interfaces</b> file.</p>
<p>If either the ifupdown <b>interfaces</b> or <i>ifstate</i> file cannot be found, <b>wpa_action</b> will exit silently (status 0). <b>wpa_action</b> will search the following locations for their existence:</p>
<pre>	/etc/network/run/ifstate
	/run/network/ifstate
	/etc/network/interfaces</pre> <h2>IFACE</h2>
<p>Network interface to be acted upon, for example 'eth1' or 'wlan0'.</p> <h2>ACTION</h2>
<p>An <i>ACTION</i> to be performed on the <i>IFACE</i>.</p>
<dl> 
<dt><b>CONNECTED</b></dt> 
<dd><b>wpa_supplicant</b> has completed authentication. <b>ifup</b> <i>IFACE=WPA_ID_STR</i> is invoked and the action is logged to syslog. Network settings for the <i>LOGICAL</i> interface <i>WPA_ID_STR</i> are applied.</dd> 
<dt><b>DISCONNECTED</b></dt> 
<dd><b>wpa_supplicant</b> has detected disconnection. <b>ifdown</b> <i>IFACE=WPA_ID_STR</i> is invoked and the action is logged to syslog. Network settings for the <i>LOGICAL</i> interface <i>WPA_ID_STR</i> are undone.</dd> 
<dt><b>stop</b></dt> 
<dd>The 'stop' <i>ACTION</i> is a called manually by the user, to stop the <b>wpa_cli</b> daemon, invoke <b>ifdown</b> <i>IFACE</i> (if the <i>IFACE</i> is present in the <i>ifstate</i> file) and stop the <b>wpa_supplicant</b> daemon.</dd> 
<dt><b>reload</b></dt> 
<dd>The 'reload' <i>ACTION</i> can be used to reload the <b>wpa_supplicant</b> configuration file specified by <i>wpa-roam</i> . 'restart' is a synonym for 'reload' and can be used equally. The action is logged to <i>/var/log/wpa_action.log</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>An alphanumeric identification string provided by the 'id_str' network block option of <b>wpa_supplicant.conf</b> is exported to <b>wpa_action</b> as an environment variable, <i>WPA_ID_STR</i>. When 'id_str' is not configured for the <i>CURRENT</i> network block, 'default' is substituted for the absent <i>WPA_ID_STR</i> environment variable.</p>
<p>A unique network identifier, <i>WPA_ID</i>, is exported to <b>wpa_action</b>. It is the number assigned to the <i>CURRENT</i> <b>wpa_supplicant</b> network block (network_id).</p> <h2>USAGE</h2>
<p>The only reasons for <b>wpa_action</b> to be explicitly executed by the user is to stop <b>wpa_cli</b> from controlling <b>ifupdown</b> or reload the <i>wpa_supplicant.conf</i> file after editing.</p>

<p><b>wpa_action</b> <i>eth1 stop</i></p>
<p>Otherwise, <b>wpa_action</b> is given as an argument to a <b>wpa_cli</b> daemon.</p>

<p><b>wpa_cli</b> <i>-i eth1 -a /usr/sbin/wpa_action -B</i></p>
<p>This can be done by using the <i>wpa-roam</i> option in the <b>interfaces</b> file. <i>wpa-roam</i> takes one argument, a user provided <b>wpa_supplicant.conf</b> file.</p>
<p>The inet <i>METHOD</i> must be 'manual' for this interface, as it will be configured according to <b>wpa_cli</b> action events. Also supply a 'default' <b>interfaces</b> stanza using the dhcp inet <i>METHOD</i> so that networks without an 'id_str' option can fallback to attempting to receive an ip via dhcp. If one or more networks requires additional network configuration, provide an unique 'id_str' for each network, and an <b>interfaces</b> stanza using the 'id_str' value as a <i>LOGICAL</i> interface. The following interfaces file is configured to use dhcp for any network without an 'id_str', a static ip for the network with an 'id_str' of 'home_static' and dhcp plus an additional post-up command for the network with an 'id_str' of 'uni'.</p>
<p>An example wpa_supplicant.conf configured to roam between 3 different networks:</p>
 <pre>network={
	ssid=&quot;foo&quot;
	id_str=&quot;uni&quot;
	key_mgmt=NONE
}
network={
	ssid=&quot;bar&quot;
	id_str=&quot;home_static&quot;
	psk=123456789...
}
network={
	ssid=&quot;&quot;
	key_mgmt=NONE
}</pre> <p>The corresponding <b>interfaces</b> file would contain <i>LOGICAL</i> interfaces, that correlate to each unique 'id_str' provided by the configuration file:</p>
 <pre>iface eth1 inet manual
	wpa-driver wext
	wpa-roam /etc/wpa_supplicant/wpa_supplicant.conf
iface default inet dhcp
iface uni inet dhcp
iface home_static inet static
        address 192.168.0.20
        netmask 255.255.255.0
        network 192.168.0.0
        broadcast 192.168.0.255
        gateway 192.168.0.1</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-wpa_cli/">wpa_cli</a>(8)</b>, <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</b>, <b><a href="/docs/linux/man/5-wpa_supplicant-conf/">wpa_supplicant.conf</a>(5)</b>, <b><a href="/docs/linux/man/8-ifup/">ifup</a>(8)</b>, <b><a href="/docs/linux/man/5-interfaces/">interfaces</a>(5)</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Kel Modderman &lt;kel@otaku42.de&gt; for the Debian GNU system (but may be used by others).</p>
