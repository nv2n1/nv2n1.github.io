---
title: "connman-vpn-provider.config(5)"
name: "connman-vpn-provider-config"
section: "5"
letter: "c"
url: "/docs/linux/man/5-connman-vpn-provider-config/"
description: "connection_name.config – ConnMan vpn connection provisioning file"
---

<p>connection_name.config – ConnMan vpn connection provisioning file</p> <h2>SYNOPSIS</h2>
<pre><code>/var/lib/connman-vpn/connection-name.config</code></pre><h2>DESCRIPTION</h2>
<p><i>ConnMan</i>'s vpn connections are configured with so called &quot;<b>provisioning files</b>&quot; which reside under <i>/var/lib/connman-vpn/</i>. The files can be named anything, as long as they contain only printable ascii characters, for example letters, numbers and underscores. The file must end with <b>.config</b>. Each VPN connection requires a provisioning file, but multiple connections can be specified in the same file.</p> <h2>FILE FORMAT</h2>
<p>The configuration file consists of sections (groups) of key-value pairs. Lines beginning with a '#' and blank lines are considered comments. Sections are started by a header line containing the section enclosed in '[' and ']', and ended implicitly by the start of the next section or the end of the file. Each key-value pair must be contained in a section.</p>
<p>Description of sections and available keys follows:</p> <h3>[global]</h3>
<p>This section is optional, and can be used to describe the actual file. The two allowed fields for this section are:</p>
<dl> 
<dt><b>Name=</b><i>name</i></dt> 
<dd>Name of the network.</dd> 
<dt><b>Description=</b><i>description</i></dt> 
<dd>Description of the network.</dd>
</dl> <h3>[provider_*]</h3>
<p>Each provisioned connection must start with a [provider_*] tag, with * replaced by an unique name within the file. The following fields are mandatory:</p>
<dl> 
<dt><b>Type=OpenConnect |<b> OpenVPN </b>|<b> VPNC </b>|<b> L2TP </b>|<b> PPTP</b></b></dt> 
<dd>Specifies the VPN type.</dd> 
<dt><b>Host=</b><i>IP</i></dt> 
<dd>VPN server IP address.</dd> 
<dt><b>Domain=</b><i>domain</i></dt> 
<dd>Domain name for the VPN service.</dd> 
<dt>The following field is optional:</dt> 
 
<dt><b>Networks=</b><i>network</i><b>/</b><i>netmask</i><b>/</b><i>gateway</i><b>[,...]</b></dt> 
<dd>Networks behind the VPN. If all traffic should go through the VPN, this field can be left out. The gateway can be left out. For IPv6 addresses, only the prefix length is accepted as the netmask.</dd>
</dl> <h3>OpenConnect</h3>
<p>The following keys can be used for <b><a href="/docs/linux/man/8-openconnect/">openconnect</a></b>(8) networks:</p>
<dl> 
<dt><b>OpenConnect.ServerCert=</b><i>cert</i></dt> 
<dd>SHA1 fingerprint of the VPN server's certificate.</dd> 
<dt><b>OpenConnect.CACert=</b><i>cert</i></dt> 
<dd>File containing additional CA certificates in addition to the system trusted certificate authorities.</dd> 
<dt><b>OpenConnect.ClientCert=</b><i>cert</i></dt> 
<dd>Client certificate, if needed by web authentication.</dd> 
<dt><b>OpenConnect.MTU=</b><i>mtu</i></dt> 
<dd>Request <i>mtu</i> from the server as the MTU of the tunnel.</dd> 
<dt><b>OpenConnect.Cookie=</b><i>cookie</i></dt> 
<dd>The resulting cookie of the authentication process. As the cookie lifetime can be very limited, it does not usually make sense to add it into the configuration file.</dd> 
<dt><b>OpenConnect.VPNHost=</b><i>host</i></dt> 
<dd>The final VPN server to use after completing the web authentication. Only usable for extremely simple VPN configurations and should normally be set only via the VPN Agent API.</dd>
</dl>
<p>If <b>OpenConnect.Cookie</b>, <b>OpenConnect.VPNHost</b> or <b>OpenConnect.ServerCert</b> are missing, the VPN Agent will be contacted to supply the information.</p> <h3>OpenVPN</h3>
<p>The following keys are mandatory for <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) networks:</p>
<dl> 
<dt><b>OpenVPN.CACert=</b><i>cert</i></dt> 
<dd>Certificate authority file.</dd> 
<dt><b>OpenVPN.Cert=</b><i>cert</i></dt> 
<dd>Local peer's signed certificate.</dd> 
<dt><b>OpenVPN.Cert=</b><i>cert</i></dt> 
<dd>Local peer's signed certificate.</dd> 
<dt><b>OpenVPN.Key=</b><i>key</i></dt> 
<dd>Local peer's private key.</dd> 
<dt>The following keys are optional for <b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) networks:</dt> 
 
