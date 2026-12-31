---

title: "sss_ssh_authorizedkeys(1)"
name: "sss_ssh_authorizedkeys"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sss_ssh_authorizedkeys/"
description: "sss_ssh_authorizedkeys – get OpenSSH authorized keys"
---

<p>sss_ssh_authorizedkeys – get OpenSSH authorized keys</p> <h2>SYNOPSIS</h2>
<pre><code>sss_ssh_authorizedkeys [options] USER</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_ssh_authorizedkeys</b> acquires SSH public keys for user <i>USER</i> and outputs them in OpenSSH authorized_keys format (see the “AUTHORIZED_KEYS FILE FORMAT” section of <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) for more information).</p>
<p><b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) can be configured to use <b>sss_ssh_authorizedkeys</b> for public key user authentication if it is compiled with support for “AuthorizedKeysCommand” option. Please refer to the <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5) man page for more details about this option.</p>
<p>If “AuthorizedKeysCommand” is supported, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) can be configured to use it by putting the following directives in <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5):</p>
 <pre>  AuthorizedKeysCommand /usr/bin/sss_ssh_authorizedkeys
  AuthorizedKeysCommandUser nobody</pre>  <h3>KEYS FROM CERTIFICATES</h3>
<p>In addition to the public SSH keys for user <i>USER</i> <b>sss_ssh_authorizedkeys</b> can return public SSH keys derived from the public key of a X.509 certificate as well.</p>
<p>To enable this the “ssh_use_certificate_keys” option must be set to true (default) in the [ssh] section of sssd.conf. If the user entry contains certificates (see “ldap_user_certificate” in <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5) for details) or there is a certificate in an override entry for the user (see <b><a href="/docs/linux/man/8-sss_override/">sss_override</a></b>(8) or <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5) for details) and the certificate is valid SSSD will extract the public key from the certificate and convert it into the format expected by sshd.</p>
<p>Besides “ssh_use_certificate_keys” the options</p>

<p>•ca_db</p>

<p>•p11_child_timeout</p>

<p>•certificate_verification</p>
<p>can be used to control how the certificates are validated (see <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) for details).</p>
<p>The validation is the benefit of using X.509 certificates instead of SSH keys directly because e.g. it gives a better control of the lifetime of the keys. When the ssh client is configured to use the private keys from a Smartcard with the help of a PKCS#11 shared library (see <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) for details) it might be irritating that authentication is still working even if the related X.509 certificate on the Smartcard is already expired because neither <b>ssh</b> nor <b>sshd</b> will look at the certificate at all.</p>
<p>It has to be noted that the derived public SSH key can still be added to the authorized_keys file of the user to bypass the certificate validation if the <b>sshd</b> configuration permits this.</p> <h2>OPTIONS</h2>
<p><b>-d</b>,<b>--domain</b> <i>DOMAIN</i></p>
<p>Search for user public keys in SSSD domain <i>DOMAIN</i>.</p>
<p><b>-?</b>,<b>--help</b></p>
<p>Display help message and exit.</p> <h2>EXIT STATUS</h2>
<p>In case of success, an exit value of 0 is returned. Otherwise, 1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
