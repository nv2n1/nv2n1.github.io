---
title: "ovn-controller-vtep(8)"
name: "ovn-controller-vtep"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-controller-vtep/"
description: "ovn-controller-vtep – Open Virtual Network local controller for vtep enabled physical switches."
---

<p>ovn-controller-vtep – Open Virtual Network local controller for vtep enabled physical switches.</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-controller-vtep [options] [--vtep-db=vtep-database] [--ovnsb-db=ovnsb-database]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovn-controller-vtep</b> is the local controller daemon in OVN, the Open Virtual Network, for VTEP enabled physical switches. It connects up to the OVN Southbound database (see <b>ovn-sb</b>(5)) over the OVSDB protocol, and down to the VTEP database (see <b><a href="/docs/linux/man/5-vtep/">vtep</a></b>(5)) over the OVSDB protocol.</p> <h3>PKI Options</h3>
<p>PKI configuration is required in order to use SSL/TLS for the connections to the VTEP and Southbound databases.</p> <dl> 
<dt><b>-p</b> <i>privkey.pem</i></dt> 
<dd></dd> 
<dt><b>--private-key=</b><i>privkey.pem</i></dt> 
<dd>Specifies a PEM file containing the private key used as identity for outgoing SSL/TLS connections.</dd> 
<dt><b>-c</b> <i>cert.pem</i></dt> 
<dd></dd> 
<dt><b>--certificate=</b><i>cert.pem</i></dt> 
<dd>Specifies a PEM file containing a certificate that certifies the private key specified on <b>-p</b> or <b>--private-key</b> to be trustworthy. The certificate must be signed by the certificate authority (CA) that the peer in SSL/TLS connections will use to verify it.</dd> 
<dt><b>-C</b> <i>cacert.pem</i></dt> 
<dd></dd> 
<dt><b>--ca-cert=</b><i>cacert.pem</i></dt> 
<dd>Specifies a PEM file containing the CA certificate for verifying certificates presented to this program by SSL/TLS peers. (This may be the same certificate that SSL/TLS peers use to verify the certificate specified on <b>-c</b> or <b>--certificate</b>, or it may be a different one, depending on the PKI design in use.)</dd> 
<dt><b>-C none</b></dt> 
<dd></dd> 
<dt><b>--ca-cert=none</b></dt> 
<dd>Disables verification of certificates presented by SSL/TLS peers. This introduces a security risk, because it means that certificates cannot be verified to be those of known trusted hosts.</dd> 
<dt><b>--ssl-server-name=</b><i>servername</i></dt> 
<dd>Specifies the server name to use for TLS Server Name Indication (SNI). By default, the hostname from the connection string is used for SNI. This option allows overriding the SNI hostname, which is useful when connecting through proxies or service meshes where the connection endpoint differs from the intended server name.</dd>
</dl> <dl> 
<dt><b>--bootstrap-ca-cert=</b><i>cacert.pem</i></dt> 
<dd>When <i>cacert.pem</i> exists, this option has the same effect as <b>-C</b> or <b>--ca-cert</b>. If it does not exist, then the executable will attempt to obtain the CA certificate from the SSL/TLS peer on its first SSL/TLS connection and save it to the named PEM file. If it is successful, it will immediately drop the connection and reconnect, and from then on all SSL/TLS connections must be authenticated by a certificate signed by the CA certificate thus obtained.</dd>
<dd>This option exposes the SSL/TLS connection to a man-in-the-middle attack obtaining the initial CA certificate, but it may be useful for bootstrapping.</dd> 
 
<dd>This option is only useful if the SSL/TLS peer sends its CA certificate as part of the SSL/TLS certificate chain. SSL/TLS protocols do not require the server to send the CA certificate.</dd> 
 
<dd>This option is mutually exclusive with <b>-C</b> and <b>--ca-cert</b>.</dd></dl> <dl> 
<dt><b>--peer-ca-cert=</b><i>peer-cacert.pem</i></dt> 
<dd>Specifies a PEM file that contains one or more additional certificates to send to SSL/TLS peers. <i>peer-cacert.pem</i> should be the CA certificate used to sign the program’s own certificate, that is, the certificate specified on <b>-c</b> or <b>--certificate</b>. If the program’s certificate is self-signed, then <b>--certificate</b> and <b>--peer-ca-cert</b> should specify the same file.</dd>
<dd>This option is not useful in normal operation, because the SSL/TLS peer must already have the CA certificate for the peer to have any confidence in the program’s identity. However, this offers a way for a new installation to bootstrap the CA certificate on its first SSL/TLS connection.</dd></dl> <h3>Other Options</h3>
<dl> 
<dt><b>--unixctl=</b><i>socket</i><b></b></dt> 
<dd>Sets the name of the control socket on which <b></b><i>program</i><b></b> listens for runtime management commands (see <i>RUNTIME MANAGEMENT COMMANDS,</i> below). If <i>socket</i> does not begin with <b>/</b>, it is interpreted as relative to <b></b>. If <b>--unixctl</b> is not used at all, the default socket is <b>/</b><i>program</i><b>.</b><i>pid</i><b>.ctl</b>, where <i>pid</i> is <b></b><i>program</i><b></b>’s process ID.</dd>
<dd>Specifying <b>none</b> for <i>socket</i> disables the control socket feature.</dd></dl>

<p><i>
</i></p>
<dl> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>ovn-controller-vtep</b> retrieves its configuration information from both the ovnsb and the vtep database. If the database locations are not given from command line, the default is the <b>db.sock</b> in local OVSDB’s ’run’ directory. The database location must take one of the following forms:</p> <dl> 
<dt>•</dt> 
<dd><b>ssl:</b><i>host</i><b>:</b><i>port</i><b></b></dd>
<dd>The specified SSL/TLS <i>port</i> on the give <i>host</i>, which can either be a DNS name (if built with unbound library) or an IP address (IPv4 or IPv6). If <i>host</i> is an IPv6 address, then wrap <i>host</i> with square brackets, e.g.: <b>ssl:[::1]:6640</b>. The <b>--private-key</b>, <b>--certificate</b> and either of <b>--ca-cert</b> or <b>--bootstrap-ca-cert</b> options are mandatory when this form is used.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>tcp:</b><i>host</i><b>:</b><i>port</i><b></b></dd>
<dd>Connect to the given TCP <i>port</i> on <i>host</i>, where <i>host</i> can be a DNS name (if built with unbound library) or IP address (IPv4 or IPv6). If <i>host</i> is an IPv6 address, then wrap <i>host</i> with square brackets, e.g.: <b>tcp:[::1]:6640</b>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>unix:</b><i>file</i><b></b></dd>
<dd>Connect to the Unix domain server socket named <i>file</i>.</dd></dl> <p><b>ovn-controller-vtep</b> assumes it gets configuration information from the following keys in the <b>Global</b> table of the connected <b>hardware_vtep</b> database:</p>
 <dl> 
<dt><b>other_config:ovn-match-northd-version</b></dt> 
<dd>The boolean flag indicates if <b>ovn-controller-vtep</b> needs to check <b>ovn-northd</b> version. If this flag is set to true and the <b>ovn-northd’s</b> version (reported in the Southbound database) doesn’t match with the <b>ovn-controller-vtep’s</b> internal version, then it will stop processing the southbound and connected <b>hardware_vtep</b> database changes. The default value is considered false if this option is not defined.</dd> 
<dt><b>other_config:ovn-remote-probe-interval</b></dt> 
<dd>The inactivity probe interval of the connection to the OVN Southbound database, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd>
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd></dl>
