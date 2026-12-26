---
title: "slapd-relay(5)"
name: "slapd-relay"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-relay/"
description: "slapd-relay – relay backend to slapd"
---

<p>slapd-relay – relay backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The primary purpose of this <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) backend is to map a naming context defined in a database running in the same <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) instance into a virtual naming context, with attributeType and objectClass manipulation, if required. It requires the <b><a href="/docs/linux/man/5-slapo-rwm/">slapo-rwm</a></b>(5) overlay.</p>
<p>This backend and the above mentioned overlay are experimental.</p> <h2>CONFIGURATION</h2>
<p>The following <b>slapd.conf</b> directives apply to the relay backend database. That is, they must follow a &quot;database relay&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page; only the <b>suffix</b> directive is allowed by the <i>relay</i> backend.</p>
<dl> 
<dt><b>relay &lt;real naming context&gt;</b></dt> 
<dd>The naming context of the database that is presented under a virtual naming context. The presence of this directive implies that one specific database, i.e. the one serving the <b>real naming context</b>, will be presented under a virtual naming context.  </dd>
</dl> <h2>MASSAGING</h2>
<p>The <b>relay</b> database does not automatically rewrite the naming context of requests and responses. For this purpose, the <b><a href="/docs/linux/man/5-slapo-rwm/">slapo-rwm</a></b>(5) overlay must be explicitly instantiated, and configured as appropriate. Usually, the <b>rwm-suffixmassage</b> directive suffices if only naming context rewriting is required.</p>
 <h2>ACCESS RULES</h2>
<p>One important issue is that access rules are based on the identity that issued the operation. After massaging from the virtual to the real naming context, the frontend sees the operation as performed by the identity in the real naming context. Moreover, since <b>back-relay</b> bypasses the real database frontend operations by short-circuiting operations through the internal backend API, the original database access rules do not apply but in selected cases, i.e. when the backend itself applies access control. As a consequence, the instances of the relay database must provide own access rules that are consistent with those of the original database, possibly adding further specific restrictions. So, access rules in the <b>relay</b> database must refer to identities in the real naming context. Examples are reported in the EXAMPLES section.</p>
 <h2>SCENARIOS</h2>
<p>If no <b>relay</b> directive is given, the <i>relay</i> database does not refer to any specific database, but the most appropriate one is looked-up after rewriting the request DN for the operation that is being handled.</p>
<p>This allows one to write carefully crafted rewrite rules that cause some of the requests to be directed to one database, and some to another; e.g., authentication can be mapped to one database, and searches to another, or different target databases can be selected based on the DN of the request, and so.</p>
<p>Another possibility is to map the same operation to different databases based on details of the virtual naming context, e.g. groups on one database and persons on another.</p> <h2>EXAMPLES</h2>
<p>To implement a plain virtual naming context mapping that refers to a single database, use</p>

<pre>  database                relay
  suffix                  &quot;dc=virtual,dc=naming,dc=context&quot;
  relay                   &quot;dc=real,dc=naming,dc=context&quot;
  overlay                 rwm
  rwm-suffixmassage       &quot;dc=real,dc=naming,dc=context&quot;</pre>
<p>To implement a plain virtual naming context mapping that looks up the real naming context for each operation, use</p>

<pre>  database                relay
  suffix                  &quot;dc=virtual,dc=naming,dc=context&quot;
  overlay                 rwm
  rwm-suffixmassage       &quot;dc=real,dc=naming,dc=context&quot;</pre>
<p>This is useful, for instance, to relay different databases that share the terminal portion of the naming context (the one that is rewritten).</p>
<p>To implement the old-fashioned suffixalias, e.g. mapping the virtual to the real naming context, but not the results back from the real to the virtual naming context, use</p>

<pre>  database                relay
  suffix                  &quot;dc=virtual,dc=naming,dc=context&quot;
  relay                   &quot;dc=real,dc=naming,dc=context&quot;
  overlay                 rwm
  rwm-rewriteEngine       on
  rwm-rewriteContext      default
  rwm-rewriteRule         &quot;dc=virtual,dc=naming,dc=context&quot;
                          &quot;dc=real,dc=naming,dc=context&quot; &quot;:@&quot;
  rwm-rewriteContext      searchFilter
  rwm-rewriteContext      searchEntryDN
  rwm-rewriteContext      searchAttrDN
  rwm-rewriteContext      matchedDN</pre>
<p>Note that the <b><a href="/docs/linux/man/5-slapo-rwm/">slapo-rwm</a></b>(5) overlay is instantiated, but the rewrite rules are written explicitly, rather than automatically as with the <b>rwm-suffixmassage</b> statement, to map all the virtual to real naming context data flow, but none of the real to virtual.</p>
<p>Access rules:</p>

<pre>  database                mdb
  suffix                  &quot;dc=example,dc=com&quot;
  # skip...
  access to dn.subtree=&quot;dc=example,dc=com&quot;
          by dn.exact=&quot;cn=Supervisor,dc=example,dc=com&quot; write
          by * read
  database                relay
  suffix                  &quot;o=Example,c=US&quot;
  relay                   &quot;dc=example,dc=com&quot;
  overlay                 rwm
  rwm-suffixmassage       &quot;dc=example,dc=com&quot;
  # skip ...
  access to dn.subtree=&quot;o=Example,c=US&quot;
          by dn.exact=&quot;cn=Supervisor,dc=example,dc=com&quot; write
          by dn.exact=&quot;cn=Relay Supervisor,dc=example,dc=com&quot; write
          by * read</pre>
<p>Note that, in both databases, the identities (the <b>&lt;who&gt;</b> clause) are in the <b>real naming context</b>, i.e. <b>`dc=example,dc=com'</b>, while the targets (the <b>&lt;what&gt;</b> clause) are in the <b>real</b> and in the <b>virtual naming context</b>, respectively.</p> <h2>ACCESS CONTROL</h2>
<p>The <b>relay</b> backend does not honor any of the access control semantics described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5); all access control is delegated to the relayed database(s). Only <b>read (=r)</b> access to the <b>entry</b> pseudo-attribute and to the other attribute values of the entries returned by the <b>search</b> operation is honored, which is performed by the frontend.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapo-rwm/">slapo-rwm</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p>
