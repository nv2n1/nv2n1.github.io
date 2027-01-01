---
title: "connman-service.config(5)"
name: "connman-service-config"
section: "5"
letter: "c"
url: "/docs/linux/man/5-connman-service-config/"
description: "service-name.config – ConnMan service provisioning file"
---

<p>service-name.config – ConnMan service provisioning file</p> <h2>SYNOPSIS</h2>
<pre><code>/var/lib/connman/service-name.config</code></pre><h2>DESCRIPTION</h2>
<p><i>ConnMan</i>'s services are configured with so called &quot;<b>provisioning files</b>&quot; which reside under <i>/var/lib/connman/</i>. The files can be named anything, as long as they end in <b>.config</b>. The provisioning files can be used to configure for example secured wireless access points which need complex authentication, for example eduroam, or for static IPs and so on. Each provisioning file can be used for multiple services at once.</p> <h2>FILE FORMAT</h2>
<p>The configuration file consists of sections (groups) of key-value pairs. Lines beginning with a '#' and blank lines are considered comments. Sections are started by a header line containing the section enclosed in '[' and ']', and ended implicitly by the start of the next section or the end of the file. Each key-value pair must be contained in a section.</p>
<p>Description of sections and available keys follows:</p> <h3>[global]</h3>
<p>This section is optional, and can be used to describe the actual file. The two allowed fields for this section are:</p>
<dl> 
<dt><b>Name=</b><i>name</i></dt> 
<dd>Name of the network.</dd> 
<dt><b>Description=</b><i>description</i></dt> 
<dd>Description of the network.</dd>
</dl> <h3>[service_*]</h3>
<p>Each provisioned service must start with a [service_*] tag, with * replaced by an unique name within the file. The allowed fields are:</p>
<dl> 
<dt><b>Type=ethernet |<b> wifi</b></b></dt> 
<dd>Mandatory. Other types than ethernet or wifi are not supported.</dd> 
<dt><b>IPv4=off</b><i> | </i><b>dhcp | </b><i>network</i><b>/</b><i>netmask</i><b>/</b><i>gateway</i></dt> 
<dd>IPv4 settings for the service. If set to <b>off</b>, IPv4 won't be used. If set to <b>dhcp</b>, dhcp will be used to obtain the network settings. <i>netmask</i> can be specified as length of the mask rather than the mask itself. The gateway can be omitted when using a static IP.</dd> 
<dt><b>IPv6=off</b><i> | </i><b>auto | </b><i>network</i><b>/</b><i>prefixlength</i><b>/</b><i>gateway</i></dt> 
<dd>IPv6 settings for the service. If set to <b>off</b>, IPv6 won't be used. If set to <b>auto</b>, settings will be obtained from the network.</dd> 
<dt><b>IPv6.Privacy=disabled |<b> enabled </b>|<b> preferred</b></b></dt> 
<dd>IPv6 privacy settings as per RFC3041.</dd> 
<dt><b>MAC=</b><i>address</i></dt> 
<dd>MAC address of the interface to be used. If not specified, the first found interface is used. Must be in format ab:cd:ef:01:23:45.</dd> 
<dt><b>DeviceName=</b><i>ifname</i></dt> 
<dd>Device name the interface to be used, e.g. eth0. MAC takes preference over DeviceName.</dd> 
<dt><b>Nameservers=</b><i>servers</i></dt> 
<dd>Comma separated list of nameservers.</dd> 
<dt><b>SearchDomains=</b><i>domains</i></dt> 
<dd>Comma separated list of DNS search domains.</dd> 
<dt><b>Timeservers=</b><i>servers</i></dt> 
<dd>Comma separated list of timeservers.</dd> 
<dt><b>Domain=</b><i>domain</i></dt> 
<dd>Domain name to be used.</dd> 
<dt>The following keys can only be used for wireless networks:</dt> 
 
<dt><b>Name=</b><i>name</i></dt> 
<dd>A string representation of an network SSID. If the SSID field is present, the Name field is ignored. If the SSID field is not present, this field is mandatory.</dd> 
<dt><b>SSID=</b><i>ssid</i></dt> 
<dd>SSID: A hexadecimal representation of an 802.11 SSID. Use this format to encode special characters including starting or ending spaces.</dd> 
<dt><b>Passphrase=</b><i>passphrase</i></dt> 
<dd>RSN/WPA/WPA2 Passphrase.</dd> 
<dt><b>Security=</b><i>type</i></dt> 
<dd>The security type of the network. Possible values are <b>psk</b> (WPA/WPA2 PSK), <b>ieee8021x</b> (WPA EAP), <b>none</b> and <b>wep</b>. When not set, the default value is <b>ieee8021x</b> if an EAP type is configured, <b>psk</b> if a passphrase is present and <b>none</b> otherwise.</dd> 
<dt><b>Hidden=true |<b> false</b></b></dt> 
<dd>If set to <b>true</b>, then this AP is hidden. If missing or set to <b>false</b>, then AP is not hidden.</dd> 
<dt>The following keys are used for WPA EAP (when <b>Security=ieee8021x</b>):</dt> 
 
