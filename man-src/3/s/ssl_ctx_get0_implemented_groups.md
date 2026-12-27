---
title: "SSL_CTX_get0_implemented_groups(3)"
name: "ssl_ctx_get0_implemented_groups"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get0_implemented_groups/"
description: "SSL_CTX_set1_groups, SSL_CTX_set1_groups_list, SSL_set1_groups, SSL_set1_groups_list, SSL_get1_groups, SSL_get0_iana_groups, SSL_get_shared_group, SSL_get_negotiated_group, SSL_CTX_set1_curves, SSL_CTX_set1_curves_list, SSL_set1_curves, SSL_set1_curves_list, SSL_get1_curves, SSL_get_shared_curve, SSL_CTX_get0_implemented_groups – EC supported curve functions"
---

<p>SSL_CTX_set1_groups, SSL_CTX_set1_groups_list, SSL_set1_groups, SSL_set1_groups_list, SSL_get1_groups, SSL_get0_iana_groups, SSL_get_shared_group, SSL_get_negotiated_group, SSL_CTX_set1_curves, SSL_CTX_set1_curves_list, SSL_set1_curves, SSL_set1_curves_list, SSL_get1_curves, SSL_get_shared_curve, SSL_CTX_get0_implemented_groups - EC supported curve functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set1_groups(SSL_CTX *ctx, const int *glist, int glistlen);
 int SSL_CTX_set1_groups_list(SSL_CTX *ctx, const char *list);
 int SSL_set1_groups(SSL *ssl, const int *glist, int glistlen);
 int SSL_set1_groups_list(SSL *ssl, const char *list);
 int SSL_get1_groups(SSL *ssl, int *groups);
 int SSL_get0_iana_groups(SSL *ssl, uint16_t **out);
 int SSL_get_shared_group(SSL *s, int n);
 int SSL_get_negotiated_group(SSL *s);
 int SSL_CTX_set1_curves(SSL_CTX *ctx, const int *clist, int clistlen);
 int SSL_CTX_set1_curves_list(SSL_CTX *ctx, const char *list);
 int SSL_set1_curves(SSL *ssl, const int *clist, int clistlen);
 int SSL_set1_curves_list(SSL *ssl, const char *list);
 int SSL_get1_curves(SSL *ssl, int *curves);
 int SSL_get_shared_curve(SSL *s, int n);
 int SSL_CTX_get0_implemented_groups(SSL_CTX *ctx, int all,
                                     STACK_OF(OPENSSL_CSTRING) *names);</code></pre><h2>DESCRIPTION</h2>
<p>For all of the functions below that set the supported groups there must be at least one group in the list. A number of these functions identify groups via a unique integer <b>NID</b> value. However, support for some groups may be added by external providers. In this case there will be no <b>NID</b> assigned for the group. When setting such groups applications should use the &quot;list&quot; form of these functions (i.e. <b>SSL_CTX_set1_groups_list()</b> and <b>SSL_set1_groups_list()</b>).</p>
<p><b>SSL_CTX_set1_groups()</b> sets the supported groups for <b>ctx</b> to <b>glistlen</b> groups in the array <b>glist</b>. The array consist of all <b>NIDs</b> of supported groups. The supported groups for <b>TLSv1.3</b> include: <b>NID_X9_62_prime256v1</b>, <b>NID_secp384r1</b>, <b>NID_secp521r1</b>, <b>NID_X25519</b>, <b>NID_X448</b>, <b>NID_brainpoolP256r1tls13</b>, <b>NID_brainpoolP384r1tls13</b>, <b>NID_brainpoolP512r1tls13</b>, <b>NID_ffdhe2048</b>, <b>NID_ffdhe3072</b>, <b>NID_ffdhe4096</b>, <b>NID_ffdhe6144</b>, and <b>NID_ffdhe8192</b>. OpenSSL will use this array in different ways based on the TLS version, and whether the groups are used in a client or server.</p>
<p>For a TLS client, the groups are used directly in the supported groups extension. The extension's preference order, to be evaluated by the server, is determined by the order of the elements in the array.</p>
<p>For a TLS 1.2 server, the groups determine the selected group. If <b>SSL_OP_SERVER_PREFERENCE</b> is set, the order of the elements in the array determines the selected group. Otherwise, the order is ignored and the client's order determines the selection.</p>
<p>For a TLS 1.3 server, the groups determine the selected group, but selection is more complex. A TLS 1.3 client sends both a group list and predicted keyshares for a subset of groups. A server choosing a group outside the client's predicted subset incurs an extra roundtrip. However, in some situations, the most preferred group may not be predicted.</p>
<p>When groups are specified via <b>SSL_CTX_set1_groups()</b> as a list of <b>NID</b> values, OpenSSL considers all supported groups in <i>clist</i> to be comparable in security and prioritises avoiding roundtrips above either client or server preference order. If an application uses an external provider to extend OpenSSL with, e.g., a post-quantum algorithm, this behavior may allow a network attacker to downgrade connections to a weaker algorithm. It is therefore recommended to use <b>SSL_CTX_set1_groups_list()</b> instead, making it possible to specify group tuples as described below.</p>
<p><b>SSL_CTX_set1_groups_list()</b> sets the supported groups for <b>ctx</b> to string <i>list</i>. In contrast to <b>SSL_CTX_set1_groups()</b>, the names of the groups, rather than their <b>NIDs</b>, are used.</p>
<p>The commands below list the available groups for TLS 1.2 and TLS 1.3, respectively:</p>

