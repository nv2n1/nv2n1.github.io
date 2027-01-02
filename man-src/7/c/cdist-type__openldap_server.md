---
title: "cdist-type__openldap_server(7)"
name: "cdist-type__openldap_server"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__openldap_server/"
description: "cdist-type__openldap_server – Setup an openldap(4) server instance"
---

<p>cdist-type__openldap_server – Setup an openldap(4) server instance</p> <h2>DESCRIPTION</h2>
<p>This type can be used to bootstrap an LDAP environment using openldap as slapd.</p>
<p>It bootstraps the LDAP server with sane defaults and creates and manages the base DN defined by <i>suffix</i>.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>manager-dn</b></dt> 
<dd>The rootdn to set up in the directory. E.g. <i>cn=manager,dc=ungleich,dc=ch</i>. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd> 
<dt><b>manager-password</b></dt> 
<dd>The password for <i>manager-dn</i> in the directory. This will be used to connect to the LDAP server on the first <i>slapd-url</i> with the given <i>manager-dn</i>.</dd> 
<dt><b>manager-password-hash</b></dt> 
<dd>The password for <i>manager-dn</i> in the directory. This should be valid for <i>slapd.conf</i> like <i>{SSHA}qV+mCs3u8Q2sCmUXT4Ybw7MebHTASMyr</i>. Generate e.g. with: <i>slappasswd -s weneedgoodsecurity</i>. See <i>slappasswd(8C)</i>, <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>. TODO: implement this: &lt;http://blog.adamsbros.org/2015/06/09/openldap-ssha-salted-hashes-by-hand/&gt; to derive from the manager-password parameter and ensure idempotency (care with salts). At that point, manager-password-hash should be deprecated and ignored.</dd> 
<dt><b>serverid</b></dt> 
<dd>The server for the directory. E.g. <i>dc=ungleich,dc=ch</i>. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd> 
<dt><b>suffix</b></dt> 
<dd>The suffix for the directory. E.g. <i>dc=ungleich,dc=ch</i>. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd>
</dl><h2>REQUIRED MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>slapd-url</b></dt> 
<dd>A URL for slapd to listen on. Pass once for each URL you want to support, e.g.: <i>--slapd-url ldaps://my.fqdn/ --slapd-url ldap://my.fqdn/</i>. The first instance that is passed will be used as the main URL to connect to this LDAP server See the <i>-h</i> flag in <i>slapd(8C)</i>.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>syncrepl-credentials</b></dt> 
<dd>Only has an effect if <i>replicate</i> is set; required in that case. This secret is shared amongst the hosts that will replicate the directory. Note that each replication server needs this secret and it is saved in plain text in the directory.</dd> 
<dt><b>syncrepl-searchbase</b></dt> 
<dd>Only has an effect if <i>replicate</i> is set; required in that case. The searchbase to use for replication. E.g. <i>dc=ungleich,dc=ch</i>. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd> 
<dt><b>admin-email</b></dt> 
<dd>Passed to <i>cdist-type__letsencrypt_cert</i>; has otherwise no use. Required if using <i>__letsencrypt_cert</i>. Where to send Let's Encrypt emails like &quot;certificate needs renewal&quot;.</dd> 
<dt><b>tls-cipher-suite</b></dt> 
<dd>Setting for TLSCipherSuite. Defaults to <i>NORMAL</i> in a Debian-like OS and <i>HIGH:MEDIUM:+SSLv2</i> on FreeBSD. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd> 
<dt><b>tls-cert</b></dt> 
<dd>If defined, <i>__letsencrypt_cert</i> is not used and this must be the path in the remote hosts to the PEM-encoded TLS certificate. Requires: <i>tls-privkey</i> and <i>tls-ca</i>. Permissions, existence and renewal of these files are left up to the type's user.</dd> 
<dt><b>tls-privkey</b></dt> 
<dd>Required if <i>tls-cert</i> is defined. Path in the remote hosts to the PEM-encoded private key file.</dd> 
<dt><b>tls-ca</b></dt> 
<dd>Required if <i>tls-cert</i> is defined. Path in the remote hosts to the PEM-encoded CA certificate file.</dd> 
<dt><b>extra-config</b></dt> 
<dd>Custom settings to be added in <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>.</dd>
</dl><h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>syncrepl-host</b></dt> 
<dd>Only has an effect if <i>replicate</i> is set; required in that case. Set once per host that will replicate the directory.</dd> 
<dt><b>module</b></dt> 
<dd>LDAP module to load. See <i><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5)</i>. Some dependencies might have to be installed beforehand. Default value is OS-dependent, see manifest.</dd> 
<dt><b>schema</b></dt> 
<dd>Name of LDAP schema to load. Must be the name without extension of a <i>.schema</i> file in slapd's schema directory (usually <i>/etc/slapd/schema</i> or <i>/usr/local/etc/openldap/schema</i>). Example value: <i>inetorgperson</i> The type user must ensure that the schema file is deployed. This defaults to a sensible subset, for details see the type definition.</dd> 
<dt><b>description</b></dt> 
<dd>The description of the base DN passed in the <i>suffix</i> parameter. Defaults to <i>Managed by cdist, do not edit manually.</i></dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>staging</b></dt> 
<dd>Passed to <i>cdist-type__letsencrypt_cert</i>; has otherwise no use. Obtain a test certificate from a staging server.</dd> 
<dt><b>replicate</b></dt> 
<dd>Whether to setup replication or not. If present <i>syncrepl-credentials</i> and <i>syncrepl-host</i> are also required.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Example of a simple server with manual certificate management.
pki_prefix=&quot;/usr/local/etc/pki/realms/ldap.camilion.cloud&quot;
__openldap_server \
    --manager-dn 'cn=manager,dc=camilion,dc=cloud' \
    --manager-password &quot;foo&quot; \
    --manager-password-hash '{SSHA}foo' \
    --serverid 0 \
    --suffix 'dc=camilion,dc=cloud' \
    --slapd-url 'ldaps://ldap.camilion.cloud' \
    --tls-cert &quot;${pki_prefix}/default.crt&quot; \
    --tls-privkey &quot;${pki_prefix}/default.key&quot; \
    --tls-ca &quot;${pki_prefix}/CA.crt&quot;
