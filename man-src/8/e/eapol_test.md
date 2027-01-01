---
title: "eapol_test(8)"
name: "eapol_test"
section: "8"
letter: "e"
url: "/docs/linux/man/8-eapol_test/"
description: "eapol_test – EAP peer and RADIUS client testing"
---

<p>eapol_test – EAP peer and RADIUS client testing</p> <h2>SYNOPSIS</h2>
<p>eapol_test [ -nWS ] [ -cconfig file ] [ -aserver IP address ] [ -Aclient IP address ] [ -pUDP port ] [ -sshared secret ] [ -rre-authentications ] [ -ttimeout ] [ -CConnect-Info ] [ -MMAC address ] [ -ofile ] [ -Nattr spec ]</p><p>eapol_test scard</p><p>eapol_test sim [ PIN ] [ num triplets ]</p><h2>OVERVIEW</h2>
<p>eapol_test is a program that links together the same EAP peer implementation that wpa_supplicant is using and the RADIUS authentication client code from hostapd. In addition, it has minimal glue code to combine these two components in similar ways to IEEE 802.1X/EAPOL Authenticator state machines. In other words, it integrates IEEE 802.1X Authenticator (normally, an access point) and IEEE 802.1X Supplicant (normally, a wireless client) together to generate a single program that can be used to test EAP methods without having to setup an access point and a wireless client.</p>
<p>The main uses for eapol_test are in interoperability testing of EAP methods against RADIUS servers and in development testing for new EAP methods. It can be easily used to automate EAP testing for interoperability and regression since the program can be run from shell scripts without require additional test components apart from a RADIUS server. For example, the automated EAP tests described in eap_testing.txt are implemented with eapol_test. Similarly, eapol_test could be used to implement an automated regression test suite for a RADIUS authentication server.</p>
<p>As an example:</p>
 
<pre>eapol_test -ctest.conf -a127.0.0.1 -p1812 -ssecret -r1</pre> <p>tries to complete EAP authentication based on the network configuration from test.conf against the RADIUS server running on the local host. A re-authentication is triggered to test fast re-authentication. The configuration file uses the same format for network blocks as wpa_supplicant.</p> <h2>COMMAND ARGUMENTS</h2>
<dl> 
<dt><b>-c configuration file path</b></dt> 
<dd>A configuration to use. The configuration should use the same format for network blocks as wpa_supplicant.</dd> 
<dt><b>-a AS address</b></dt> 
<dd>IP address of the authentication server. The default is '127.0.0.1'.</dd> 
<dt><b>-A client address</b></dt> 
<dd>IP address of the client. The default is to select an address automatically.</dd> 
<dt><b>-p AS port</b></dt> 
<dd>UDP port of the authentication server. The default is '1812'.</dd> 
<dt><b>-s AS secret</b></dt> 
<dd>Shared secret with the authentication server. The default is 'radius'.</dd> 
<dt><b>-r count</b></dt> 
<dd>Number of reauthentications.</dd> 
<dt><b>-t timeout</b></dt> 
<dd>Timeout in seconds. The default is 30.</dd> 
<dt><b>-C info</b></dt> 
<dd>RADIUS Connect-Info. The default is 'CONNECT 11Mbps 802.11b'.</dd> 
<dt><b>-M mac address</b></dt> 
<dd>Client MAC address (Calling-Station-Id). The default is '02:00:00:00:00:01'.</dd> 
<dt><b>-o file</b></dt> 
<dd>Location to write out server certificate.</dd> 
<dt><b>-N attr spec</b></dt> 
<dd>Send arbitrary attribute specific by attr_id:syntax:value, or attr_id alone. attr_id should be the numeric ID of the attribute, and syntax should be one of 's' (string), 'd' (integer), or 'x' (octet string). The value is the attribute value to send. When attr_id is given alone, NULL is used as the attribute value. Multiple attributes can be specified by using the option several times.</dd> 
<dt><b>-n</b></dt> 
<dd>Indicates that no MPPE keys are expected.</dd> 
<dt><b>-W</b></dt> 
<dd>Wait for a control interface monitor before starting.</dd> 
<dt><b>-S</b></dt> 
<dd>Save configuration after authentication.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>LEGAL</h2>
<p>wpa_supplicant is copyright (c) 2003-2022, Jouni Malinen &lt;j@w1.fi&gt; and contributors. All Rights Reserved.</p>
<p>This program is licensed under the BSD license (the one with advertisement clause removed).</p>
