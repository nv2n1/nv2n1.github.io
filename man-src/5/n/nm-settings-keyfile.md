---
title: "nm-settings-keyfile(5)"
name: "nm-settings-keyfile"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nm-settings-keyfile/"
description: "nm-settings-keyfile – Description of keyfile settings plugin"
---

<p>nm-settings-keyfile – Description of <i>keyfile</i> settings plugin</p> <h2>DESCRIPTION</h2>
<p>NetworkManager is based on the concept of connection profiles that contain network configuration (see <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for details). The profiles can be stored in various formats. NetworkManager uses plugins for reading and writing the data. The plugins can be configured in <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5).</p>
<p>The <i>keyfile</i> plugin is the generic plugin that supports all the connection types and capabilities that NetworkManager has. The files are in a .ini-style format and located in /etc/NetworkManager/system-connections/, /usr/lib/NetworkManager/system-connections/ and /run/NetworkManager/system-connections/. This plugin is always enabled and will automatically be used to store any connections that are not supported by any other active plugin. For security, it will ignore files that are readable or writable by any user other than 'root' since private keys and passphrases may be stored in plaintext inside the file.</p> <h2>FILE FORMAT</h2>
<p>The <i>keyfile</i> config format is a simple .ini-style format. It consists of sections (groups) of key-value pairs. More information of the generic key file format can be found at <b>GLib key file format</b>[1] (Lines beginning with a '#' are comments, lists are separated by character ; etc.).</p>
<p>Each section corresponds to a setting name as described in the settings specification (<b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5)). Each key/value pair in a section is one of the properties from the specification.</p>
<p>The majority of properties are written in the same format as the specification into the <i>keyfile</i>. However, some values are inconvenient for people to use so they are stored in the <i>keyfile</i> in more readable ways. These properties that differ from the specification are described below. An example could be IP addresses that are not written as integer arrays, but more reasonably as &quot;1.2.3.4/12 1.2.3.254&quot;. Also, some lists of complex values (addresses, routes, routing-rules), instead of using a semicolon separated list, use one key-value pair per list element, with the key being the singular of the property name followed by the numeric index (i.e address1, address2, ...).</p>
<p>Users can create or modify the <i>keyfile</i> connection files manually, even if that is not the recommended way of managing the profiles. However, if they choose to do that, they must inform NetworkManager about their changes (for example via <i>nmcli con (re)load</i>).</p>
<p><b>Examples of keyfile configuration</b>.</p>
 <pre><b>A sample configuration for an ethernet network:</b>
[connection]
id=Main eth0
uuid=27afa607-ee36-43f0-b8c3-9d245cdc4bb3
type=802-3-ethernet
autoconnect=true
[ipv4]
method=auto
[802-3-ethernet]
mac-address=00:23:5a:47:1f:71
            </pre> 
 <pre><b>A sample configuration for WPA-EAP (PEAP with MSCHAPv2) and always-ask secret:</b>
[connection]
id=CompanyWIFI
uuid=cdac6154-a33b-4b15-9904-666772cfa5ee
type=wifi
autoconnect=false
[wifi]
ssid=CorpWLAN
mode=infrastructure
security=802-11-wireless-security
[wifi-security]
key-mgmt=wpa-eap
[ipv4]
method=auto
[ipv6]
method=auto
[802-1x]
eap=peap;
identity=joe
ca-cert=/home/joe/.cert/corp.crt
phase1-peapver=1
phase2-auth=mschapv2
password-flags=2
            </pre> 
 <pre><b>A sample configuration for openvpn:</b>
[connection]
id=RedHat-openvpn
uuid=7f9b3356-b210-4c0e-8123-bd116c9c280f
type=vpn
timestamp=1385401165
[vpn]
service-type=org.freedesktop.NetworkManager.openvpn
connection-type=password
password-flags=3
remote=ovpn.my-company.com
cipher=AES-256-CBC
reneg-seconds=0
port=443
username=joe
ca=/etc/openvpn/ISCA.pem
tls-remote=ovpn.my-company.com
[ipv6]
method=auto
[ipv4]
method=auto
ignore-auto-dns=true
never-default=true
            </pre> 
 <pre><b>A sample configuration for a bridge and a bridge port:</b>
