---
title: "sss_seed(8)"
name: "sss_seed"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sss_seed/"
description: "sss_seed – seed the SSSD cache with a user"
---

<p>sss_seed – seed the SSSD cache with a user</p> <h2>SYNOPSIS</h2>
<pre><code>sss_seed [options] -D DOMAIN -n USER</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_seed</b> seeds the SSSD cache with a user entry and temporary password. If a user entry is already present in the SSSD cache then the entry is updated with the temporary password.</p> <h2>OPTIONS</h2>
<p><b>-D</b>,<b>--domain</b> <i>DOMAIN</i></p>
<p>Provide the name of the domain in which the user is a member of. The domain is also used to retrieve user information. The domain must be configured in sssd.conf. The <i>DOMAIN</i> option must be provided. Information retrieved from the domain overrides what is provided in the options.</p>
<p><b>-n</b>,<b>--username</b> <i>USER</i></p>
<p>The username of the entry to be created or modified in the cache. The <i>USER</i> option must be provided.</p>
<p><b>-u</b>,<b>--uid</b> <i>UID</i></p>
<p>Set the UID of the user to <i>UID</i>.</p>
<p><b>-g</b>,<b>--gid</b> <i>GID</i></p>
<p>Set the GID of the user to <i>GID</i>.</p>
<p><b>-c</b>,<b>--gecos</b> <i>COMMENT</i></p>
<p>Any text string describing the user. Often used as the field for the user's full name.</p>
<p><b>-h</b>,<b>--home</b> <i>HOME_DIR</i></p>
<p>Set the home directory of the user to <i>HOME_DIR</i>.</p>
<p><b>-s</b>,<b>--shell</b> <i>SHELL</i></p>
<p>Set the login shell of the user to <i>SHELL</i>.</p>
<p><b>-i</b>,<b>--interactive</b></p>
<p>Interactive mode for entering user information. This option will only prompt for information not provided in the options or retrieved from the domain.</p>
<p><b>-p</b>,<b>--password-file</b> <i>PASS_FILE</i></p>
<p>Specify file to read user's password from. (if not specified password is prompted for)</p>
<p><b>-?</b>,<b>--help</b></p>
<p>Display help message and exit.</p> <h2>NOTES</h2>
<p>The length of the password (or the size of file specified with -p or --password-file option) must be less than or equal to PASS_MAX bytes (64 bytes on systems with no globally-defined PASS_MAX value).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
