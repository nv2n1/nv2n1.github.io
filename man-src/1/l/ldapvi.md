---

title: "ldapvi(1)"
name: "ldapvi"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapvi/"
description: "ldapvi – LDAP client"
---

<p>ldapvi – LDAP client</p> <h2>SYNOPSIS</h2>
<pre><code>ldapvi [OPTION]... [FILTER] [AD]...</code></pre><h2>DESCRIPTION</h2> <h3>Quickstart:</h3>
<dl> 
 
<dd>ldapvi <b>--discover</b> <b>--host</b> HOSTNAME</dd>
</dl>
<p>Perform an LDAP search and update results using a text editor.</p> <h3>Other usage:</h3>
<dl> 
<dt>ldapvi <b>--out</b> [OPTION]... [FILTER] [AD]...</dt> 
<dd>Print entries</dd> 
<dt>ldapvi <b>--in</b> [OPTION]... [FILENAME]</dt> 
<dd>Load change records</dd> 
<dt>ldapvi <b>--delete</b> [OPTION]... DN...</dt> 
<dd>Edit a delete record</dd> 
<dt>ldapvi <b>--rename</b> [OPTION]... DN1 DN2</dt> 
<dd>Edit a rename record</dd>
</dl> <h3>Connection options:</h3>
<dl> 
<dt><b>-h</b>, <b>--host</b> URL</dt> 
<dd>Server.</dd> 
<dt><b>-D</b>, <b>--user</b> USER</dt> 
<dd>Search filter or DN: User to bind as. [1] Sets <b>--bind</b> simple.</dd> 
<dt><b>-w</b>, <b>--password</b> SECRET</dt> 
<dd>Password (also valid for SASL).</dd> 
<dt><b>--bind</b> [simple,sasl]</dt> 
<dd>Disable or enable SASL.</dd> 
<dt><b>--bind-dialog</b> [never,auto,always]</dt> 
<dd>Interactive login dialog.</dd>
</dl> <h3>SASL options (these parameters set --bind sasl):</h3>
<p><b>-I</b>, <b>--sasl-interactive</b> Set <b>--bind-dialog</b> always.</p>
<dl> 
<dt><b>-O</b>, <b>--sasl-secprops</b> P</dt> 
<dd>SASL security properties.</dd> 
<dt><b>-Q</b>, <b>--sasl-quiet</b></dt> 
<dd>Set <b>--bind-dialog</b> never.</dd> 
<dt><b>-R</b>, <b>--sasl-realm</b></dt> 
<dd>R SASL realm.</dd> 
<dt><b>-U</b>, <b>--sasl-authcid</b> AC</dt> 
<dd>SASL authentication identity.</dd> 
<dt><b>-X</b>, <b>--sasl-authzid</b> AZ</dt> 
<dd>SASL authorization identity.</dd> 
<dt><b>-Y</b>, <b>--sasl-mech</b></dt> 
<dd>MECH SASL mechanism.</dd>
</dl> <h3>Search parameters:</h3>
<dl> 
<dt><b>-b</b>, <b>--base</b> DN</dt> 
<dd>Search base.</dd> 
<dt><b>-s</b>, <b>--scope</b> SCOPE</dt> 
<dd>Search scope. One of base|one|sub.</dd> 
<dt><b>-S</b>, <b>--sort</b> KEYS</dt> 
<dd>Sort control (critical).</dd>
</dl> <h3>Miscellaneous options:</h3>
<dl> 
<dt><b>--add</b></dt> 
<dd>(Only with <b>--in</b>, <b>--ldapmodify</b>:) Treat attrval records as new entries to add.</dd> 
<dt><b>-o</b>, <b>--class</b> OBJCLASS</dt> 
<dd>Class to add. Can be repeated. Implies <b>-A</b>.</dd> 
<dt><b>--config</b></dt> 
<dd>Print parameters in ldap.conf syntax.</dd> 
<dt><b>-c</b> <b>--continue</b></dt> 
<dd>Ignore LDAP errors and continue processing.</dd> 
<dt><b>--deleteoldrdn</b></dt> 
<dd>(Only with <b>--rename</b>:) Delete the old RDN.</dd> 
<dt><b>-a</b>, <b>--deref</b></dt> 
<dd>never|searching|finding|always</dd> 
<dt><b>-d</b>, <b>--discover</b></dt> 
<dd>Auto-detect naming contexts. [2]</dd> 
<dt><b>-A</b>, <b>--empty</b></dt> 
<dd>Don't search, start with empty file. See <b>-o</b>.</dd> 
<dt><b>--encoding</b> [ASCII|UTF-8|binary]</dt> 
<dd>The encoding to allow. Default is UTF-8.</dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>This help.</dd> 
<dt><b>--ldap-conf</b></dt> 
<dd>Always read libldap configuration.</dd> 
<dt><b>-m</b>, <b>--may</b></dt> 
<dd>Show missing optional attributes as comments.</dd> 
<dt><b>-M</b>, <b>--managedsait</b></dt> 
<dd>manageDsaIT control (critical).</dd> 
<dt><b>--noquestions</b></dt> 
<dd>Commit without asking for confirmation.</dd> 
<dt>-!, <b>--noninteractive</b></dt> 
<dd>Never ask any questions.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disable progress output.</dd> 
<dt><b>-R</b>, <b>--read</b> DN</dt> 
<dd>Same as <b>-b</b> DN <b>-s</b> base '(objectclass=*)' + *</dd> 
<dt><b>-Z</b>, <b>--starttls</b></dt> 
<dd>Require startTLS.</dd> 
<dt><b>--tls</b> [never|allow|try|strict]</dt> 
<dd>Level of TLS strictess.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Note every update.</dd>
</dl> <h3>Shortcuts:</h3>
<dl> 
<dt><b>--ldapsearch</b></dt> 
<dd>Short for <b>--quiet</b> <b>--out</b></dd> 
<dt><b>--ldapmodify</b></dt> 
<dd>Short for <b>--noninteractive</b> <b>--in</b></dd> 
<dt><b>--ldapdelete</b></dt> 
<dd>Short for <b>--noninteractive</b> <b>--delete</b></dd> 
<dt><b>--ldapmoddn</b></dt> 
<dd>Short for <b>--noninteractive</b> <b>--rename</b></dd>
</dl>
<p>Environment variables: VISUAL, EDITOR, PAGER.</p> <h3>[1] User names can be specified as distinguished names:</h3>
<dl> 
 
