---
title: "wpa_cli(8)"
name: "wpa_cli"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wpa_cli/"
description: "wpa_cli – WPA command line client"
---

<p>wpa_cli – WPA command line client</p> <h2>SYNOPSIS</h2>
<pre><code>wpa_cli [ -p path to ctrl sockets ] [
    -g path to global ctrl_interface socket ] [ -i
    ifname ] [ -hvB ] [ -a action
    file ] [ -P pid file ] [ -G ping
    interval ] [ command ... ]</code></pre><h2>OVERVIEW</h2>
<p>wpa_cli is a text-based frontend program for interacting with wpa_supplicant. It is used to query current status, change configuration, trigger events, and request interactive user input.</p>
<p>wpa_cli can show the current authentication status, selected security mode, dot11 and dot1x MIBs, etc. In addition, it can configure some variables like EAPOL state machine parameters and trigger events like reassociation and IEEE 802.1X logoff/logon. wpa_cli provides a user interface to request authentication information, like username and password, if these are not included in the configuration. This can be used to implement, e.g., one-time-passwords or generic token card authentication where the authentication is based on a challenge-response that uses an external device for generating the response.</p>
<p>The control interface of wpa_supplicant can be configured to allow non-root user access (ctrl_interface GROUP= parameter in the configuration file). This makes it possible to run wpa_cli with a normal user account.</p>
<p>wpa_cli supports two modes: interactive and command line. Both modes share the same command set and the main difference is in interactive mode providing access to unsolicited messages (event messages, username/password requests).</p>
<p>Interactive mode is started when wpa_cli is executed without including the command as a command line parameter. Commands are then entered on the wpa_cli prompt. In command line mode, the same commands are entered as command line arguments for wpa_cli.</p> <h2>INTERACTIVE AUTHENTICATION PARAMETERS REQUEST</h2>
<p>When wpa_supplicant need authentication parameters, like username and password, which are not present in the configuration file, it sends a request message to all attached frontend programs, e.g., wpa_cli in interactive mode. wpa_cli shows these requests with &quot;CTRL-REQ-&lt;type&gt;-&lt;id&gt;:&lt;text&gt;&quot; prefix. &lt;type&gt; is IDENTITY, PASSWORD, or OTP (one-time-password). &lt;id&gt; is a unique identifier for the current network. &lt;text&gt; is description of the request. In case of OTP request, it includes the challenge from the authentication server.</p>
<p>The reply to these requests can be given with <b>identity</b>, <b>password</b>, and <b>otp</b> commands. &lt;id&gt; needs to be copied from the matching request. <b>password</b> and <b>otp</b> commands can be used regardless of whether the request was for PASSWORD or OTP. The main difference between these two commands is that values given with <b>password</b> are remembered as long as wpa_supplicant is running whereas values given with <b>otp</b> are used only once and then forgotten, i.e., wpa_supplicant will ask frontend for a new value for every use. This can be used to implement one-time-password lists and generic token card -based authentication.</p>
<p>Example request for password and a matching reply:</p>
 
<pre>CTRL-REQ-PASSWORD-1:Password needed for SSID foobar
&gt; password 1 mysecretpassword</pre> <p>Example request for generic token card challenge-response:</p>
 
<pre>CTRL-REQ-OTP-2:Challenge 1235663 needed for SSID foobar
&gt; otp 2 9876</pre> <h2>COMMAND ARGUMENTS</h2>
<dl> 
<dt><b>-p path</b></dt> 
<dd>Change the path where control sockets should be found.</dd> 
<dt><b>-g control socket path</b></dt> 
<dd>Connect to the global control socket at the indicated path rather than an interface-specific control socket.</dd> 
<dt><b>-i ifname</b></dt> 
<dd>Specify the interface that is being configured. By default, choose the first interface found with a control socket in the socket path.</dd> 
<dt><b>-h</b></dt> 
<dd>Help. Show a usage message.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-B</b></dt> 
<dd>Run as a daemon in the background.</dd> 
<dt><b>-a file</b></dt> 
<dd>Run in daemon mode executing the action file based on events from wpa_supplicant. The specified file will be executed with the first argument set to interface name and second to &quot;CONNECTED&quot; or &quot;DISCONNECTED&quot; depending on the event. This can be used to execute networking tools required to configure the interface. <p>Additionally, three environmental variables are available to the file: WPA_CTRL_DIR, WPA_ID, and WPA_ID_STR. WPA_CTRL_DIR contains the absolute path to the ctrl_interface socket. WPA_ID contains the unique network_id identifier assigned to the active network, and WPA_ID_STR contains the content of the id_str option.</p> </dd> 
<dt><b>-P file</b></dt> 
<dd>Set the location of the PID file.</dd> 
<dt><b>-G ping interval</b></dt> 
<dd>Set the interval (in seconds) at which wpa_cli pings the supplicant.</dd> 
<dt><b>command</b></dt> 
<dd>Run a command. The available commands are listed in the next section.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following commands are available:</p>
<dl> 
<dt><b>status</b></dt> 
<dd>get current WPA/EAPOL/EAP status</dd> 
<dt><b>mib</b></dt> 
<dd>get MIB variables (dot1x, dot11)</dd> 
<dt><b>help</b></dt> 
<dd>show this usage help</dd> 
<dt><b>interface [ifname]</b></dt> 
<dd>show interfaces/select interface</dd> 
<dt><b>level &lt;debug level&gt;</b></dt> 
<dd>change debug level</dd> 
<dt><b>license</b></dt> 
<dd>show full wpa_cli license</dd> 
<dt><b>logoff</b></dt> 
<dd>IEEE 802.1X EAPOL state machine logoff</dd> 
<dt><b>logon</b></dt> 
<dd>IEEE 802.1X EAPOL state machine logon</dd> 
<dt><b>set</b></dt> 
<dd>set variables</dd> 
<dt><b>pmksa</b></dt> 
<dd>show PMKSA cache</dd> 
<dt><b>reassociate</b></dt> 
<dd>force reassociation</dd> 
<dt><b>reconfigure</b></dt> 
<dd>force wpa_supplicant to re-read its configuration file</dd> 
<dt><b>preauthenticate &lt;BSSID&gt;</b></dt> 
<dd>force preauthentication</dd> 
<dt><b>identity &lt;network id&gt; &lt;identity&gt;</b></dt> 
<dd>configure identity for an SSID</dd> 
<dt><b>password &lt;network id&gt; &lt;password&gt;</b></dt> 
<dd>configure password for an SSID</dd> 
<dt><b>pin &lt;network id&gt; &lt;pin&gt;</b></dt> 
<dd>configure pin for an SSID</dd> 
<dt><b>otp &lt;network id&gt; &lt;password&gt;</b></dt> 
<dd>configure one-time-password for an SSID</dd> 
<dt><b>bssid &lt;network id&gt; &lt;BSSID&gt;</b></dt> 
<dd>set preferred BSSID for an SSID</dd> 
<dt><b>list_networks</b></dt> 
<dd>list configured networks</dd> 
<dt><b>terminate</b></dt> 
<dd>terminate <b>wpa_supplicant</b></dd> 
<dt><b>quit</b></dt> 
<dd>exit wpa_cli</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>LEGAL</h2>
<p>wpa_supplicant is copyright (c) 2003-2022, Jouni Malinen &lt;j@w1.fi&gt; and contributors. All Rights Reserved.</p>
<p>This program is licensed under the BSD license (the one with advertisement clause removed).</p>