<pre>    $ openssl list -tls1_2 -tls-groups
    $ openssl list -tls1_3 -tls-groups
</pre>
<p>Each group can be either the <b>NIST</b> name (e.g. <b>P-256</b>), some other commonly used name where applicable (e.g. <b>X25519</b>, <b>ffdhe2048</b>) or an OpenSSL OID name (e.g. <b>prime256v1</b>). Group names are case-insensitive in OpenSSL 3.5 and later. The preferred group names are those defined by IANA &lt;https://www.iana.org/assignments/tls-parameters/tls-parameters.xhtml#tls-parameters-8&gt;.</p>
<p>The <i>list</i> can be used to define several group tuples of comparable security levels, and can specify which predicted key shares should be sent by a client. Group tuples are used by OpenSSL TLS servers to decide whether to request a stronger keyshare than those predicted by sending a Hello Retry Request (<b>HRR</b>) even if some of the predicted groups are supported. OpenSSL clients largely ignore tuple boundaries, and pay attention only to the overall order of <i>list</i> elements and which groups are selected as predicted keyshares as described below. Tuple boundaries do however affect the behaviour of keyshare predictions that &quot;float&quot; from an unsupported or deleted tuple element to the first remaining element of the same tuple, when no other elements of that tuple are marked as predicted keyshares.</p>
<p>The specified list elements can optionally be ignored if not implemented (listing unknown groups otherwise results in error). It is also possible to specify the built-in default set of groups, and to explicitly remove a group from that list.</p>
<p>In its simplest legacy form, the string <i>list</i> is just a colon separated list of group names, for example &quot;P-521:P-384:P-256:X25519:ffdhe2048&quot;. The first group listed will in this case be used as the sole predicted <b>key_share</b> sent by a client in a TLSv1.3 <b>ClientHello</b>. The list should be in order of preference with the most preferred group first.</p>
<p>A more expressive syntax supports definition of group tuples of comparable security by separating them from each other with &quot;/&quot; characters.</p>
<p>The predicted keyshares to be sent by clients can be explicitly specified by adding a &quot;*&quot; prefix to the associated group name. These &quot;*&quot; prefixes are ignored by servers.</p>
<p>If a group name is prefixed with the &quot;?&quot; character, it will be ignored if an implementation is missing. Otherwise, listing an unknown group name will cause a failure to parse the <i>list</i>. Note that whether a group is known or not may depend on the OpenSSL version, how OpenSSL was compiled and/or which providers are loaded. Make sure you have the correct spelling of the group name and when in doubt prefix it with a &quot;?&quot; to handle configurations in which it might nevertheless be unknown.</p>
<p>If a group name is prefixed with the &quot;-&quot; character, it will be removed from the list of groups specified up to that point. It can be added again if specified later. Removal of groups that have not been included earlier in the list is silently ignored.</p>
<p>The pseudo group name &quot;DEFAULT&quot; can be used to select the OpenSSL built-in default list of groups. Prepending one or more groups to &quot;DEFAULT&quot; using only &quot;:&quot; separators prepends those groups to the built-in default list's first tuple. Additional tuples can be prepended by use of the &quot;/&quot; separator. Appending a set of groups to &quot;DEFAULT&quot; using only &quot;:&quot; separators appends those groups to the built-in default list's last tuple. Additional tuples can be appended by use of the &quot;/&quot; separator.</p>
<p>The <b>DEFAULT</b> list selects <b>X25519MLKEM768</b> as one of the predicted keyshares. In rare cases this can lead to failures or timeouts because the resulting larger TLS Client Hello message may no longer fit in a single TCP segment and firewall software may erroneously disrupt the TLS handshake. If this is an issue or concern, prepending &quot;?X25519MLKEM768:&quot; without a &quot;*&quot; prefix leads to its occurrence in the default list to be ignored as a duplicate, and along with that also the keyshare prediction. The group will then only be selected by servers that specifically expect it, after a Hello Retry Request (HRR). Servers that specifically prefer <b>X25519MLKEM768</b>, are much less likely to be found behind problematic firewalls.</p>
<p>The following string <i>list</i> for example defines three tuples when used on the server-side, and triggers the generation of three key shares when used on the client-side: P-521:*P-256/*P-384/*X25519:P-384:ffdhe2048.</p>
<p>For a TLS 1.3 client, all the groups in the string <i>list</i> are added to the supported groups extension of a &quot;ClientHello&quot;, in the order in which they are listed, thereby interpreting tuple separators as group separators. The extension's preference order, to be evaluated by the server, is determined by the order of the elements in the array, see below.</p>
<p>If a group name is preceded by &quot;*&quot;, a key share will be sent for this group. When preceding &quot;DEFAULT&quot; with &quot;*&quot;, a key share will be sent for the first group of the OpenSSL built-in default list of groups. If no &quot;*&quot; is used anywhere in the list, a single key share for the leftmost valid group is sent. A maximum of 4 key shares are supported. Example: &quot;P-521:*P-256/*P-384&quot; will add P-521, P-256 and P-384 to the supported groups extension in a &quot;ClientHello&quot; and will send key shares for P-256 and P-384.</p>
<p>For a TLS 1.3 server, the groups in the string <i>list</i> will be used to determine which group is used for the key agreement. The preference order of the group tuples is determined by the order of the tuples in the array, and the preference order of the groups within a group tuple is determined by the order of the groups in the tuple. Server preference can be enforced by setting <b>SSL_OP_SERVER_PREFERENCE</b> using <b>SSL_set_options</b> (default: client preference).</p>
<p>The server will select the group to be used for a key agreement using the following pseudo-code algorithm:</p>

<pre> FOR each group tuple
     IF client preference (= default)
         FOR each client key-share group
             IF current key-share group is also part of current group tuple: SH, return success
         FOR each client supported groups
             IF current supported group is also part of current group tuple: HRR, return success
     ELSE (= server preference = with SSL_OP_SERVER_PREFERENCE option set)
         FOR each group in current tuple
             IF current group is also part of client key-share groups: SH, return success
         FOR each group in current tuple
             IF current group is also part of client supported groups: HRR, return success
 return failure
 with : SH:  Server hello with current group
        HRR: Server retry request with current group
</pre>
<p>Hence, if a client supports a group in a server group tuple, but does not send a key share for this group, a Hello Retry Request (HRR) is triggered, asking the client to send a new Hello message with a more preferred keyshare. See examples below.</p>
<p>A group name can optionally be preceded by any of &quot;*&quot;, &quot;?&quot; or &quot;-&quot;, in any order, with the exception that only &quot;*&quot; is allowed to precede &quot;DEFAULT&quot;. Separator characters &quot;:&quot; and &quot;/&quot; are only allowed inside the <i>list</i> and not at the very beginning or end.</p>
<p><b>SSL_set1_groups()</b> and <b>SSL_set1_groups_list()</b> are similar except they set supported groups for the SSL structure <b>ssl</b>.</p>
<p><b>SSL_get1_groups()</b> returns the set of supported groups sent by a client in the supported groups extension. It returns the total number of supported groups. The <b>groups</b> parameter can be <b>NULL</b> to simply return the number of groups for memory allocation purposes. The <b>groups</b> array is in the form of a set of group NIDs in preference order. It can return zero if the client did not send a supported groups extension. If a supported group NID is unknown then the value is set to the bitwise OR of TLSEXT_nid_unknown (0x1000000) and the id of the group.</p>
<p><b>SSL_get0_iana_groups()</b> retrieves the list of groups sent by the client in the supported_groups extension. The <b>*out</b> array of bytes is populated with the host-byte-order representation of the uint16_t group identifiers, as assigned by IANA. The group list is returned in the same order that was received in the ClientHello. The return value is the number of groups, not the number of bytes written.</p>
<p><b>SSL_get_shared_group()</b> returns the NID of the shared group <b>n</b> for a server-side SSL <b>ssl</b>. If <b>n</b> is -1 then the total number of shared groups is returned, which may be zero. Other than for diagnostic purposes, most applications will only be interested in the first shared group so <b>n</b> is normally set to zero. If the value <b>n</b> is out of range, NID_undef is returned. If the NID for the shared group is unknown then the value is set to the bitwise OR of TLSEXT_nid_unknown (0x1000000) and the id of the group.</p>
<p><b>SSL_get_negotiated_group()</b> returns the NID of the negotiated group used for the handshake key exchange process. For TLSv1.3 connections this typically reflects the state of the current connection, though in the case of PSK-only resumption, the returned value will be from a previous connection. For earlier TLS versions, when a session has been resumed, it always reflects the group used for key exchange during the initial handshake (otherwise it is from the current, non-resumption, connection). This can be called by either client or server. If the NID for the shared group is unknown then the value is set to the bitwise OR of TLSEXT_nid_unknown (0x1000000) and the id of the group. See also <b>SSL_get0_group_name</b>(3) which returns the name of the negotiated group directly and is generally preferred over <b>SSL_get_negotiated_group()</b>.</p>
<p><b>SSL_CTX_get0_implemented_groups()</b> populates a stack with the names of TLS groups that are compatible with the TLS version of the <b>ctx</b> argument. The returned names are references to internal constants and must not be modified or freed. When <b>all</b> is nonzero, the returned list includes not only the preferred IANA names of the groups, but also any associated aliases. If the SSL_CTX is version-flexible, the groups will be those compatible with any configured minimum and maximum protocol versions. The <b>names</b> stack should be allocated by the caller and be empty, the matching group names are appended to the provided stack. The <b>-tls-groups</b> and <b>-all-tls-groups</b> options of the openssl list command output these lists for either TLS 1.2 or TLS 1.3 (by default).</p>
<p>All these functions are implemented as macros.</p>
<p>The curve functions are synonyms for the equivalently named group functions and are identical in every respect. They exist because, prior to TLS1.3, there was only the concept of supported curves. In TLS1.3 this was renamed to supported groups, and extended to include Diffie Hellman groups. The group functions should be used in preference.</p> <h2>NOTES</h2>
<p>If an application wishes to make use of several of these functions for configuration purposes either on a command line or in a file it should consider using the SSL_CONF interface instead of manually parsing options.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set1_groups()</b>, <b>SSL_CTX_set1_groups_list()</b>, <b>SSL_set1_groups()</b>, <b>SSL_set1_groups_list()</b>, and <b>SSL_CTX_get0_implemented_groups()</b> return 1 for success and 0 for failure.</p>
<p><b>SSL_get1_groups()</b> returns the number of groups, which may be zero.</p>
<p><b>SSL_get0_iana_groups()</b> returns the number of (uint16_t) groups, which may be zero.</p>
<p><b>SSL_get_shared_group()</b> returns the NID of shared group <b>n</b> or NID_undef if there is no shared group <b>n</b>; or the total number of shared groups if <b>n</b> is -1.</p>
<p>When called on a client <b>ssl</b>, <b>SSL_get_shared_group()</b> has no meaning and returns -1.</p>
<p><b>SSL_get_negotiated_group()</b> returns the NID of the negotiated group used for key exchange, or NID_undef if there was no negotiated group.</p> <h2>EXAMPLES</h2>
<p>Assume the server <i>list</i> is &quot;P-521:P-256/P-384/X25519:ffdhe2048&quot; and client <i>list</i> is &quot;P-521:*P-384&quot; when connecting to such a server, meaning that the client supports &quot;P-521&quot; but does not send a key share for this group to the server, and the client supports &quot;P-384&quot; including key share for this group. With both server and client preference, an HRR will be triggered for &quot;P-521&quot; despite the availability of a key share for P-384, which overlaps with a lower priority server-side tuple.</p>
<p>As a separate example, consider a server <i>list</i> &quot;A:B/C:D/E:F&quot;. Listed in order of highest preference to least, 3 group tuples are created: &quot;A:B&quot;, &quot;C:D&quot;, and &quot;E:F&quot;. Here are some examples of a client <i>list</i> where setting server/client preference will not change the outcome:</p>
<p>- &quot;A:D:*F&quot;: Both prefer &quot;A&quot;, but the server didn't receive a keyshare for the most-preferred tuple in which there's at least one group supported by both. Therefore, an HRR is triggered for &quot;A&quot;.</p>
<p>- &quot;B:*C&quot;: Both prefer &quot;B&quot; from the first group tuple &quot;A:B&quot;, so an HRR is triggered for &quot;B&quot;.</p>
<p>- &quot;C:*F&quot;: Both prefer &quot;C&quot; from the second group tuple &quot;C:D&quot;, so an HRR is triggered for &quot;C&quot;.</p>
<p>- &quot;C:*D&quot;: Even though both prefer &quot;C&quot; over &quot;D&quot;, the server will accept the key share for &quot;D&quot;. Within a tuple, existing keyshares trump preference order.</p>
<p>- &quot;*C:*D&quot;: The server accepts the &quot;C&quot; key share.</p>
<p>- &quot;F&quot;: Even though it is not prepended with a &quot;*&quot;, the client will send a key share for &quot;F&quot;. The server will then accept the key share for &quot;F&quot;.</p>
<p>- &quot;*E:C:A&quot;: The server prefers &quot;A&quot; from the &quot;A:B&quot; group tuple, so an HRR is triggered for &quot;A&quot;.</p>
<p>- &quot;*E:B:*A&quot;: The server uses the key share for &quot;A&quot;.</p>
<p>Here are some examples where setting server/client preference will change the result:</p>
<p>- &quot;*D:*C&quot; <br/> - Client preference: The server uses the key share for &quot;D&quot;. <br/> - Server preference: The server uses the key share for &quot;C&quot;.</p>
<p>- &quot;B:A:*C&quot; <br/> - Client preference: The server triggers an HRR for &quot;B&quot;. For the server, &quot;A&quot; and &quot;B&quot; are considered comparable in security. But because the client prefers &quot;B&quot;, the server will trigger an HRR for &quot;B&quot;. <br/> - Server preference: The server triggers an HRR for &quot;A&quot;.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_add_extra_chain_cert</b>(3), <b>SSL_get0_group_name</b>(3)</p> <h2>HISTORY</h2>
<p>The curve functions were added in OpenSSL 1.0.2. The equivalent group functions were added in OpenSSL 1.1.1. The <b>SSL_get_negotiated_group()</b> function was added in OpenSSL 3.0.0.</p>
<p>Support for ignoring unknown groups in <b>SSL_CTX_set1_groups_list()</b> and <b>SSL_set1_groups_list()</b> was added in OpenSSL 3.3.</p>
<p>Support for <b>ML-KEM</b> was added in OpenSSL 3.5.</p>
<p>OpenSSL 3.5 also introduced support for group tuples, the &quot;*&quot; keyshare prediction prefix, the &quot;/&quot; tuple separator, the &quot;DEFAULT&quot; pseudo-group, and the &quot;-&quot; prefix.</p>
<p>OpenSSL 3.5 also introduced support for three <i>hybrid</i> ECDH PQ key exchange TLS groups: <b>X25519MLKEM768</b>, <b>SecP256r1MLKEM768</b> and <b>SecP384r1MLKEM1024</b>. They offer CPU performance comparable to the associated ECDH group, though at the cost of significantly larger key exchange messages. The third group, <b>SecP384r1MLKEM1024</b> is substantially more CPU-intensive, largely as a result of the high CPU cost of ECDH for the underlying <b>P-384</b> group. Also its key exchange messages at close to 1700 bytes are larger than the roughly 1200 bytes for the first two groups.</p>
<p>OpenSSL 4.0 introduced the <b>curveSM2</b> (also known as &quot;ECDHE over SM2&quot;) key exchange group as specified in RFC8998, and <b>curveSM2MLKEM768</b>, which is a hybrid of the <b>curveSM2</b> group with <b>ML-KEM-768</b>.</p>
<p>As of OpenSSL 3.5 key exchange group names are case-insensitive.</p>
<p><b>SSL_CTX_get0_implemented_groups</b> was first implemented in OpenSSL 3.5.</p>
<p>Earlier versions of this document described the list as a preference order. However, OpenSSL's behavior as a TLS 1.3 server is to consider <i>all</i> supported groups as comparable in security.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
