---
title: "sss_ssh_knownhosts(1)"
name: "sss_ssh_knownhosts"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sss_ssh_knownhosts/"
description: "sss_ssh_knownhosts – get OpenSSH known hosts public keys"
---

<p>sss_ssh_knownhosts – get OpenSSH known hosts public keys</p> <h2>SYNOPSIS</h2>
<pre><code>sss_ssh_knownhosts [options] HOST</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_ssh_knownhosts</b> acquires SSH public keys for host <i>HOST</i> and outputs them in OpenSSH known_hosts key format (see the “SSH_KNOWN_HOSTS FILE FORMAT” section of <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) for more information).</p>
<p><b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) can be configured to use <b>sss_ssh_knownhosts</b> for public key host authentication using the “KnownHostsCommand” option:</p>
 <pre>                KnownHostsCommand /usr/bin/sss_ssh_knownhosts %H
            </pre> <p>Please refer to the <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) man page for more details about this option.</p>
<p>This tool requires that SSSD's ssh service is enabled to work properly.</p> <h2>OPTIONS</h2>
<p><b>-d</b>,<b>--domain</b> <i>DOMAIN</i></p>
<p>Search for host public keys in SSSD domain <i>DOMAIN</i>.</p>
<p><b>-o</b>,<b>--only-host-name</b></p>
<p>When the keys retrieved from the backend do not include the hostname, this tool will add the unmodified hostname as provided by the caller. If this flag is set, only the hostname (no port number) will be added to the keys.</p>
<p><b>-?</b>,<b>--help</b></p>
<p>Display help message and exit.</p> <h2>KEY RETRIEVAL</h2>
<p>The key lines retrieved from the backend are expected to respect the key format as decribed in the “SSH_KNOWN_HOSTS FILE FORMAT” section of <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8). However, returning only the keytype and the key itself is tolerated, in which case, the hostname received as parameter will be added before the keytype to output a correctly formatted line. The hostname will be added unmodified or just the hostname (no port number), depending on whether the <b>-o</b>,<b>--only-host-name</b> option was provided.</p>
<p>When the SSH server is listening on a non-default port, the backend MUST provide the hostname including the port number in the correct format and position as part of the key line. For example, the minimal key line would be:</p>
 <pre>                [canonical.host.name]:2222 &lt;keytype&gt; &lt;base64-encoded key&gt;
            </pre>  <h2>EXIT STATUS</h2>
<p>In case of successful execution, even if no key was found for that host or if the ssh responder could not be contacted, 0 is returned. 1 is returned in case of any other error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
