---
title: "vpnc-disconnect(8)"
name: "vpnc-disconnect"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vpnc-disconnect/"
description: "vpnc – client for Cisco VPN3000 Concentrator, IOS and PIX"
---

<p>vpnc – client for Cisco VPN3000 Concentrator, IOS and PIX</p> <h2>SYNOPSIS</h2>
<pre><code>vpnc [--version] [--print-config] [--help] [--long-help] [options] [config files]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vpnc</b> and <b>vpnc-disconnect</b> commands.</p>
<p><b>vpnc</b> is a VPN client for the Cisco 3000 VPN Concentrator, creating a IPSec-like connection as a tunneling network device for the local system. It uses the TUN/TAP driver in Linux kernel 2.4 and above and device tun(4) on BSD. The created connection is presented as a tunneling network device to the local system.</p>
<p>OBLIGATORY WARNING: the most used configuration (XAUTH authentication with pre-shared keys and password authentication) is insecure by design, be aware of this fact when you use vpnc to exchange sensitive data like passwords!</p>
<p>The vpnc daemon by itself does not set any routes, but it calls <b>vpnc-script</b> to do this job. <b>vpnc-script</b> displays a connect banner. If the concentrator supplies a network list for split-tunneling these networks are added to the routing table. Otherwise the default-route will be modified to point to the tunnel. Further a host route to the concentrator is added in the later case. If the client host needs DHCP, care must be taken to add another host route to the DHCP-Server around the tunnel.</p>
<p>The <b>vpnc-disconnect</b> command is used to terminate the connection previously created by <b>vpnc</b> and restore the previous routing configuration.</p>
 <h2>CONFIGURATION</h2>
<p>The daemon reads configuration data from the following places:</p>
<ul> <li>command line options</li> <li>config file(s) specified on the command line</li> <li>/etc/vpnc/default.conf</li> <li>/etc/vpnc.conf</li> <li>prompting the user if not found above  </li>
</ul>
<p>vpnc can parse options and <b>configuration files</b> in any order. However the first place to set an option wins. configuration filenames which do not contain a / will be searched at <b>/etc/vpnc/&lt;filename&gt;</b> and <b>/etc/vpnc/&lt;filename&gt;.conf.</b> Otherwise <b>&lt;filename&gt;</b> and <b>&lt;filename&gt;.conf</b> will be used. If no configuration file is specified on the command-line at all, both <b>/etc/vpnc/default.conf</b> and <b>/etc/vpnc.conf</b> will be loaded.</p>

<p>Additionally, if the configuration file &quot;-&quot; is specified on the command-line vpnc will read configuration from stdin. The configuration is parsed and the connection proceeds when stdin is closed or the special character CEOT (CTRL-D) is read.</p>
 <h2>OPTIONS</h2>
<p>The program options can be either given as arguments (but not all of them for security reasons) or be stored in a configuration file.</p>

<dl> 
<dt><b>--gateway</b><i> &lt;ip/hostname&gt;</i></dt> 
<dd>IP/name of your IPSec gateway</dd>
</dl>
<p>conf-variable: <b>IPSec gateway</b><i> &lt;ip/hostname&gt;</i></p>

<dl> 
<dt><b>--id</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>your group name</dd>
</dl>
<p>conf-variable: <b>IPSec ID</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>--secret</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>your group password (cleartext)</dd>
</dl>
<p>conf-variable: <b>IPSec secret</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>(configfile only option)</b></dt> 
<dd>your group password (obfuscated)</dd>
</dl>
<p>conf-variable: <b>IPSec obfuscated secret</b><i> &lt;hex string&gt;</i></p>

<dl> 
<dt><b>--username</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>your username</dd>
</dl>
<p>conf-variable: <b>Xauth username</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>--password</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>your password (cleartext)</dd>
</dl>
<p>conf-variable: <b>Xauth password</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>(configfile only option)</b></dt> 
<dd>your password (obfuscated)</dd>
</dl>
<p>conf-variable: <b>Xauth obfuscated password</b><i> &lt;hex string&gt;</i></p>

<dl> 
<dt><b>--domain</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>(NT-) Domain name for authentication</dd>
</dl>
<p>conf-variable: <b>Domain</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>--xauth-inter</b></dt> 
<dd>enable interactive extended authentication (for challenge response auth)</dd>
</dl>
<p>conf-variable: <b>Xauth interactive</b></p>

