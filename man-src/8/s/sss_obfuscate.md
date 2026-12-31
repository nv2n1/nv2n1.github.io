---
title: "sss_obfuscate(8)"
name: "sss_obfuscate"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sss_obfuscate/"
description: "sss_obfuscate – obfuscate a clear text password"
---

<p>sss_obfuscate – obfuscate a clear text password</p> <h2>SYNOPSIS</h2>
<pre><code>sss_obfuscate [options] [PASSWORD]</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_obfuscate</b> converts a given password into human-unreadable format and places it into appropriate domain section of the SSSD config file.</p>
<p>The cleartext password is read from standard input or entered interactively. The obfuscated password is put into “ldap_default_authtok” parameter of a given SSSD domain and the “ldap_default_authtok_type” parameter is set to “obfuscated_password”. Refer to <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5) for more details on these parameters.</p>
<p>Please note that obfuscating the password provides <i>no real security benefit</i> as it is still possible for an attacker to reverse-engineer the password back. Using better authentication mechanisms such as client side certificates or GSSAPI is <i>strongly</i> advised.</p> <h2>OPTIONS</h2>
<p><b>-h</b>,<b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-s</b>,<b>--stdin</b></p>
<p>The password to obfuscate will be read from standard input.</p>
<p><b>-d</b>,<b>--domain</b> <i>DOMAIN</i></p>
<p>The SSSD domain to use the password in. The default name is “default”.</p>
<p><b>-f</b>,<b>--file</b> <i>FILE</i></p>
<p>Read the config file specified by the positional parameter.</p><p>Default: /etc/sssd/sssd.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
