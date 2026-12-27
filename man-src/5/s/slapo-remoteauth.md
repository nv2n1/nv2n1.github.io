---
title: "slapo-remoteauth(5)"
name: "slapo-remoteauth"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-remoteauth/"
description: "slapo-remoteauth – Delegate authentication requests to remote directories, e.g. Active Directory"
---

<p>slapo-remoteauth – Delegate authentication requests to remote directories, e.g. Active Directory</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>remoteauth</b> overlay to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) provides passthrough authentication to remote directory servers, e.g. Active Directory, for LDAP simple bind operations. The local LDAP entry referenced in the bind operation is mapped to its counterpart in the remote directory. An LDAP bind operation is performed against the remote directory and results are returned based on those of the remote operation.</p>
<p>A slapd server configured with the <b>remoteauth</b> overlay handles an authentication request based on the presence of <b>userPassword</b> in the local entry. If the <b>userPassword</b> is present, authentication is performed locally, otherwise the <b>remoteauth</b> overlay performs the authentication request to the configured remote directory server.</p> <h2>CONFIGURATION</h2>
<p>The following options can be applied to the <b>remoteauth</b> overlay within the slapd.conf file. All options should follow the <b>overlay remoteauth</b> directive.</p>

<dl> 
<dt><b>overlay remoteauth</b></dt> 
<dd>This directive adds the <b>remoteauth</b> overlay to the current database, see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details.  </dd> 
<dt><b>remoteauth_dn_attribute &lt;dnattr&gt;</b></dt> 
<dd>Attribute in the local entry that is used to store the bind DN to a remote directory server.  </dd> 
<dt><b>remoteauth_mapping &lt;domain&gt; &lt;hostname|LDAP URI|file:///path/to/list_of_hostnames&gt;</b></dt> 
<dd>For a non-Windows deployment, a domain can be considered as a collection of one or more hosts to which slapd server authentcates against on behalf of authenticating users. For a given domain name, the mapping specifies the target server(s), e.g., Active Directory domain controller(s), to connect to via LDAP. The second argument can be given either as a hostname, an LDAP URI, or a file containing a list of hostnames/URIs, one per line. The hostnames are tried in sequence until the connection succeeds. <p>This option can be provided more than once to provide mapping information for different domains. For example:</p>  <pre>    remoteauth_mapping americas file:///path/to/americas.domain.hosts
    remoteauth_mapping asiapacific file:///path/to/asiapacific.domain.hosts
    remoteauth_mapping emea emeadc1.emea.example.com</pre>  </dd> 
<dt><b>remoteauth_domain_attribute &lt;attr&gt;</b></dt> 
<dd>Attribute in the local entry that specifies the domain name, any text after &quot;\&quot; or &quot;:&quot; is ignored.  </dd> 
<dt><b>remoteauth_default_domain &lt;default domain&gt;</b></dt> 
<dd>Default domain.   </dd> 
<dt><b>remoteauth_default_realm &lt;server&gt;</b></dt> 
<dd>Fallback server to connect to for domains not specified in <b>remoteauth_mapping</b>.  </dd> 
<dt><b>remoteauth_retry_count &lt;num&gt;</b></dt> 
<dd>Number of connection retries attempted. Default is 3.  </dd> 
<dt><b>remoteauth_store &lt;on|off&gt;</b></dt> 
<dd>Whether to store the password in the local entry on successful bind. Default is off.  </dd>
</dl>
<p><b>remoteauth_tls</b> <b>[starttls=yes]</b> <b>[tls_cert=&lt;file&gt;]</b> <b>[tls_key=&lt;file&gt;]</b> <b>[tls_cacert=&lt;file&gt;]</b> <b>[tls_cacertdir=&lt;path&gt;]</b> <b>[tls_reqcert=never|allow|try|demand]</b> <b>[tls_reqsan=never|allow|try|demand]</b> <b>[tls_cipher_suite=&lt;ciphers&gt;]</b> <b>[tls_ecname=&lt;names&gt;]</b> <b>[tls_crlcheck=none|peer|all]</b></p>
<p>Remoteauth specific TLS configuration, see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for more details on each of the parameters and defaults.</p>

<dl> 
<dt><b>remoteauth_tls_peerkey_hash &lt;hostname&gt; &lt;hashname&gt;:&lt;base64 of public key hash&gt;</b></dt> 
<dd>Mapping between remote server hostnames and their public key hashes. Only one mapping per hostname is supported and if any pins are specified, all hosts need to be pinned. If set, pinning is in effect regardless of whether or not certificate name validation is enabled by <b>tls_reqcert</b>.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>A typical example configuration of <b>remoteauth</b> overlay for AD is shown below (as a <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) snippet):</p>

<pre>   database &lt;database&gt;
   #...
   overlay remoteauth
   remoteauth_dn_attribute seeAlso
   remoteauth_domain_attribute associatedDomain
   remoteauth_default_realm americas.example.com
   remoteauth_mapping americas file:///home/ldap/etc/remoteauth.americas
   remoteauth_mapping emea emeadc1.emea.example.com
   remoteauth_tls starttls=yes tls_reqcert=demand tls_cacert=/home/ldap/etc/example-ca.pem
   remoteauth_tls_peerkey_hash ldap.americas.tld sha256:Bxv3MkLoDm6gt/iDfeGNdNNqa5TTpPDdIwvZM/cIgeo=</pre>
<p>Where seeAlso contains the AD bind DN for the user, associatedDomain contains the Windows Domain Id in the form of &lt;NT-domain-name&gt;:&lt;NT-username&gt; in which anything following, including &quot;:&quot;, is ignored.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p>
 <h2>Copyrights</h2>
<p>Copyright 2004-2026 The OpenLDAP Foundation. Portions Copyright 2004-2017 Howard Chu, Symas Corporation. Portions Copyright 2017-2021 Ondřej Kuzník, Symas Corporation. Portions Copyright 2004 Hewlett-Packard Company</p>