[connection]                                 [connection]
id=MainBridge                                id=br-port-1
uuid=171ae855-a0ab-42b6-bd0c-60f5812eea9d    uuid=d6e8ae98-71f8-4b3d-9d2d-2e26048fe794
interface-name=MainBridge                    interface-name=em1
type=bridge                                  type=ethernet
                                             controller=MainBridge
[bridge]                                     port-type=bridge
interface-name=MainBridge
            </pre> 
 <pre><b>A sample configuration for a VLAN:</b>
[connection]
id=VLAN for building 4A
uuid=8ce1c9e0-ce7a-4d2c-aa28-077dda09dd7e
interface-name=VLAN-4A
type=vlan
[vlan]
interface-name=VLAN-4A
parent=eth0
id=4
            </pre> <h2>DETAILS</h2>
<p><i>keyfile</i> plugin variables for the majority of NetworkManager properties have one-to-one mapping. It means a NetworkManager property is stored in the keyfile as a variable of the same name and in the same format. There are several exceptions to this rule, mainly for making keyfile syntax easier for humans. The exceptions handled specially by <i>keyfile</i> plugin are listed below. Refer to <b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5) for all available settings and properties and their description.</p>
<p><b>Name aliases</b>. Some of the NetworkManager setting names are somewhat hard to type or remember. Therefore <i>keyfile</i> introduces aliases that can be used instead of the names.</p>
<p><i>setting name keyfile alias</i></p>
<p>802-3-ethernet = ethernet</p>
<p>802-11-wireless = wifi</p>
<p>802-11-wireless-security = wifi-security</p>
<p><b>Table 1. 802-11-wireless setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>ssid</td> <td> </td> <td>string (or decimal-byte list - obsolete)</td> <td>SSID of Wi-Fi network.<b> Example: </b>ssid=Quick Net</td> </tr> <tr> <td>mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in traditional hex-digits-and-colons notation (e.g. 00:22:68:12:79:A2), or semicolon separated list of 6 bytes (obsolete) (e.g. 0;34;104;18;121;162).</td> </tr> <tr> <td>cloned-mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>Cloned MAC address in traditional hex-digits-and-colons notation (e.g. 00:22:68:12:79:B2), or semicolon separated list of 6 bytes (obsolete) (e.g. 0;34;104;18;121;178).</td> </tr> <tr> <td>mac-address-blacklist</td> <td> </td> <td>list of MACs (separated with semicolons)</td> <td>MAC address blacklist.<b> Example: </b>mac-address-blacklist= 00:22:68:12:79:A6;00:22:68:12:79:78</td> </tr> <tr> <td>mac-address-denylist</td> <td> </td> <td>list of MACs (separated with semicolons)</td> <td>MAC address denylist.<b> Example: </b>mac-address-denylist= 00:22:68:12:79:A6;00:22:68:12:79:78</td> </tr>
</table>

<p><b>Table 2. 802-3-ethernet setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in traditional hex-digits-and-colons notation (e.g. 00:22:68:12:79:A2), or semicolon separated list of 6 bytes (obsolete) (e.g. 0;34;104;18;121;162)</td> </tr> <tr> <td>cloned-mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>Cloned MAC address in traditional hex-digits-and-colons notation (e.g. 00:22:68:12:79:B2), or semicolon separated list of 6 bytes (obsolete) (e.g. 0;34;104;18;121;178).</td> </tr> <tr> <td>mac-address-blacklist</td> <td> </td> <td>list of MACs (separated with semicolons)</td> <td>MAC address blacklist.<b> Example: </b>mac-address-blacklist= 00:22:68:12:79:A6;00:22:68:12:79:78</td> </tr> <tr> <td>mac-address-denylist</td> <td> </td> <td>list of MACs (separated with semicolons)</td> <td>MAC address denylist.<b> Example: </b>mac-address-denylist= 00:22:68:12:79:A6;00:22:68:12:79:78</td> </tr>
</table>