<dd>uid=foo,ou=bar,dc=acme,dc=com</dd> 
 
<dd>or search filters:</dd> 
 
<dd>(uid=foo)</dd> 
 
<dd>Note the use of parenthesis, which can be omitted from search filters usually but are required here. For this searching bind to work, your client library must be configured with appropriate default search parameters.</dd>
</dl>
<p>[2] Repeat the search for each naming context found and present the</p>
<dl> 
<dt>concatenation of all search results.</dt> 
<dd>Conflicts with <b>--base</b>.</dd>
<dd>With <b>--config</b>, show a BASE configuration line for each context.</dd></dl>
<p>A special (offline) option is <b>--diff</b>, which compares two files and writes any changes to standard output in LDIF format.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &quot;ldapvi@lists.askja.de&quot;.</p> <h2>GETTING STARTED</h2>
<p>Assuming a suitably configured LDAP library, run ldapvi without arguments to see all entries available.</p>
<p>Otherwise, try `ldapvi -h HOSTNAME --discover' to query the ROOT DSE for available naming contexts.</p>
<p>Once that works, run `ldapvi -h HOSTNAME --discover --config' to generate sample configuration that can be pasted into ~/.ldaprc or /etc/ldap/ldap.conf.</p>
 <h2>FILE FORMAT</h2>
<p>ldapvi uses an LDIF-like syntax, but not standard LDIF. Please refer to http://www.lichteblau.com/ldapvi/manual.xml#syntax</p>
 <h2>BUGS</h2>
<p>Please report bugs to &lt;ldapvi@lists.askja.de&gt;.</p>
 <h2>SEE ALSO</h2>
<p>http://www.lichteblau.com/ldapvi/manual.xml</p>
 <h2>AUTHOR</h2>
<p>David Lichteblau &lt;david@lichteblau.com&gt;</p>