<dt><b>EAP=tls |<b> ttls </b>|<b> peap</b></b></dt> 
<dd>EAP type to use. Only <b>tls</b>, <b>ttls</b> and <b>peap</b> are supported.</dd> 
<dt><b>CACertFile=</b><i>file</i></dt> 
<dd>Path to the CA certificate file. Only PEM and DER formats are supported.</dd> 
<dt><b>PrivateKeyFile=</b><i>file</i></dt> 
<dd>Path to the private key file. Only PEM, DER and PFX formats are supported.</dd> 
<dt><b>PrivateKeyPassphrase=</b><i>passphrase</i></dt> 
<dd>Passphrase of the private key.</dd> 
<dt><b>PrivateKeyPassphraseType=fsid</b></dt> 
<dd>If specified, use the private key's fsid as the passphrase, and ignore the PrivateKeyPassphrase field.</dd> 
<dt><b>Identity=</b><i>identity</i></dt> 
<dd>Identity string for EAP.</dd> 
<dt><b>AnonymousIdentity=</b><i>identity</i></dt> 
<dd>Anonymous identity string for EAP.</dd> 
<dt><b>SubjectMatch=</b><i>substring</i></dt> 
<dd>Substring to be matched against the subject of the authentication server certificate for EAP.</dd> 
<dt><b>AltSubjectMatch=</b><i>substring</i></dt> 
<dd>Semicolon separated string of entries to be matched against the alternative subject name of the authentication server certificate for EAP.</dd> 
<dt><b>DomainSuffixMatch=</b><i>domain</i></dt> 
<dd>Constraint for server domain name. If set, this FQDN is used as a suffix match requirement for the authentication server certificate for EAP.</dd> 
<dt><b>DomainMatch=</b><i>domain</i></dt> 
<dd>This FQDN is used as a full match requirement for the authentication server certificate for EAP.</dd> 
<dt><b>Phase2=</b><i>type</i></dt> 
<dd>Inner authentication type with for <b>EAP=tls</b> or <b>EAP=ttls</b>. Prefix the value with <b>EAP-</b> to indicate usage of EAP-based authentication method (should only be used with <b>EAP=ttls</b>).</dd>
</dl> <h2>EXAMPLE</h2> <h3>Eduroam</h3>
<p>This is a configuration file for eduroam networks. This file could for example be /var/lib/connman/eduroam.config. Your university's exact settings might be different.</p>

<pre>[service_eduroam]
Type = wifi
Name = eduroam
EAP = peap
Phase2 = MSCHAPV2
CACertFile = /etc/ssl/certs/UNIV_CA.crt</pre> <h3>Complex networking</h3>
<p>This is a configuration file for a network providing EAP-TLS, EAP-TTLS and EAP-PEAP services. The respective SSIDs are tls_ssid, ttls_ssid and peap_ssid and the file name could be /var/lib/connman/complex.config.</p>
<p>Please note that the SSID entry is for hexadecimal encoded SSID (e.g. &quot;SSID = 746c735f73736964&quot;). If your SSID does not contain any exotic character then you should use the Name entry instead (e.g. &quot;Name = tls_ssid&quot;).</p>

<pre>[global]
Name = Example
Description = Example network configuration
[service_tls]
Type = wifi
SSID = 746c735f73736964
EAP = tls
CACertFile = /home/user/.certs/ca.pem
ClientCertFile = /home/user/devlp/.certs/client.pem
PrivateKeyFile = /home/user/.certs/client.fsid.pem
PrivateKeyPassphraseType = fsid
Identity = user
[service_ttls]
Type = wifi
Name = ttls_ssid
EAP = ttls
CACertFile = /home/user/.cert/ca.pem
Phase2 = MSCHAPV2
Identity = user
[service_peap]
Type = wifi
Name = peap_ssid
EAP = peap
CACertFile = /home/user/.cert/ca.pem
Phase2 = MSCHAPV2
Identity = user
[service_home_ethernet]
Type = ethernet
IPv4 = 192.168.1.42/255.255.255.0/192.168.1.1
IPv6 = 2001:db8::42/64/2001:db8::1
MAC = 01:02:03:04:05:06
Nameservers = 10.2.3.4,192.168.1.99
SearchDomains = my.home,isp.net
Timeservers = 10.172.2.1,ntp.my.isp.net
Domain = my.home
[service_home_wifi]
Type = wifi
Name = my_home_wifi
Passphrase = password
IPv4 = 192.168.2.2/255.255.255.0/192.168.2.1
MAC = 06:05:04:03:02:01
[service_vlan]
Type = ethernet
DeviceName = enp4s0.1
IPv4 = 192.168.1.42/255.255.255.0/192.168.1.1</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-connman/">connman</a></b>(8)</p>
