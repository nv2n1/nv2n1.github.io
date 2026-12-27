---
title: "kinit.mit(1)"
name: "kinit-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kinit-mit/"
description: "kinit – obtain and cache Kerberos ticket-granting ticket"
---

<p>kinit – obtain and cache Kerberos ticket-granting ticket</p> <h2>SYNOPSIS</h2>
<pre><code>kinit [-V] [-l lifetime] [-s start_time] [-r renewable_life] [-p | -P] [-f | -F] [-a] [-A] [-C] [-E] [-v] [-R] [-k [-i | -t keytab_file]] [-c cache_name] [-n] [-S service_name] [-I input_ccache] [-T armor_ccache] [-X attribute[=value]] [--request-pac | --no-request-pac] [principal]</code></pre><h2>DESCRIPTION</h2>
<p>kinit obtains and caches an initial ticket-granting ticket for <i>principal</i>. If <i>principal</i> is absent, kinit chooses an appropriate principal name based on existing credential cache contents or the local username of the user invoking kinit. Some options modify the choice of principal name.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-V</b></dt> 
<dd>display verbose output.</dd> 
<dt><b>-l</b> <i>lifetime</i></dt> 
<dd>(<i>Time duration</i> string.) Requests a ticket with the lifetime <i>lifetime</i>. <p>For example, <b>kinit -l 5:30</b> or <b>kinit -l 5h30m</b>.</p> <p>If the <b>-l</b> option is not specified, the default ticket lifetime (configured by each site) is used. Specifying a ticket lifetime longer than the maximum ticket lifetime (configured by each site) will not override the configured maximum ticket lifetime.</p> </dd> 
<dt><b>-s</b> <i>start_time</i></dt> 
<dd>(<i>Time duration</i> string.) Requests a postdated ticket. Postdated tickets are issued with the <b>invalid</b> flag set, and need to be resubmitted to the KDC for validation before use. <p><i>start_time</i> specifies the duration of the delay before the ticket can become valid.</p> </dd> 
<dt><b>-r</b> <i>renewable_life</i></dt> 
<dd>(<i>Time duration</i> string.) Requests renewable tickets, with a total lifetime of <i>renewable_life</i>.</dd> 
<dt><b>-f</b></dt> 
<dd>requests forwardable tickets.</dd> 
<dt><b>-F</b></dt> 
<dd>requests non-forwardable tickets.</dd> 
<dt><b>-p</b></dt> 
<dd>requests proxiable tickets.</dd> 
<dt><b>-P</b></dt> 
<dd>requests non-proxiable tickets.</dd> 
<dt><b>-a</b></dt> 
<dd>requests tickets restricted to the host's local address[es].</dd> 
<dt><b>-A</b></dt> 
<dd>requests tickets not restricted by address.</dd> 
<dt><b>-C</b></dt> 
<dd>requests canonicalization of the principal name, and allows the KDC to reply with a different client principal from the one requested.</dd> 
<dt><b>-E</b></dt> 
<dd>treats the principal name as an enterprise name.</dd> 
<dt><b>-v</b></dt> 
<dd>requests that the ticket-granting ticket in the cache (with the <b>invalid</b> flag set) be passed to the KDC for validation. If the ticket is within its requested time range, the cache is replaced with the validated ticket.</dd> 
<dt><b>-R</b></dt> 
<dd>requests renewal of the ticket-granting ticket. Note that an expired ticket cannot be renewed, even if the ticket is still within its renewable life. <p>Note that renewable tickets that have expired as reported by <i>klist</i> may sometimes be renewed using this option, because the KDC applies a grace period to account for client-KDC clock skew. See <i>krb5.conf</i> <b>clockskew</b> setting.</p> </dd> 
<dt><b>-k</b> [<b>-i</b> | <b>-t</b> <i>keytab_file</i>]</dt> 
<dd>requests a ticket, obtained from a key in the local host's keytab. The location of the keytab may be specified with the <b>-t</b> <i>keytab_file</i> option, or with the <b>-i</b> option to specify the use of the default client keytab; otherwise the default keytab will be used. By default, a host ticket for the local host is requested, but any principal may be specified. On a KDC, the special keytab location <b>KDB:</b> can be used to indicate that kinit should open the KDC database and look up the key directly. This permits an administrator to obtain tickets as any principal that supports authentication based on the key.</dd> 
<dt><b>-n</b></dt> 
<dd>Requests anonymous processing. Two types of anonymous principals are supported. <p>For fully anonymous Kerberos, configure pkinit on the KDC and configure <b>pkinit_anchors</b> in the client's <i>krb5.conf</i>. Then use the <b>-n</b> option with a principal of the form <b>@REALM</b> (an empty principal name followed by the at-sign and a realm name). If permitted by the KDC, an anonymous ticket will be returned.</p> <p>A second form of anonymous tickets is supported; these realm-exposed tickets hide the identity of the client but not the client's realm. For this mode, use <b>kinit -n</b> with a normal principal name. If supported by the KDC, the principal (but not realm) will be replaced by the anonymous principal.</p> <p>As of release 1.8, the MIT Kerberos KDC only supports fully anonymous operation.</p> </dd>
</dl><p><b>-I</b> <i>input_ccache</i></p> <p>Specifies the name of a credentials cache that already contains a ticket. When obtaining that ticket, if information about how that ticket was obtained was also stored to the cache, that information will be used to affect how new credentials are obtained, including preselecting the same methods of authenticating to the KDC.</p><dl> 
<dt><b>-T</b> <i>armor_ccache</i></dt> 
<dd>Specifies the name of a credentials cache that already contains a ticket. If supported by the KDC, this cache will be used to armor the request, preventing offline dictionary attacks and allowing the use of additional preauthentication mechanisms. Armoring also makes sure that the response from the KDC is not modified in transit.</dd> 
<dt><b>-c</b> <i>cache_name</i></dt> 
<dd>use <i>cache_name</i> as the Kerberos 5 credentials (ticket) cache location. If this option is not used, the default cache location is used. <p>The default cache location may vary between systems. If the <b>KRB5CCNAME</b> environment variable is set, its value is used to locate the default cache. If a principal name is specified and the type of the default cache supports a collection (such as the DIR type), an existing cache containing credentials for the principal is selected or a new one is created and becomes the new primary cache. Otherwise, any existing contents of the default cache are destroyed by kinit.</p> </dd> 
<dt><b>-S</b> <i>service_name</i></dt> 
<dd>specify an alternate service name to use when getting initial tickets.</dd> 
<dt><b>-X</b> <i>attribute</i>[=<i>value</i>]</dt> 
<dd>specify a pre-authentication <i>attribute</i> and <i>value</i> to be interpreted by pre-authentication modules. The acceptable attribute and value values vary from module to module. This option may be specified multiple times to specify multiple attributes. If no value is specified, it is assumed to be &quot;yes&quot;. <p>The following attributes are recognized by the PKINIT pre-authentication mechanism:</p> </dd>
</dl> <dl> 
<dt><b>X509_user_identity</b>=<i>value</i></dt> 
<dd>specify where to find user's X509 identity information</dd> 
<dt><b>X509_anchors</b>=<i>value</i></dt> 
<dd>specify where to find trusted X509 anchor information</dd> 
<dt><b>disable_freshness</b>[<b>=yes</b>]</dt> 
<dd>disable sending freshness tokens (for testing purposes only)</dd>
</dl>
<dl> 
<dt><b>--request-pac</b> | <b>--no-request-pac</b></dt> 
<dd>mutually exclusive. If <b>--request-pac</b> is set, ask the KDC to include a PAC in authdata; if <b>--no-request-pac</b> is set, ask the KDC not to include a PAC; if neither are set, the KDC will follow its default, which is typically is to include a PAC if doing so is supported.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>FILES</h2> <dl> 
<dt><b><b>FILE:/tmp/krb5cc_%{uid}</b></b></dt> 
<dd>default location of Kerberos 5 credentials cache</dd> 
<dt><b><b>FILE:/etc/krb5.keytab</b></b></dt> 
<dd>default location for the local host's keytab.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>klist</i>, <i>kdestroy</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