# The created basedn looks as follows:
#
# dn: dc=camilion,dc=cloud
# objectClass: top
# objectClass: dcObject
# objectClass: organization
# o: Managed by cdist, do not edit manually.
# dc: camilion
#
# Do not change it manually, the type will overwrite your changes.
#
# Changing to a replicated setup is a simple change to something like:
#
# Example for multiple servers with replication and automatic
# Let's Encrypt certificate management through certbot.
id=1
for host in ldap-test1.ungleich.ch ldap-test2.ungleich.ch; do
    echo &quot;__ungleich_ldap \
        --manager-dn 'cn=manager,dc=ungleich,dc=ch' \
        --manager-psasword 'foo' \
        --manager-password-hash '{SSHA}fooo' \
        --serverid '${id}' \
        --suffix 'dc=ungleich,dc=ch' \
        --slapd-url ldap://${host} \
        --searchbase 'dc=ungleich,dc=ch' \
        --syncrepl-credentials 'fooo' \
        --syncrepl-host 'ldap-test1.ungleich.ch' \
        --syncrepl-host 'ldap-test2.ungleich.ch' \
        --description 'Ungleich LDAP server'&quot; \
        --staging \
        | cdist config -i - -v ${host}
    id=$((id + 1))
done
# The created basedn looks as follows:
#
# dn: dc=ungleich,dc=ch
# objectClass: top
# objectClass: dcObject
# objectClass: organization
# o: Ungleich LDAP server
# dc: ungleich
#
# Do not change it manually, the type will overwrite your changes.
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__letsencrypt_cert</b>(7)</p> <h2>AUTHORS</h2>
<p>ungleich &lt;&lt;foss--@--ungleich.ch&gt;&gt; Evilham &lt;&lt;contact--@--evilham.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 ungleich glarus ag. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
