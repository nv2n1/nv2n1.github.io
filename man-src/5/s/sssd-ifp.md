---
title: "sssd-ifp(5)"
name: "sssd-ifp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-ifp/"
description: "sssd-ifp – SSSD InfoPipe responder"
---

<p>sssd-ifp – SSSD InfoPipe responder</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration of the InfoPipe responder for <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8). For a detailed syntax reference, refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>The InfoPipe responder provides a public D-Bus interface accessible over the system bus. The interface allows the user to query information about remote users and groups over the system bus.</p> <h3>FIND BY VALID CERTIFICATE</h3>
<p>The following options can be used to control how the certificates are validated when using the FindByValidCertificate() API:</p>

<p>•ca_db</p>

<p>•p11_child_timeout</p>

<p>•certificate_verification</p>
<p>For more details about the options see <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5).</p> <h2>CONFIGURATION OPTIONS</h2>
<p>These options can be used to configure the InfoPipe responder.</p>
<p>allowed_uids (string)</p>
<p>Specifies the comma-separated list of UID values or user names that are allowed to access the InfoPipe responder. User names are resolved to UIDs at startup.</p><p>Default: 0 (only the root user is allowed to access the InfoPipe responder)</p>
<p>Please note that although the UID 0 is used as the default it will be overwritten with this option. If you still want to allow the root user to access the InfoPipe responder, which would be the typical case, you have to add 0 to the list of allowed UIDs as well.</p> <p>user_attributes (string)</p>
<p>Specifies the comma-separated list of white or blacklisted attributes. This option only applies to the “Users” interface. The deprecated “GetUserAttr” interface does not utilize this option, it allows any attribute requested.</p><p>By default, the InfoPipe responder `/Users` interface only allows the default set of POSIX attributes to be requested. This set is the same as returned by <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and includes:</p>
<p>name</p>
<p>user's login name</p>
<p>uidNumber</p>
<p>user ID</p>
<p>gidNumber</p>
<p>primary group ID</p>
<p>gecos</p>
<p>user information, typically full name</p>
<p>homeDirectory</p>
<p>home directory</p>
<p>loginShell</p>
<p>user shell</p>
<p>It is possible to add another attribute to this set by using “+attr_name” or explicitly remove an attribute using “-attr_name”. Added attributes will be made available in the “extraAttributes” array. For example, to allow “telephoneNumber” but deny “loginShell”, you would use the following configuration:</p>
 <pre>user_attributes = +telephoneNumber, -loginShell
                        </pre> <p>Default: not set. Only the default set of POSIX attributes is allowed.</p> <p>wildcard_limit (integer)</p>
<p>Specifies an upper limit on the number of entries that are downloaded during a wildcard lookup that overrides caller-supplied limit.</p><p>Default: 0 (let the caller set an upper limit)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
