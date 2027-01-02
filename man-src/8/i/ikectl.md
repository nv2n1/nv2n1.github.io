---
title: "ikectl(8)"
name: "ikectl"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ikectl/"
description: "ikectl – control the IKEv2 daemon"
---

<p><code>ikectl</code> – control the IKEv2 daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ikectl</code></td> <td>[<code>-q</code>] [<code>-s</code> <var>socket</var>] <var>command</var> [<var>arg ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ikectl</code> program controls the iked(8) daemon and provides commands to maintain a simple X.509 certificate authority (CA) for IKEv2 peers.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-q</code></dt> 
<dd>Don't ask for confirmation of any default options.</dd> 
<dt><code>-s</code> <var>socket</var></dt> 
<dd>Use <var>socket</var> instead of the default /var/run/iked.sock to communicate with iked(8).</dd>
</dl> <h2>IKED CONTROL COMMANDS</h2>
<p>The following commands are available to control iked(8):</p>
<dl> 
<dt><code>active</code></dt> 
<dd>Set iked(8) to active mode.</dd> 
<dt><code>passive</code></dt> 
<dd>Set iked(8) to passive mode. In passive mode no packets are sent to peers and no connections are initiated by iked(8).</dd> 
<dt><code>couple</code></dt> 
<dd>Load the negotiated security associations (SAs) and flows into the kernel.</dd> 
<dt><code>decouple</code></dt> 
<dd>Unload the negotiated SAs and flows from the kernel. This mode is only useful for testing and debugging.</dd> 
<dt><code>load</code> <var>filename</var></dt> 
<dd>Reload the configuration from the specified file.</dd> 
<dt><code>log brief</code></dt> 
<dd>Disable verbose logging.</dd> 
<dt><code>log verbose</code></dt> 
<dd>Enable verbose logging.</dd> 
<dt><code>monitor</code></dt> 
<dd>Monitor internal messages of the iked(8) subsystems.</dd> 
<dt><code>reload</code></dt> 
<dd>Reload the configuration from the default configuration file.</dd> 
<dt><code>reset all</code></dt> 
<dd>Reset the running state.</dd> 
<dt><code>reset ca</code></dt> 
<dd>Reset the X.509 CA and certificate state.</dd> 
<dt><code>reset policy</code></dt> 
<dd>Flush the configured policies.</dd> 
<dt><code>reset sa</code></dt> 
<dd>Flush the running SAs.</dd> 
<dt><code>reset user</code></dt> 
<dd>Flush the local user database.</dd> 
<dt><code>reset id</code> <var>ikeid</var></dt> 
<dd>Delete all IKE SAs with matching ID.</dd> 
<dt><code>show sa</code></dt> 
<dd>Show internal state of active IKE SAs, Child SAs and IPsec flows.</dd>
</dl> <h2>PKI AND CERTIFICATE AUTHORITY COMMANDS</h2>
<p>In order to use public key based authentication with IKEv2, a public key infrastructure (PKI) has to be set up to create and sign the peer certificates. <code>ikectl</code> includes commands to simplify maintenance of the PKI and to set up a simple certificate authority (CA) for iked(8) and its peers.</p>
<p>The following commands are available to control the CA:</p>
<dl> 
<dt><code>ca</code> <var>name</var> <code>create</code> [<code>password</code> <var>password</var>]</dt> 
<dd>Create a new certificate authority with the specified <var>name</var>. The command will prompt for a CA password unless it is specified with the optional <var>password</var> argument. The password will be saved in a protected file ikeca.passwd in the CA directory and used for subsequent commands.</dd> 
<dt><code>ca</code> <var>name</var> <code>delete</code></dt> 
<dd>Delete the certificate authority with the specified <var>name</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>export</code> [<code>peer</code> <var>peer</var>] [<code>password</code> <var>password</var>]</dt> 
<dd>Export the certificate authority with the specified <var>name</var> into the current directory for transport to other systems. This command will create a compressed tarball called ca.tgz in the local directory and optionally ca.zip if the ‘zip’ tool is installed. The optional <var>peer</var> argument can be used to specify the address or FQDN of the local gateway which will be written into a text file peer.txt and included in the archives.</dd> 
<dt><code>ca</code> <var>name</var> <code>install</code> [<var>path</var>]</dt> 
<dd>Install the certificate and Certificate Revocation List (CRL) for CA <var>name</var> as the currently active CA or into the specified <var>path</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>certificate</code> <var>host</var> <code>create</code> [<code>server</code> | <code>client</code> | <code>ocsp</code>]</dt> 
<dd>Create a private key and certificate for <var>host</var> and sign then with the key of certificate authority with the specified <var>name</var>. <p>The certificate will be valid for client and server authentication by default by setting both flags as the extended key usage in the certificate; this can be restricted using the optional <code>server</code> or <code>client</code> argument. If the <code>ocsp</code> argument is specified the extended key usage will be set for OCSP signing.</p> </dd> 
<dt><code>ca</code> <var>name</var> <code>certificate</code> <var>host</var> <code>delete</code></dt> 
<dd>Deletes the private key and certificates associated with <var>host</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>certificate</code> <var>host</var> <code>export</code> [<code>peer</code> <var>peer</var>] [<code>password</code> <var>password</var>]</dt> 
<dd>Export key files for <var>host</var> of the certificate authority with the specified <var>name</var> into the current directory for transport to other systems. This command will create a compressed tarball host.tgz in the local directory and optionally host.zip if the ‘zip’ tool is installed. The optional <var>peer</var> argument can be used to specify the address or FQDN of the local gateway which will be written into a text file peer.txt and included in the archives.</dd> 
<dt><code>ca</code> <var>name</var> <code>certificate</code> <var>host</var> <code>install</code> [<var>path</var>]</dt> 
<dd>Install the private and public key for <var>host</var> into the active configuration or specified <var>path</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>certificate</code> <var>host</var> <code>revoke</code></dt> 
<dd>Revoke the certificate specified by <var>host</var> and generate a new Certificate Revocation List (CRL).</dd> 
<dt><code>show</code> <code>ca</code> <var>name</var> <code>certificates</code> [<var>host</var>]</dt> 
<dd>Display a listing of certificates associated with CA <var>name</var> or display certificate details if <var>host</var> is specified.</dd> 
<dt><code>ca</code> <var>name</var> <code>key</code> <var>host</var> <code>create</code></dt> 
<dd>Create a private key for <var>host</var> if one does not already exist.</dd> 
<dt><code>ca</code> <var>name</var> <code>key</code> <var>host</var> <code>install</code> [<var>path</var>]</dt> 
<dd>Install the private and public keys for <var>host</var> into the active configuration or specified <var>path</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>key</code> <var>host</var> <code>delete</code></dt> 
<dd>Delete the private key for <var>host</var>.</dd> 
<dt><code>ca</code> <var>name</var> <code>key</code> <var>host</var> <code>import</code> <var>file</var></dt> 
<dd>Source the private key for <var>host</var> from the named <var>file</var>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/iked/</dt> 
<dd>Active configuration.</dd> 
<dt>/etc/ssl/</dt> 
<dd>Directory to store the CA files.</dd> 
<dt>/usr/share/iked/</dt> 
<dd>If this optional directory exists, <code>ikectl</code> will include the contents with the <code>ca export</code> commands.</dd> 
<dt>/var/run/iked.sock</dt> 
<dd>Default UNIX-domain socket used for communication with iked(8).</dd>
</dl> <h2>EXAMPLES</h2>
<p>First create a new certificate authority:</p> <pre># ikectl ca vpn create</pre> <p>Now create the certificates for the VPN peers. The specified hostname, either IP address or FQDN, will be saved in the signed certificate and has to match the IKEv2 identity, or <var>srcid</var>, of the peers:</p> <pre># ikectl ca vpn certificate 10.1.2.3 create
# ikectl ca vpn certificate 10.2.3.4 create
# ikectl ca vpn certificate 10.3.4.5 create</pre> <p>It is possible that the host that was used to create the CA is also one of the VPN peers. In this case you can install the peer and CA certificates locally:</p> <pre># ikectl ca vpn install
# ikectl ca vpn certificate 10.1.2.3 install</pre> <p>Now export the individual host key, the certificate and the CA certificate to each other peer. First run the <code>export</code> command to create tarballs that include the required files:</p> <pre># ikectl ca vpn certificate 10.2.3.4 export
# ikectl ca vpn certificate 10.3.4.5 export</pre> <p>These commands will produce two tarballs <i>10.2.3.4.tgz</i> and <i>10.3.4.5.tgz</i>. Copy these tarballs over to the appropriate peers and extract them to the /etc/iked/ directory:</p> <pre>10.2.3.4# tar -C /etc/iked -xzpf 10.2.3.4.tgz
10.3.4.5# tar -C /etc/iked -xzpf 10.3.4.5.tgz</pre> <p><code>ikectl</code> will also create ‘zip’ archives 10.2.3.4.zip and 10.3.4.5.zip in addition to the tarballs if the zip tool is found in /usr/local/bin/zip. These archives can be exported to peers running Windows and will include the certificates in a format that is supported by the OS. The zip tool can be installed from the OpenBSD packages or ports collection before running the <code>export</code> commands, see packages(7) for more information. For example:</p> <pre># pkg_add zip</pre> <h2>SEE ALSO</h2>
<p>packages(7), iked(8), ssl(8)</p> <h2>HISTORY</h2>
<p>The <code>ikectl</code> program first appeared in OpenBSD 4.8.</p> <h2>AUTHORS</h2>
<p>The <code>ikectl</code> program was written by Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt; and <br/> Jonathan Gray &lt;<a href="mailto:jsg@openbsd.org">jsg@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>For ease of use, the <code>ca</code> commands maintain all peers' private keys on the CA machine. In contrast to a ‘real’ CA, it does not support signing of public keys that have been imported from peers that do not want to expose their private keys to the CA.</p>