<p><b>Table 3. bridge setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in traditional hex-digits-and-colons notation, or semicolon separated list of 6 decimal bytes (obsolete)<b> Example: </b>mac-address=00:22:68:12:79:A2 mac-address=0;34;104;18;121;162;</td> </tr>
</table>

<p><b>Table 4. connection setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>uuid</td> <td>uuid</td> <td> </td> <td>UUID for the connection profile. When missing, NetworkManager creates the UUID by hashing the connection filename.<b> Example: </b>uuid=7bdbe39a-126c-3f94-ac5e-8f156ed38383</td> </tr>
</table>

<p><b>Table 5. infiniband setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in traditional hex-digits-and-colons notation, or semicolon separated list of 20 decimal bytes (obsolete)<b> Example: </b>mac-address= 80:00:00:6d:fe:80:00:00:00:00:00:00:00:02:55:00:70:33:cf:01</td> </tr>
</table>

<p><b>Table 6. ipv4 setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>dns</td> <td>dns</td> <td>list of DNS IP addresses</td> <td>List of DNS servers.<b> Example: </b>dns=1.2.3.4;8.8.8.8;8.8.4.4;</td> </tr> <tr> <td>addresses</td> <td>address1, address2, ...</td> <td>address/prefix-length[,gateway]</td> <td>Static IPv4 addresses, one address per variable. The variables can also contain the gateway after a comma or semicolon; it is recommended to use the &quot;gateway&quot; variable instead.<b> Example: </b>address1=192.168.100.100/24 address2=10.1.1.5/16 address1=192.168.100.100/24,192.168.100.1</td> </tr> <tr> <td>gateway</td> <td>gateway</td> <td>string</td> <td>Gateway IP address as a string. The gateway can be also specified in one of the &quot;address1&quot;, &quot;address2&quot;, etc. variables after the address, separated by a comma or semicolon (for example &quot;address1=192.168.100.1/24,192.168.100.254&quot;). The value from the &quot;gateway&quot; variable takes precedence over any gateway specified in one of the &quot;address*&quot; variables.<b> Example: </b>gateway=192.168.100.254</td> </tr> <tr> <td>routes</td> <td>route1, route2, ...</td> <td>route/plen[,gateway,metric]</td> <td>List of IP routes.<b> Example: </b>route1=8.8.8.0/24,10.1.1.1,77 route2=7.7.0.0/16</td> </tr> <tr> <td>routes (attributes)</td> <td>route1_options, route2_options, ...</td> <td>key=val[,key=val...]</td> <td>Attributes defined for the routes, if any. The supported attributes are explained in ipv4.routes entry in `man nm-settings-nmcli`.<b> Example: </b>route1_options=mtu=1000,onlink=true</td> </tr> <tr> <td>routing-rules</td> <td>routing-rule1, routing-rule2, ...</td> <td>routing rule string</td> <td>Routing rules as defined with `ip rule add`, but with mandatory fixed priority. The &quot;lookup&quot; and &quot;table&quot; options don't support a table name, only a number.<b> Example: </b>routing-rule1=priority 5 from 192.167.4.0/24 table 45</td> </tr>
</table>

