---
title: "sssd-idp(5)"
name: "sssd-idp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-idp/"
description: "sssd-idp – SSSD IdP provider"
---

<p>sssd-idp – SSSD IdP provider</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration of the IdP provider for <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8). For a detailed syntax reference, refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>The IdP provider is a back end used to connect to an OAuth 2.0 and REST based identity provider (IdP). Since products might have individual implementation of the REST API for looking up user and group attributes dedicated code might be required, see the “idp_type” option for details.</p>
<p>IdPs typically do not provide POSIX attributes like e.g. user Id (UID) or home directory. SSSD's IdP provider will autogenerate the needed attributes. The default algorithm to generate user IDs (UIDs) and group IDs (GIDs) aims to create reproducible IDs on different systems. As a drawback it might happen that the algorithm assigns the same ID to different objects and only the first one requested via SSSD will be available.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>Refer to the section “DOMAIN SECTIONS” of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for details on the configuration of an SSSD domain.</p>
<p>idp_type (string)</p>
<p>Required option that specifies the IdP product. Currently Entra ID (entra_id) and Keycloak (keycloak) are supported.</p><p>Depending on the IdP product additional platform specific options might follow the name separated by a colon (:). E.g. for Keycloak the base URI for the user and group REST API must be given. For Entra ID this is not needed because there is a generic endpoint for all tenants.</p>
<p>Default: Not set (Required)</p> <p>idp_client_id (string)</p>
<p>ID of the IdP client used by SSSD to authenticate users and as a client to lookup user and group attributes. This client must offer device authorization according to RFC-8628 and must have permissions to search and read user and group attributes.</p><p>Default: Not set (Required)</p> <p>idp_client_secret (string)</p>
<p>Password of the IdP client. The password is required for the id_provider. If only used as auth_provider it depends on the server side configuration if it is required or not.</p><p>Default: Not set</p> <p>idp_token_endpoint (string)</p>
<p>IdP endpoint for requesting access tokens.</p><p>Default: Not set (Required)</p> <p>idp_device_auth_endpoint (string)</p>
<p>IdP endpoint for device authorization according to RFC-8628. This is required for user authentication.</p><p>Default: Not set</p> <p>idp_userinfo_endpoint (string)</p>
<p>IdP userinfo endpoint to request user attributes after a successful authentication of the user. Required for authentication.</p><p>Default: Not set</p> <p>idp_id_scope (string)</p>
<p>Scope required for looking up user and group attributes with the REST API. The scopes are used by the server to determine which attributes/claims are returned to the caller.</p><p>Default: Not set</p> <p>idp_auth_scope (string)</p>
<p>Scope required during authentication. The scopes are used by the server to determine which attributes/claims are returned to the caller.</p><p>Currently the tokens returned during user authentication are not used for other purposes hence the only important claim is the subject identifier 'sub' which is used to check if the authenticated user is the one trying to log in. This might change in future.</p>
<p>Default: Not set</p> <p>idp_request_timeout (integer)</p>
<p>Timeout in seconds for an individual request to the IdP.</p><p>Default: 10</p> <p>idmap_range_min (integer)</p>
<p>Specifies the lower (inclusive) bound of the range of POSIX IDs to use for mapping IdP users and group to POSIX IDs. It is the first POSIX ID which can be used for the mapping.</p><p>The interval between “idmap_range_min” and “idmap_range_max” will be split into smaller ranges of size “idmap_range_size” which will be used by an individual IdP domain.</p>
<p>Default: 200000</p> <p>idmap_range_max (integer)</p>
<p>Specifies the upper (exclusive) bound of the range of POSIX IDs to use for mapping IdP users and groups to POSIX IDs. It is the first POSIX ID which will not be used for POSIX ID-mapping anymore.</p><p>Default: 2000200000</p> <p>idmap_range_size (integer)</p>
<p>Specifies the number of POSIX IDs available for a single IdP domain.</p><p>Default: 200000</p> <h2>EXAMPLE</h2> <pre>[domain/entra_id]
id_provider = idp
idp_type = entra_id
idp_client_id = 12345678-abcd-0101-efef-ba9876543210
idp_client_secret = YOUR-CLIENT-SCERET
idp_token_endpoint = https://login.microsoftonline.com/TENNANT-ID/oauth2/v2.0/token
idp_userinfo_endpoint = https://graph.microsoft.com/v1.0/me
idp_device_auth_endpoint = https://login.microsoftonline.com/TENNANT-ID/oauth2/v2.0/devicecode
idp_id_scope = https%3A%2F%2Fgraph.microsoft.com%2F.default
idp_auth_scope = openid profile email</pre> 

 <pre>[domain/keycloak]
idp_type = keycloak:https://master.keycloak.test:8443/auth/admin/realms/master/
id_provider = idp
idp_client_id = myclient
idp_client_secret = YOUR-CLIENT-SCERET
idp_token_endpoint = https://master.keycloak.test:8443/auth/realms/master/protocol/openid-connect/token
idp_userinfo_endpoint = https://master.keycloak.test:8443/auth/realms/master/protocol/openid-connect/userinfo
idp_device_auth_endpoint = https://master.keycloak.test:8443/auth/realms/master/protocol/openid-connect/auth/device
idp_id_scope = profile
idp_auth_scope = openid profile email</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b><a href="/docs/linux/man/1-sss_ssh_knownhosts/">sss_ssh_knownhosts</a></b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
