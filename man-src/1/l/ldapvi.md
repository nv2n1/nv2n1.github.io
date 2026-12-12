---

title: "ldapvi(1)"
name: "ldapvi"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapvi/"
description: "ldapvi – LDAP client"
---

<p> ldapvi &#8211; LDAP client</p>
<h2>SYNOPSIS</h2>
<p> <code>ldapvi</code> [<i>OPTION</i>]&#8230; [<i>FILTER</i>] [<i>AD</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<h3>Quickstart:</h3>
<dl>
<dd> ldapvi <code>--discover</code> <code>--host</code> HOSTNAME</dd></dl>
<p> Perform an LDAP search and update results using a text editor.</p>
<h3>Other usage:</h3>
<dl>
<dt>ldapvi <code>--out</code> [OPTION]&#8230; [FILTER] [AD]&#8230;</dt>
<dd> Print entries</dd>
<dt>ldapvi <code>--in</code> [OPTION]&#8230; [FILENAME]</dt>
<dd> Load change records</dd>
<dt>ldapvi <code>--delete</code> [OPTION]&#8230; DN&#8230;</dt>
<dd> Edit a delete record</dd>
<dt>ldapvi <code>--rename</code> [OPTION]&#8230; DN1 DN2</dt>
<dd> Edit a rename record</dd></dl>
<h3>Connection options:</h3>
<dl>
<dt><code>-h</code>, <code>--host</code> URL</dt>
<dd> Server.</dd>
<dt><code>-D</code>, <code>--user</code> USER</dt>
<dd> Search filter or DN: User to bind as. [1] Sets <code>--bind</code> simple.</dd>
<dt><code>-w</code>, <code>--password</code> SECRET</dt>
<dd> Password (also valid for SASL).</dd>
<dt><code>--bind</code> [simple,sasl]</dt>
<dd> Disable or enable SASL.</dd>
<dt><code>--bind-dialog</code> [never,auto,always]</dt>
<dd> Interactive login dialog.</dd></dl>
<h3>SASL options (these parameters set &#8211;bind sasl):</h3>
<dl>
<dt> <code>-I</code>, <code>--sasl-interactive</code> Set <code>--bind-dialog</code> always.</dt>
<dt><code>-O</code>, <code>--sasl-secprops</code> P</dt>
<dd>SASL security properties.</dd>
<dt><code>-Q</code>, <code>--sasl-quiet</code></dt>
<dd> Set <code>--bind-dialog</code> never.</dd>
<dt><code>-R</code>, <code>--sasl-realm</code></dt>
<dd> R SASL realm.</dd>
<dt><code>-U</code>, <code>--sasl-authcid</code> AC</dt>
<dd> SASL authentication identity.</dd>
<dt><code>-X</code>, <code>--sasl-authzid</code> AZ</dt>
<dd> SASL authorization identity.</dd>
<dt><code>-Y</code>, <code>--sasl-mech</code></dt>
<dd> MECH SASL mechanism.</dd></dl>
<h3>Search parameters:</h3>
<dl>
<dt><code>-b</code>, <code>--base</code> DN</dt>
<dd> Search base.</dd>
<dt><code>-s</code>, <code>--scope</code> SCOPE</dt>
<dd> Search scope. One of base|one|sub.</dd>
<dt><code>-S</code>, <code>--sort</code> KEYS</dt>
<dd> Sort control (critical).</dd></dl>
<h3>Miscellaneous options:</h3>
<dl>
<dt><code>--add</code></dt>
<dd> (Only with <code>--in</code>, <code>--ldapmodify</code>:) Treat attrval records as new entries to add.</dd>
<dt><code>-o</code>, <code>--class</code> OBJCLASS</dt>
<dd> Class to add. Can be repeated. Implies <code>-A</code>.</dd>
<dt><code>--config</code></dt>
<dd> Print parameters in ldap.conf syntax.</dd>
<dt><code>-c</code> <code>--continue</code></dt>
<dd> Ignore LDAP errors and continue processing.</dd>
<dt><code>--deleteoldrdn</code></dt>
<dd> (Only with <code>--rename</code>:) Delete the old RDN.</dd>
<dt><code>-a</code>, <code>--deref</code></dt>
<dd> never|searching|finding|always</dd>
<dt><code>-d</code>, <code>--discover</code></dt>
<dd> Auto-detect naming contexts. [2]</dd>
<dt><code>-A</code>, <code>--empty</code></dt>
<dd> Don&#8217;t search, start with empty file. See <code>-o</code>.</dd>
<dt><code>--encoding</code> [ASCII|UTF-8|binary]</dt>
<dd> The encoding to allow. Default is UTF-8.</dd>
<dt><code>-H</code>, <code>--help</code></dt>
<dd> This help.</dd>
<dt><code>--ldap-conf</code></dt>
<dd> Always read libldap configuration.</dd>
<dt><code>-m</code>, <code>--may</code></dt>
<dd> Show missing optional attributes as comments.</dd>
<dt><code>-M</code>, <code>--managedsait</code></dt>
<dd> manageDsaIT control (critical).</dd>
<dt><code>--noquestions</code></dt>
<dd> Commit without asking for confirmation.</dd>
<dt>-!, <code>--noninteractive</code></dt>
<dd> Never ask any questions.</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> Disable progress output.</dd>
<dt><code>-R</code>, <code>--read</code> DN</dt>
<dd> Same as <code>-b</code> DN <code>-s</code> base &#8216;(objectclass=*)&#8217; + *</dd>
<dt><code>-Z</code>, <code>--starttls</code></dt>
<dd> Require startTLS.</dd>
<dt><code>--tls</code> [never|allow|try|strict]</dt>
<dd> Level of TLS strictess.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Note every update.</dd></dl>
<h3>Shortcuts:</h3>
<dl>
<dt><code>--ldapsearch</code></dt>
<dd> Short for <code>--quiet</code> <code>--out</code></dd>
<dt><code>--ldapmodify</code></dt>
<dd> Short for <code>--noninteractive</code> <code>--in</code></dd>
<dt><code>--ldapdelete</code></dt>
<dd> Short for <code>--noninteractive</code> <code>--delete</code></dd>
<dt><code>--ldapmoddn</code></dt>
<dd> Short for <code>--noninteractive</code> <code>--rename</code></dd></dl>
<p> Environment variables: VISUAL, EDITOR, PAGER.</p>
<h3>[1] User names can be specified as distinguished names:</h3>
<dl>
<dd> uid=foo,ou=bar,dc=acme,dc=com</dd>
<dd> or search filters:</dd>
<dd> (uid=foo)</dd>
<dd> Note the use of parenthesis, which can be omitted from search filters usually but are required here. For this searching bind to work, your client library must be configured with appropriate default search parameters.</dd></dl>
<p> [2] Repeat the search for each naming context found and present the</p>
<dl>
<dt>concatenation of all search results.</dt>
<dd> Conflicts with <code>--base</code>.</dd>
<dd> With <code>--config</code>, show a BASE configuration line for each context.</dd></dl>
<p> A special (offline) option is <code>--diff</code>, which compares two files and writes any changes to standard output in LDIF format.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &quot;ldapvi [at] lists.askja.de&quot;.</p>
<h2>GETTING STARTED</h2>
<p> Assuming a suitably configured LDAP library, run ldapvi without arguments to see all entries available. </p>
<p> Otherwise, try `ldapvi -h HOSTNAME &#8211;discover&#8217; to query the ROOT DSE for available naming contexts. </p>
<p> Once that works, run `ldapvi -h HOSTNAME &#8211;discover &#8211;config&#8217; to generate sample configuration that can be pasted into ~/.ldaprc or /etc/ldap/ldap.conf. </p>
<h2>FILE FORMAT</h2>
<p> ldapvi uses an LDIF-like syntax, but not standard LDIF. Please refer to <a rel="nofollow" href="http://www.lichteblau.com/ldapvi/manual.xml#syntax">http://www.lichteblau.com/ldapvi/manual.xml#syntax</a> </p>
<h2>BUGS</h2>
<p> Please report bugs to &lt;ldapvi [at] lists.askja.de&gt;. </p>
<h2>SEE ALSO</h2>
<p> <a rel="nofollow" href="http://www.lichteblau.com/ldapvi/manual.xml">http://www.lichteblau.com/ldapvi/manual.xml</a> </p>
<h2>AUTHOR</h2>
<p> David Lichteblau &lt;david [at] lichteblau.com&gt; </p>