<dl> 
<dt><b>--vendor</b><i> &lt;cisco/netscreen/fortigate&gt;</i></dt> 
<dd>vendor of your IPSec gateway</dd>
<dd>Default: cisco</dd></dl>
<p>conf-variable: <b>Vendor</b><i> &lt;cisco/netscreen/fortigate&gt;</i></p>

<dl> 
<dt><b>--natt-mode</b><i> &lt;natt/none/force-natt/cisco-udp&gt;</i></dt> 
<dd>Which NAT-Traversal Method to use:</dd>
</dl> <ul> <li>natt -- NAT-T as defined in RFC3947</li> <li>none -- disable use of any NAT-T method</li> <li>force-natt -- always use NAT-T encapsulation even without presence of a NAT device (useful if the OS captures all ESP traffic)</li> <li>cisco-udp -- Cisco proprietary UDP encapsulation, commonly over Port 10000</li>
</ul> <dl> 
 
<dd>Note: cisco-tcp encapsulation is not yet supported</dd> 
 
<dd>Default: natt</dd>
</dl>
<p>conf-variable: <b>NAT Traversal Mode</b><i> &lt;natt/none/force-natt/cisco-udp&gt;</i></p>

<dl> 
<dt><b>--script</b><i> &lt;command&gt;</i></dt> 
<dd>command is executed using system() to configure the interface, routing and so on. Device name, IP, etc. are passed using environment variables, see README. This script is executed right after ISAKMP is done, but before tunneling is enabled. It is called when vpnc terminates, too</dd>
<dd>Default: /usr/share/vpnc-scripts/vpnc-script</dd></dl>
<p>conf-variable: <b>Script</b><i> &lt;command&gt;</i></p>

<dl> 
<dt><b>--dh</b><i> &lt;dh1/dh2/dh5/dh14/dh15/dh16/dh17/dh18&gt;</i></dt> 
<dd>name of the IKE DH Group</dd>
<dd>Default: dh2</dd></dl>
<p>conf-variable: <b>IKE DH Group</b><i> &lt;dh1/dh2/dh5/dh14/dh15/dh16/dh17/dh18&gt;</i></p>

<dl> 
<dt><b>--pfs</b><i> &lt;nopfs/dh1/dh2/dh5/dh14/dh15/dh16/dh17/dh18/server&gt;</i></dt> 
<dd>Diffie-Hellman group to use for PFS</dd>
<dd>Default: server</dd></dl>
<p>conf-variable: <b>Perfect Forward Secrecy</b><i> &lt;nopfs/dh1/dh2/dh5/dh14/dh15/dh16/dh17/dh18/server&gt;</i></p>

<dl> 
<dt><b>--enable-1des</b></dt> 
<dd>Deprecated: Please use --enable-weak-encryption instead.</dd>
</dl>
<p>conf-variable: <b>Enable Single DES</b></p>

<dl> 
<dt><b>--enable-weak-encryption</b></dt> 
<dd>enables weak encryption methods (such as DES, 3DES)</dd>
</dl>
<p>conf-variable: <b>Enable weak encryption</b></p>

<dl> 
<dt><b>--enable-no-encryption</b></dt> 
<dd>enables using no encryption for data traffic (key exchanged must be encrypted)</dd>
</dl>
<p>conf-variable: <b>Enable no encryption</b></p>

<dl> 
<dt><b>--enable-weak-authentication</b></dt> 
<dd>enables weak authentication methods (such as MD5)</dd>
</dl>
<p>conf-variable: <b>Enable weak authentication</b></p>

<dl> 
<dt><b>--application-version</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>Application Version to report. Note: Default string is generated at runtime.</dd>
<dd>Default: Cisco Systems VPN Client 0.5.3+git20260629-1:Linux</dd></dl>
<p>conf-variable: <b>Application version</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>--ifname</b><i> &lt;ASCII string&gt;</i></dt> 
<dd>visible name of the TUN/TAP interface</dd>
</dl>
<p>conf-variable: <b>Interface name</b><i> &lt;ASCII string&gt;</i></p>