<p><b>Table 7. ipv6 setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>dns</td> <td> </td> <td>list of DNS IP addresses</td> <td>List of DNS servers.<b> Example: </b>dns=2001:4860:4860::8888;2001:4860:4860::8844;</td> </tr> <tr> <td>addresses</td> <td>address1, address2, ...</td> <td>address/plen[,gateway]</td> <td>Static IPv6 addresses, one address per variable. The variables can also contain the gateway after a comma or semicolon; it is recommended to use the &quot;gateway&quot; variable instead.<b> Example: </b>address1=abbe::cafe/96 address2=2001::1234/56 address1=fd01::2000/64;fd01::1</td> </tr> <tr> <td>gateway</td> <td>gateway</td> <td>string</td> <td>Gateway IP address as a string. The gateway can be also specified in one of the &quot;address1&quot;, &quot;address2&quot;, etc. variables after the address, separated by a comma or semicolon (for example &quot;address1=fd01::2000/64;fd01::1&quot;). The value from the &quot;gateway&quot; variable takes precedence over any gateway specified in one of the &quot;address*&quot; variables.<b> Example: </b>gateway=abbe::1</td> </tr> <tr> <td>routes</td> <td>route1, route2, ...</td> <td>route/plen[,gateway,metric]</td> <td>List of IP routes.<b> Example: </b>route1=2001:4860:4860::/64,2620:52:0:2219:222:68ff:fe11:5403</td> </tr> <tr> <td>routes (attributes)</td> <td>route1_options, route2_options, ...</td> <td>key=val[,key=val...]</td> <td>Attributes defined for the routes, if any. The supported attributes are explained in ipv6.routes entry in `man nm-settings-nmcli`.<b> Example: </b>route1_options=mtu=1000,onlink=true</td> </tr> <tr> <td>routing-rules</td> <td>routing-rule1, routing-rule2, ...</td> <td>routing rule string</td> <td>Routing rules as defined with `ip rule add`, but with mandatory fixed priority.<b> Example: </b>routing-rule1=priority 5 from 2001:4860:4860::/64 table 45</td> </tr>
</table>

<p><b>Table 8. serial setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>parity</td> <td> </td> <td>'e', 'o', or 'n'</td> <td>The connection parity; even, odd, or none. Note that older versions of NetworkManager stored this as an integer: 69 ('E') for even, 111 ('o') for odd, or 110 ('n') for none.<b> Example: </b>parity=n</td> </tr>
</table>

<p><b>Table 9. vpn setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>data</td> <td>separate variables named after keys of the dictionary</td> <td> </td> <td>The keys of the data dictionary are used as variable names directly under [vpn] section.<b> Example: </b>remote=ovpn.corp.com cipher=AES-256-CBC username=joe</td> </tr> <tr> <td>secrets</td> <td>separate variables named after keys of the dictionary</td> <td> </td> <td>The keys of the secrets dictionary are used as variable names directly under [vpn-secrets] section.<b> Example: </b>password=Popocatepetl</td> </tr>
</table>

<p><b>Table 10. wifi-p2p setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>peer</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in traditional hex-digits-and-colons notation (e.g. 00:22:68:12:79:A2), or semicolon separated list of 6 bytes (obsolete) (e.g. 0;34;104;18;121;162).</td> </tr>
</table>

<p><b>Table 11. wpan setting (section)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Property</b></td> <td><b>Keyfile Variable</b></td> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>mac-address</td> <td> </td> <td>usual hex-digits-and-colons notation</td> <td>MAC address in hex-digits-and-colons notation (e.g. 76:d8:9b:87:66:60:84:ee).</td> </tr>
</table>
 <h3>Secret flags</h3>
<p>Each secret property in a NetworkManager setting has an associated <br/> <i>flags</i> property that describes how to handle that secret. In the <i>keyfile</i> plugin, the value of <i>-flags</i> variable is a decimal number (0 - 7) defined as a sum of the following values:</p>

<p>•0 - (NM owned) - the system is responsible for providing and storing this secret.</p>

<p>•1 - (agent-owned) - a user-session secret agent is responsible for providing and storing this secret; when it is required, agents will be asked to provide it.</p>

<p>•2 - (not-saved) - this secret should not be saved but should be requested from the user each time it is required.</p>

<p>•4 - (not-required) - in some situations it cannot be automatically determined that a secret is required or not. This flag hints that the secret is not required and should not be requested from the user.</p> <h2>FILES</h2>
<p>/etc/NetworkManager/system-connections/*</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-nm-settings-nmcli/">nm-settings-nmcli</a></b>(5), <b><a href="/docs/linux/man/5-nm-settings-ifcfg-rh/">nm-settings-ifcfg-rh</a></b>(5), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8), <b><a href="/docs/linux/man/5-networkmanager-conf/">NetworkManager.conf</a></b>(5), <b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1), <b><a href="/docs/linux/man/7-nmcli-examples/">nmcli-examples</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GLib key file format</dd>
</dl>
<p>https://developer.gnome.org/glib/stable/glib-Key-value-file-parser.html#glib-Key-value-file-parser.description</p>
