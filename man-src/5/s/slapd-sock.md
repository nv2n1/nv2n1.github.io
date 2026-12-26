---
title: "slapd-sock(5)"
name: "slapd-sock"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-sock/"
description: "slapd-sock – Socket backend/overlay to slapd"
---

<p>slapd-sock – Socket backend/overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Socket backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) uses an external program to handle queries that listens on a Unix domain socket. This makes it possible to have a pool of processes, which persist between requests. This allows multithreaded operation and a high level of efficiency. The external program must have been started independently; <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) itself will not start it.</p>
<p>This module may also be used as an overlay on top of some other database. Use as an overlay allows external actions to be triggered in response to operations on the main database.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the SOCK backend database. That is, they must follow a &quot;database sock&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<p>Alternatively, to use this module as an overlay, these directives must follow an &quot;overlay sock&quot; line within an existing database definition.</p>
<dl> 
<dt><b>extensions [ binddn | peername | ssf | connid ]*</b></dt> 
<dd>Enables the sending of additional meta-attributes with each request. <pre>binddn: &lt;bound DN&gt;
peername: IP=&lt;address&gt;:&lt;port&gt;
ssf: &lt;SSF value&gt;
connid: &lt;connection ID&gt;</pre> </dd> 
<dt><b>socketpath &lt;pathname&gt;</b></dt> 
<dd>Gives the path to a Unix domain socket to which the commands will be sent and from which replies are received. <p>When used as an overlay, these additional directives are defined:</p> </dd> 
<dt><b>sockops	[ bind | unbind | search | compare | modify | modrdn | add | delete | extended ]*</b></dt> 
<dd>Specify which request types to send to the external program. The default is empty (no requests are sent).</dd> 
<dt><b>sockresps [ result | search ]*</b></dt> 
<dd>Specify which response types to send to the external program. &quot;result&quot; sends just the results of an operation. &quot;search&quot; sends all entries that the database returned for a search request. The default is empty (no responses are sent).</dd> 
<dt><b>sockdnpat	&lt;regexp&gt;</b></dt> 
<dd>Specify DN patterns for which the overlay will act. Only operations on DNs matching the specified regular expression will be processed. The default is empty (all DNs are processed).  </dd>
</dl> <h2>PROTOCOL</h2>
<p>The protocol uses a newline to terminate the command parameters. The following commands are sent:</p> <pre>ADD
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
&lt;entry in LDIF format&gt;
&lt;blank line&gt;</pre>  <pre>BIND
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
dn: &lt;DN&gt;
method: &lt;method number&gt;
credlen: &lt;length of &lt;credentials&gt;&gt;
cred: &lt;credentials&gt;
&lt;blank line&gt;</pre>  <pre>COMPARE
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
dn: &lt;DN&gt;
&lt;attribute&gt;: &lt;value&gt;
&lt;blank line&gt;</pre>  <pre>DELETE
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
dn: &lt;DN&gt;
&lt;blank line&gt;</pre>  <pre>EXTENDED
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
oid: &lt;OID&gt;
value: &lt;base64-value&gt;
&lt;blank line&gt;</pre>  <pre>MODIFY
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
dn: &lt;DN&gt;
&lt;repeat {
    &lt;&quot;add&quot;/&quot;delete&quot;/&quot;replace&quot;&gt;: &lt;attribute&gt;
    &lt;repeat { &lt;attribute&gt;: &lt;value&gt; }&gt;
    -
}&gt;
&lt;blank line&gt;</pre>  <pre>MODRDN
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
dn: &lt;DN&gt;
newrdn: &lt;new RDN&gt;
deleteoldrdn: &lt;0 or 1&gt;
&lt;if new superior is specified: &quot;newSuperior: &lt;DN&gt;&quot;&gt;
&lt;blank line&gt;</pre>  <pre>SEARCH
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
base: &lt;base DN&gt;
scope: &lt;0-2, see ldap.h&gt;
deref: &lt;0-3, see ldap.h&gt;
sizelimit: &lt;size limit&gt;
timelimit: &lt;time limit&gt;
filter: &lt;filter&gt;
attrsonly: &lt;0 or 1&gt;
attrs: &lt;&quot;all&quot; or space-separated attribute list&gt;
&lt;blank line&gt;</pre>  <pre>UNBIND
msgid: &lt;message id&gt;
&lt;repeat { &quot;suffix:&quot; &lt;database suffix DN&gt; }&gt;
&lt;blank line&gt;</pre> <p>The commands - except <b>unbind</b> - should output:</p> <pre>RESULT
code: &lt;integer&gt;
matched: &lt;matched DN&gt;
info: &lt;text&gt;</pre><p>where only RESULT is mandatory, and then close the socket. The <b>search</b> RESULT should be preceded by the entries in LDIF format, each entry followed by a blank line. Lines starting with `#' or `DEBUG:' are ignored.</p><p>When used as an overlay, the external program should return a CONTINUE response if request processing should continue normally, or a regular RESULT response if the external program wishes to bypass the underlying database.</p>
<p>If <b>sockresps</b> includes <b>result</b> or <b>search</b>, the overlay will also send any response messages to the external program (also see KNOWN LIMITATIONS). These will appear as an extended RESULT message or an ENTRY message respectively, both are defined below and the program is not expected to respond to these.</p>
<p>The extended RESULT message is similar to the one above, but also includes the msgid and any configured extensions:</p> <pre>RESULT
msgid: &lt;message id&gt;
code: &lt;integer&gt;
matched: &lt;matched DN&gt;
info: &lt;text&gt;
&lt;blank line&gt;</pre> <p>Typically both the msgid and the connid will be needed to match a result message to a request. The ENTRY message has the form</p> <pre>ENTRY
msgid: &lt;message id&gt;
&lt;entry in LDIF format&gt;
&lt;blank line&gt;</pre>  <h2>KNOWN LIMITATIONS</h2>
<p>The <b>sock</b> backend does not process extended operation results from an external program.</p>
<p>If <b>sockresps</b> is configured, <b>sock</b> overlay does not consider <b>sockops</b> nor <b>sockdnpat</b> to decide which responses are passed onto the external program, instead, all responses are currently passed on.</p>
 <h2>ACCESS CONTROL</h2>