<dt><b>OpenVPN.MTU=</b><i>mtu</i></dt> 
<dd>MTU of the tunnel.</dd> 
<dt><b>OpenVPN.NSCertType=client |<b> server</b></b></dt> 
<dd>Peer certificate type, either <b>client</b> or <b>server</b>.</dd> 
<dt><b>OpenVPN.Proto=</b><i>protocol</i></dt> 
<dd>Use <i>protocol</i>.</dd> 
<dt><b>OpenVPN.Port=</b><i>port</i></dt> 
<dd>TCP/UDP port number.</dd> 
<dt><b>OpenVPN.AuthUserPass=true |<b> false</b></b></dt> 
<dd>Authenticate on the server using username/password.</dd> 
<dt><b>OpenVPN.AskPass=</b><i>file</i></dt> 
<dd>Get certificate password from <i>file</i>.</dd> 
<dt><b>OpenVPN.AuthNoCache=true |<b> false</b></b></dt> 
<dd>Don't cache AskPass or AuthUserPass value.</dd> 
<dt><b>OpenVPN.TLSRemote=</b><i>name</i></dt> 
<dd>Accept connections only from a host with X509 name or common name equal to <i>name</i>.</dd> 
<dt><b>OpenVPN.TLSAuth=</b><i>file</i></dt> 
<dd>Use <i>file</i> for HMAC authentication.</dd> 
<dt><b>OpenVPN.TLSAuthDir=</b><i>direction</i></dt> 
<dd>Use <i>direction</i> for HMAC authentication direction.</dd> 
<dt><b>OpenVPN.Cipher=</b><i>cipher</i></dt> 
<dd>Use <i>cipher</i> as the cipher.</dd> 
<dt><b>OpenVPN.Auth=true |<b> false</b></b></dt> 
<dd>Use HMAC authentication.</dd> 
<dt><b>OpenVPN.CompLZO=yes |<b> no </b>|<b> adaptive</b></b></dt> 
<dd>Use fast LZO compression.</dd> 
<dt><b>OpenVPN.RemoteCertTls=client |<b> server</b></b></dt> 
<dd>Require that remote certificate is signed based on RFC3280 TLS rules.</dd> 
<dt><b>OpenVPN.ConfigFile=</b><i>file</i></dt> 
<dd>OpenVPN config file for extra options not supported by the OpenVPN plugin.</dd> 
<dt><b>OpenVPN.DeviceType=</b><i>tun</i><b>|<b></b></b><i><b>tap</b></i></dt> 
<dd>Whether the VPN should use a tun (OSI layer 3) or tap (OSI layer 2) device. Defaults to tun if omitted.</dd>
</dl> <h3>VPNC</h3>
<p>The following key is mandatory for <b><a href="/docs/linux/man/8-vpnc/">vpnc</a></b>(8) networks:</p>
<dl> 
<dt><b>VPNC.IPSec.ID=</b><i>id</i></dt> 
<dd>Group username.</dd> 
<dt>The following keys are optional for <b><a href="/docs/linux/man/8-vpnc/">vpnc</a></b>(8) networks:</dt> 
 