<dl> 
<dt><b>--ifmode</b><i> &lt;tun/tap&gt;</i></dt> 
<dd>mode of TUN/TAP interface:</dd>
</dl> <ul> <li>tun: virtual point to point interface (default)</li> <li>tap: virtual ethernet interface</li>
</ul> <dl> 
 
<dd>Default: tun</dd>
</dl>
<p>conf-variable: <b>Interface mode</b><i> &lt;tun/tap&gt;</i></p>

<dl> 
<dt><b>--ifmtu</b><i> &lt;0-65535&gt;</i></dt> 

<dd>Set MTU for TUN/TAP interface (default 0 == automatic detect)</dd></dl>
<p>conf-variable: <b>Interface MTU</b><i> &lt;0-65535&gt;</i></p>

<dl> 
<dt><b>--debug</b><i> &lt;0/1/2/3/99&gt;</i></dt> 
<dd>Show verbose debug messages</dd>
</dl> <ul> <li> <br/> 0: Do not print debug information.</li> <li> <br/> 1: Print minimal debug information.</li> <li> <br/> 2: Show statemachine and packet/payload type information.</li> <li> <br/> 3: Dump everything excluding authentication data.</li> <li>99: Dump everything INCLUDING AUTHENTICATION data (e.g. PASSWORDS).</li>
</ul> <p>conf-variable: <b>Debug</b><i> &lt;0/1/2/3/99&gt;</i></p>

<dl> 
<dt><b>--no-detach</b></dt> 

<dd>Don't detach from the console after login</dd></dl>
<p>conf-variable: <b>No Detach</b></p>

<dl> 
<dt><b>--pid-file</b><i> &lt;filename&gt;</i></dt> 
<dd>store the pid of background process in &lt;filename&gt;</dd>
<dd>Default: /run/vpnc.pid</dd></dl>
<p>conf-variable: <b>Pidfile</b><i> &lt;filename&gt;</i></p>

<dl> 
<dt><b>--local-addr</b><i> &lt;ip/hostname&gt;</i></dt> 
<dd>local IP to use for ISAKMP / ESP / ... (0.0.0.0 == automatically assign)</dd>
<dd>Default: 0.0.0.0</dd></dl>
<p>conf-variable: <b>Local Addr</b><i> &lt;ip/hostname&gt;</i></p>

<dl> 
<dt><b>--local-port</b><i> &lt;0-65535&gt;</i></dt> 
<dd>local ISAKMP port number to use (0 == use random port)</dd>
<dd>Default: 500</dd></dl>
<p>conf-variable: <b>Local Port</b><i> &lt;0-65535&gt;</i></p>

<dl> 
<dt><b>--udp-port</b><i> &lt;0-65535&gt;</i></dt> 
<dd>Local UDP port number to use (0 == use random port). This is only relevant if cisco-udp nat-traversal is used. This is the _local_ port, the remote udp port is discovered automatically. It is especially not the cisco-tcp port.</dd>
<dd>Default: 10000</dd></dl>
<p>conf-variable: <b>Cisco UDP Encapsulation Port</b><i> &lt;0-65535&gt;</i></p>

<dl> 
<dt><b>--dpd-idle</b><i> &lt;0,10-86400&gt;</i></dt> 
<dd>Send DPD packet after not receiving anything for &lt;idle&gt; seconds. Use 0 to disable DPD completely (both ways).</dd>
<dd>Default: 600</dd></dl>
<p>conf-variable: <b>DPD idle timeout (our side)</b><i> &lt;0,10-86400&gt;</i></p>

<dl> 
<dt><b>--non-inter</b></dt> 
<dd>Don't ask anything, exit on missing options</dd>
</dl>
<p>conf-variable: <b>Noninteractive</b></p>

<dl> 
<dt><b>--auth-mode</b><i> &lt;psk/cert/hybrid&gt;</i></dt> 
<dd>Authentication mode:</dd>
</dl> <ul> <li>psk: pre-shared key (default)</li> <li>cert: server + client certificate (not implemented yet)</li> <li>hybrid: server certificate + xauth (if built with openssl support)</li>
</ul> <dl> 
 
<dd>Default: psk</dd>
</dl>
<p>conf-variable: <b>IKE Authmode</b><i> &lt;psk/cert/hybrid&gt;</i></p>