<p>The <b>sock</b> backend does not honor all ACL semantics as described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5). In general, access to objects is checked by using a dummy object that contains only the DN, so access rules that rely on the contents of the object are not honored. In detail:</p>
<p>The <b>add</b> operation does not require <b>write (=w)</b> access to the <b>children</b> pseudo-attribute of the parent entry.</p>
<p>The <b>bind</b> operation requires <b>auth (=x)</b> access to the <b>entry</b> pseudo-attribute of the entry whose identity is being assessed; <b>auth (=x)</b> access to the credentials is not checked, but rather delegated to the underlying program.</p>
<p>The <b>compare</b> operation requires <b>compare (=c)</b> access to the <b>entry</b> pseudo-attribute of the object whose value is being asserted; <b>compare (=c)</b> access to the attribute whose value is being asserted is not checked.</p>
<p>The <b>delete</b> operation does not require <b>write (=w)</b> access to the <b>children</b> pseudo-attribute of the parent entry.</p>
<p>The <b>modify</b> operation requires <b>write (=w)</b> access to the <b>entry</b> pseudo-attribute; <b>write (=w)</b> access to the specific attributes that are modified is not checked.</p>
<p>The <b>modrdn</b> operation does not require <b>write (=w)</b> access to the <b>children</b> pseudo-attribute of the parent entry, nor to that of the new parent, if different; <b>write (=w)</b> access to the distinguished values of the naming attributes is not checked.</p>
<p>The <b>search</b> operation does not require <b>search (=s)</b> access to the <b>entry</b> pseudo_attribute of the searchBase; <b>search (=s)</b> access to the attributes and values used in the filter is not checked.</p>
<p>The <b>extended</b> operation does not require any access special rights. The external program has to implement any sort of access control.</p>
 <h2>EXAMPLE</h2>
<p>There is an example script in the slapd/back-sock/ directory in the OpenLDAP source tree.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Brian Candler, with enhancements by Howard Chu</p>