<dt><b>VPNC.IPSec.Secret=</b><i>secret</i></dt> 
<dd>Group password.</dd> 
<dt><b>VPNC.XAuth.Username=</b><i>username</i></dt> 
<dd>Username.</dd> 
<dt><b>VPNC.XAuth.Password=</b><i>password</i></dt> 
<dd>Password.</dd> 
<dt><b>VPNC.IKE.Authmode=</b><i>mode</i></dt> 
<dd>IKE authentication mode.</dd> 
<dt><b>VPNC.IKE.DHGroup=</b><i>group</i></dt> 
<dd>IKE DH group name.</dd> 
<dt><b>VPNC.PFS=</b><i>group</i></dt> 
<dd>Diffie-Hellman group for perfect forward secrecy.</dd> 
<dt><b>VPNC.Domain=</b><i>domain</i></dt> 
<dd>Domain name for authentication.</dd> 
<dt><b>VPNC.Vendor=</b><i>vendor</i></dt> 
<dd>Vendor of the IPSec gateway.</dd> 
<dt><b>VPNC.LocalPort=</b><i>port</i></dt> 
<dd>Local ISAKMP port number to use.</dd> 
<dt><b>VPNC.CiscoPort=</b><i>port</i></dt> 
<dd>Cisco UDP Encapsulation Port.</dd> 
<dt><b>VPNC.AppVersion=</b><i>version</i></dt> 
<dd>Application version to report.</dd> 
<dt><b>VPNC.NATTMode=</b><i>mode</i></dt> 
<dd>NAT-Traversal Method to use.</dd> 
<dt><b>VPNC.DPDTimeout=</b><i>timeout</i></dt> 
<dd>DPD idle timeout.</dd> 
<dt><b>VPNC.SingleDES=true |<b> false</b></b></dt> 
<dd>Enable single DES encryption.</dd> 
<dt><b>VPNC.NoEncryption=true |<b> false</b></b></dt> 
<dd>Enable usage of no encryption for data traffic.</dd> 
<dt><b>VPNC.DeviceType=</b><i>tun</i><b>|<b></b></b><i><b>tap</b></i></dt> 
<dd>Whether the VPN should use a tun (OSI layer 3) or tap (OSI layer 2) device. Defaults to tun if omitted.</dd>
</dl> <h3>L2TP</h3>
<p>The following keys are optional for l2tp (<b>xl2tp.conf</b>(5), <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)) networks:</p>
<dl> 
<dt><b>L2TP.User=</b><i>user</i></dt> 
<dd>L2TP username.</dd> 
<dt><b>L2TP.Password=</b><i>password</i></dt> 
<dd>L2TP password.</dd> 
<dt><b>L2TP.BPS=</b><i>bps</i></dt> 
<dd>Max bandwidth to use.</dd> 
<dt><b>L2TP.TXBPS=</b><i>bps</i></dt> 
<dd>Max transmit bandwidth to use.</dd> 
<dt><b>L2TP.RXBPS=</b><i>bps</i></dt> 
<dd>Max receive bandwidth to use.</dd> 
<dt><b>L2TP.LengthBit=yes |<b> no</b></b></dt> 
<dd>Use length bit.</dd> 
<dt><b>L2TP.Challenge=yes |<b> no</b></b></dt> 
<dd>Use challenge authentication.</dd> 
<dt><b>L2TP.DefaultRoute=</b><i>route</i></dt> 
<dd>Add <i>route</i> to the routing tables.</dd> 
<dt><b>L2TP.FlowBit=yes |<b> no</b></b></dt> 
<dd>Use seq numbers.</dd> 
<dt><b>L2TP.TunnelRWS=</b><i>size</i></dt> 
<dd>Window size.</dd> 
<dt><b>L2TP.Exclusive=yes |<b> no</b></b></dt> 
<dd>Use only one control channel.</dd> 
<dt><b>L2TP.Redial=yes |<b> no</b></b></dt> 
<dd>Redial if disconnected.</dd> 
<dt><b>L2TP.RedialTimeout=</b><i>timeout</i></dt> 
<dd>Redial timeout.</dd> 
<dt><b>L2TP.MaxRedials=</b><i>count</i></dt> 
<dd>Maximum amount of redial tries.</dd> 
<dt><b>L2TP.RequirePAP=yes |<b> no</b></b></dt> 
<dd>Require PAP.</dd> 
<dt><b>L2TP.RequireCHAP=yes |<b> no</b></b></dt> 
<dd>Require CHAP.</dd> 
<dt><b>L2TP.ReqAuth=yes |<b> no</b></b></dt> 
<dd>Require authentication.</dd> 
<dt><b>L2TP.AccessControl=yes |<b> no</b></b></dt> 
<dd>Use access control.</dd> 
<dt><b>L2TP.AuthFile=</b><i>file</i></dt> 
<dd>Authentication file location.</dd> 
<dt><b>L2TP.ListenAddr=</b><i>address</i></dt> 
<dd>Listen address.</dd> 
<dt><b>L2TP.IPSecSaref=yes |<b> no</b></b></dt> 
<dd>Listen address.</dd> 
<dt><b>L2TP.Port=</b><i>port</i></dt> 
<dd>UDP port used.</dd> 
<dt><b>PPPD.EchoFailure=</b><i>count</i></dt> 
<dd>Echo failure count.</dd> 
<dt><b>PPPD.EchoFailure=</b><i>count</i></dt> 
<dd>Dead peer check count.</dd> 
<dt><b>PPPD.EchoInterval=</b><i>interval</i></dt> 
<dd>Dead peer check interval.</dd> 
<dt><b>PPPD.Debug=</b><i>level</i></dt> 
<dd>Debug level.</dd> 
<dt><b>PPPD.RefuseEAP=true |<b> false</b></b></dt> 
<dd>Refuse EAP authentication.</dd> 
<dt><b>PPPD.RefusePAP=true |<b> false</b></b></dt> 
<dd>Refuse PAP authentication.</dd> 
<dt><b>PPPD.RefuseCHAP=true |<b> false</b></b></dt> 
<dd>Refuse CHAP authentication.</dd> 
<dt><b>PPPD.RefuseMSCHAP=true |<b> false</b></b></dt> 
<dd>Refuse MSCHAP authentication.</dd> 
<dt><b>PPPD.RefuseMSCHAP2=true |<b> false</b></b></dt> 
<dd>Refuse MSCHAPv2 authentication.</dd> 
<dt><b>PPPD.NoBSDComp=true |<b> false</b></b></dt> 
<dd>Disable BSD compression.</dd> 
<dt><b>PPPD.NoPcomp=true |<b> false</b></b></dt> 
<dd>Disable protocol compression.</dd> 
<dt><b>PPPD.UseAccomp=true |<b> false</b></b></dt> 
<dd>Disable Access/Control compression.</dd> 
<dt><b>PPPD.NoDeflate=true |<b> false</b></b></dt> 
<dd>Disable deflate compression.</dd> 
<dt><b>PPPD.ReqMPPE=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE.</dd> 
<dt><b>PPPD.ReqMPPE40=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE 40 bit.</dd> 
<dt><b>PPPD.ReqMPPE128=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE 128 bit.</dd> 
<dt><b>PPPD.ReqMPPEStateful=true |<b> false</b></b></dt> 
<dd>Allow MPPE to use stateful mode.</dd> 
<dt><b>PPPD.NoVJ=true |<b> false</b></b></dt> 
<dd>No Van Jacobson compression.</dd>
</dl> <h3>PPTP</h3>
<p>The following keys are optional for <b><a href="/docs/linux/man/8-pptp/">pptp</a></b>(8) (see also <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)) networks:</p>
<dl> 
<dt><b>PPTP.User=</b><i>username</i></dt> 
<dd>Username.</dd> 
<dt><b>PPTP.Password=</b><i>password</i></dt> 
<dd>Password.</dd> 
<dt><b>PPPD.EchoFailure=</b><i>count</i></dt> 
<dd>Echo failure count.</dd> 
<dt><b>PPPD.EchoFailure=</b><i>count</i></dt> 
<dd>Dead peer check count.</dd> 
<dt><b>PPPD.EchoInterval=</b><i>interval</i></dt> 
<dd>Dead peer check interval.</dd> 
<dt><b>PPPD.Debug=</b><i>level</i></dt> 
<dd>Debug level.</dd> 
<dt><b>PPPD.RefuseEAP=true |<b> false</b></b></dt> 
<dd>Refuse EAP authentication.</dd> 
<dt><b>PPPD.RefusePAP=true |<b> false</b></b></dt> 
<dd>Refuse PAP authentication.</dd> 
<dt><b>PPPD.RefuseCHAP=true |<b> false</b></b></dt> 
<dd>Refuse CHAP authentication.</dd> 
<dt><b>PPPD.RefuseMSCHAP=true |<b> false</b></b></dt> 
<dd>Refuse MSCHAP authentication.</dd> 
<dt><b>PPPD.RefuseMSCHAP2=true |<b> false</b></b></dt> 
<dd>Refuse MSCHAPv2 authentication.</dd> 
<dt><b>PPPD.NoBSDComp=true |<b> false</b></b></dt> 
<dd>Disable BSD compression.</dd> 
<dt><b>PPPD.NoPcomp=true |<b> false</b></b></dt> 
<dd>Disable protocol compression.</dd> 
<dt><b>PPPD.UseAccomp=true |<b> false</b></b></dt> 
<dd>Disable Access/Control compression.</dd> 
<dt><b>PPPD.NoDeflate=true |<b> false</b></b></dt> 
<dd>Disable deflate compression.</dd> 
<dt><b>PPPD.ReqMPPE=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE.</dd> 
<dt><b>PPPD.ReqMPPE40=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE 40 bit.</dd> 
<dt><b>PPPD.ReqMPPE128=true |<b> false</b></b></dt> 
<dd>Require the use of MPPE 128 bit.</dd> 
<dt><b>PPPD.ReqMPPEStateful=true |<b> false</b></b></dt> 
<dd>Allow MPPE to use stateful mode.</dd> 
<dt><b>PPPD.NoVJ=true |<b> false</b></b></dt> 
<dd>No Van Jacobson compression.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>This is a configuration file for a VPN providing L2TP, OpenVPN and OpenConnect services. It could, for example, be in the file <b>/var/lib/connman-vpn/example.config.</b></p>

<pre>[global]
Name = Example
Description = Example VPN configuration
[provider_l2tp]
Type = L2TP
Name = Connection to corporate network
Host = 1.2.3.4
Domain = corporate.com
Networks = 10.10.30.0/24
L2TP.User = username
[provider_openconnect]
Type = OpenConnect
Name = Connection to corporate network using Cisco VPN
Host = 7.6.5.4
Domain = corporate.com
Networks = 10.10.20.0/255.255.255.0/10.20.1.5,192.168.99.1/24,2001:db8::1/64
OpenConnect.ServerCert = 263AFAB4CB2E6621D12E90182008AEF44AEFA031
OpenConnect.CACert = /etc/certs/certificate.p12
[provider_openvpn]
Type = OpenVPN
Name = Connection to corporate network using OpenVPN
Host = 3.2.5.6
Domain = my.home.network
OpenVPN.CACert = /etc/certs/cacert.pem
OpenVPN.Cert = /etc/certs/cert.pem
OpenVPN.Key = /etc/certs/cert.key</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-connmanctl/">connmanctl</a></b>(1), <b><a href="/docs/linux/man/8-connman/">connman</a></b>(8), <b>connman-vpn</b>(8)</p>