<dl> 
<dt><b>--ca-file</b><i> &lt;filename&gt;</i></dt> 

<dd>filename and path to the CA-PEM-File</dd></dl>
<p>conf-variable: <b>CA-File</b><i> &lt;filename&gt;</i></p>

<dl> 
<dt><b>--ca-dir</b><i> &lt;directory&gt;</i></dt> 
<dd>path of the trusted CA-Directory</dd>
<dd>Default: /etc/ssl/certs</dd></dl>
<p>conf-variable: <b>CA-Dir</b><i> &lt;directory&gt;</i></p>

<dl> 
<dt><b>--target-network</b><i> &lt;target network/netmask&gt;</i></dt> 
<dd>Target network in dotted decimal or CIDR notation</dd>
<dd>Default: 0.0.0.0/0.0.0.0</dd></dl>
<p>conf-variable: <b>IPSEC target network</b><i> &lt;target network/netmask&gt;</i></p>

<dl> 
<dt><b>--password-helper</b><i> &lt;executable&gt;</i></dt> 
<dd>path to password program or helper name</dd>
</dl>
<p>conf-variable: <b>Password helper</b><i> &lt;executable&gt;</i></p>

<p><b>--print-config</b></p>
<dl> 
 
<dd>Prints your configuration; output can be used as vpnc.conf  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/vpnc.conf</i> <i>/etc/vpnc/default.conf</i></p>
<p>The default configuration file. You can specify the same config directives as with command line options and additionally <b>IPSec secret</b> and <b>Xauth password</b> both supplying a cleartext password. Scrambled passwords from the Cisco configuration profiles can be used with <b>IPSec obfuscated secret</b> and <b>Xauth obfuscated password.</b></p><p>See <b>EXAMPLES</b> for further details.</p> <p><i>/etc/vpnc/*.conf</i></p>
<p>vpnc will read configuration files in this directory when the config filename (with or without .conf) is specified on the command line.</p>

 <h2>EXAMPLES</h2>
<p>This is an example vpnc.conf with pre-shared keys:</p>

<p>IPSec gateway vpn.example.com</p><p>IPSec ID ExampleVpnPSK</p>
<p>IKE Authmode psk</p>
<p>IPSec secret PskS3cret!</p>
<p>Xauth username user@example.com</p>
<p>Xauth password USecr3t</p> <p>And another one with hybrid authentication (requires that vpnc was built with openssl support):</p>

<p>IPSec gateway vpn.example.com</p><p>IPSec ID ExampleVpnHybrid</p>
<p>IKE Authmode hybrid</p>
<p>CA-Dir /etc/vpnc</p>
<p><b>or</b></p>
<p>CA-File /etc/vpnc/vpn-example-com.pem</p>
<p>IPSec secret HybS3cret?</p>
<p>Xauth username user@example.com</p>
<p>Xauth password 123456</p> <p>The lines begin with a keyword (no leading spaces!). The values start exactly one space after the keywords, and run to the end of line. This lets you put any kind of weird character (except CR, LF and NUL) in your strings, but it does mean you can't add comments after a string, or spaces before them.</p>
<p>In case the the <b>CA-Dir</b> option is used, your certificate needs to be named something like 722d15bd.X, where X is a manually assigned number to make sure that files with colliding hashes have different names. The number can be derived from the certificate file itself:</p>
<p>openssl x509 -subject_hash -noout -in /etc/vpnc/vpn-example-com.pem</p>
<p>See also the <b>--print-config</b> option to generate a config file, and the example file in the package documentation directory where more advanced usage is demonstrated.</p>
<p>Advanced features like manual setting of multiple target routes and disabling /etc/resolv.conf rewriting is documented in the README of the vpnc package.</p>

 <h2>AUTHOR</h2>
<p>This man-page has been written by Eduard Bloch &lt;blade(at)debian.org&gt; and Christian Lackas &lt;delta(at)lackas.net&gt;, based on vpnc README by Maurice Massar &lt;vpnc(at)unix-ag.uni-kl.de&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcf2vpnc/">pcf2vpnc</a></b>(1), <b><a href="/docs/linux/man/1-cisco-decrypt/">cisco-decrypt</a></b>(1), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b>route</b>(1), <b>http://www.unix-ag.uni-kl.de/~massar/vpnc/</b></p>
