---

title: "ldapsearch(1)"
name: "ldapsearch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapsearch/"
description: "ldapsearch – LDAP search tool"
---

<p>ldapsearch – LDAP search tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldapsearch [-V[V]] [-d debuglevel] [-n] [-v] [-c] [-u] [-t[t]] [-T path] [-F prefix] [-A] [-L[L[L]]] [-S attribute] [-b searchbase] [-s {base|one|sub|children}] [-a {never|always|search|find}] [-l timelimit] [-z sizelimit] [-f file] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]] filter [attrs...]</code></pre><h2>DESCRIPTION</h2>
<p><i>ldapsearch</i> is a shell-accessible interface to the <b><a href="/docs/linux/man/3-ldap_search_ext/">ldap_search_ext</a></b>(3) library call.</p>
<p><b>ldapsearch</b> opens a connection to an LDAP server, binds, and performs a search using specified parameters. The <i>filter</i> should conform to the string representation for search filters as defined in RFC 4515. If not provided, the default filter, <b>(objectClass=*)</b>, is used.</p>
<p>If <b>ldapsearch</b> finds one or more entries, the attributes specified by <i>attrs</i> are returned. If <b>*</b> is listed, all user attributes are returned. If <b>+</b> is listed, all operational attributes are returned. If no <i>attrs</i> are listed, all user attributes are returned. If only 1.1 is listed, no attributes will be returned.</p>
<p>The search results are displayed using an extended version of LDIF. Option <i>-L</i> controls the format of the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>[<b>V</b>]</dt> 
<dd>Print version info. If <b>-VV</b> is given, exit after providing version info. Otherwise proceed with the specified search</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>. <b>ldapsearch</b> must be compiled with LDAP_DEBUG defined for this option to have any effect.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done, but don't actually perform the search. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Run in verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-c</b></dt> 
<dd>Continuous operation mode. Errors are reported, but ldapsearch will continue with searches. The default is to exit after reporting an error. Only useful in conjunction with <b>-f</b>.</dd> 
<dt><b>-u</b></dt> 
<dd>Include the User Friendly Name form of the Distinguished Name (DN) in the output.</dd> 
<dt><b>-t</b>[<b>t</b>]</dt> 
<dd>A single <b>-t</b> writes retrieved non-printable values to a set of temporary files. This is useful for dealing with values containing non-character data such as jpegPhoto or audio. A second <b>-t</b> writes all retrieved values to files.</dd> 
<dt><b>-T</b><i> path</i></dt> 
<dd>Write temporary files to directory specified by <i>path</i> (default: <b>system default tmp directory</b>). The environment variables <b>TMPDIR</b>, <b>TMP</b>, or <b>TEMP</b> will override the default path.</dd> 
<dt><b>-F</b><i> prefix</i></dt> 
<dd>URL prefix for temporary files. Default is <b>file://</b><i>path</i><b> where</b> <b></b><i>path</i><b> is the </b><b>system default tmp directory</b><b> or the value specified</b> <b>with </b><b>-T</b><b>.</b></dd> 
<dt><b>-A</b></dt> 
<dd>Retrieve attributes only (no values). This is useful when you just want to see if an attribute is present in an entry and are not interested in the specific values.</dd> 
<dt><b>-L</b></dt> 
<dd>Search results are display in LDAP Data Interchange Format detailed in <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5). A single <b>-L</b> restricts the output to LDIFv1. <br/> A second <b>-L</b> disables comments. A third <b>-L</b> disables printing of the LDIF version. The default is to use an extended version of LDIF.</dd> 
<dt><b>-S</b><i> attribute</i></dt> 
<dd>Sort the entries returned based on <i>attribute</i>. The default is not to sort entries returned. If <i>attribute</i> is a zero-length string (&quot;&quot;), the entries are sorted by the components of their Distinguished Name. See <b><a href="/docs/linux/man/3-ldap_sort/">ldap_sort</a></b>(3) for more details. Note that <b>ldapsearch</b> normally prints out entries as it receives them. The use of the <b>-S</b> option defeats this behavior, causing all entries to be retrieved, then sorted, then printed.</dd> 
<dt><b>-b</b><i> searchbase</i></dt> 
<dd>Use <i>searchbase</i> as the starting point for the search instead of the default.</dd> 
<dt><b>-s</b> {<b>base</b>|<b>one</b>|<b>sub</b>|<b>children</b>}</dt> 
<dd>Specify the scope of the search to be one of <b>base</b>, <b>one</b>, <b>sub</b>, or <b>children</b> to specify a base object, one-level, subtree, or children search. The default is <b>sub</b>. Note: <i>children</i> scope requires LDAPv3 subordinate feature extension.</dd> 
<dt><b>-a</b> {<b>never</b>|<b>always</b>|<b>search</b>|<b>find</b>}</dt> 
<dd>Specify how aliases dereferencing is done. Should be one of <b>never</b>, <b>always</b>, <b>search</b>, or <b>find</b> to specify that aliases are never dereferenced, always dereferenced, dereferenced when searching, or dereferenced only when locating the base object for the search. The default is to never dereference aliases.</dd> 
<dt><b>-l</b><i> timelimit</i></dt> 
<dd>wait at most <i>timelimit</i> seconds for a search to complete. A timelimit of <i>0</i> (zero) or <i>none</i> means no limit. A timelimit of <i>max</i> means the maximum integer allowable by the protocol. A server may impose a maximal timelimit which only the root user may override.</dd> 
<dt><b>-z</b><i> sizelimit</i></dt> 
<dd>retrieve at most <i>sizelimit</i> entries for a search. A sizelimit of <i>0</i> (zero) or <i>none</i> means no limit. A sizelimit of <i>max</i> means the maximum integer allowable by the protocol. A server may impose a maximal sizelimit which only the root user may override.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Read a series of lines from <i>file</i>, performing one LDAP search for each line. In this case, the <i>filter</i> given on the command line is treated as a pattern where the first and only occurrence of <b>%s</b> is replaced with a line from <i>file</i>. Any other occurrence of the the <b>%</b> character in the pattern will be regarded as an error. Where it is desired that the search filter include a <b>%</b> character, the character should be encoded as <b>\25</b> (see RFC 4515). If <i>file</i> is a single <b>-</b> character, then the lines are read from standard input. <b>ldapsearch</b> will exit when the first non-successful search result is returned, unless <b>-c</b> is used.</dd> 
<dt><b>-M</b>[<b>M</b>]</dt> 
<dd>Enable manage DSA IT control. <b>-MM</b> makes control critical.</dd> 
<dt><b>-x</b></dt> 
<dd>Use simple authentication instead of SASL.</dd> 
<dt><b>-D</b><i> binddn</i></dt> 
<dd>Use the Distinguished Name <i>binddn</i> to bind to the LDAP directory. For SASL binds, the server is expected to ignore this value.</dd> 
<dt><b>-W</b></dt> 
<dd>Prompt for simple authentication. This is used instead of specifying the password on the command line.</dd> 
<dt><b>-w</b><i> passwd</i></dt> 
<dd>Use <i>passwd</i> as the password for simple authentication.</dd> 
<dt><b>-y</b><i> passwdfile</i></dt> 
<dd>Use complete contents of <i>passwdfile</i> as the password for simple authentication.</dd> 
<dt><b>-H</b><i> ldapuri</i></dt> 
<dd>Specify URI(s) referring to the ldap server(s); a list of URI, separated by whitespace or commas is expected; only the protocol/host/port fields are allowed. As an exception, if no host/port is specified, but a DN is, the DN is used to look up the corresponding host(s) using the DNS SRV records, according to RFC 2782. The DN must be a non-empty sequence of AVAs whose attribute type is &quot;dc&quot; (domain component), and must be escaped according to RFC 2396.</dd> 
<dt><b>-P</b> {<b>2</b>|<b>3</b>}</dt> 
<dd>Specify the LDAP protocol version to use.</dd> 
<dt><b>-e</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
 
<dt><b>-E</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd> <p>Specify general extensions with <b>-e</b> and search extensions with <b>-E</b>. ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
  !authzid=&lt;authzid&gt;    (&quot;dn:&lt;dn&gt;&quot; or &quot;u:&lt;user&gt;&quot;)
  [!]bauthzid           (RFC 3829 authzid control)
  [!]chaining[=&lt;resolve&gt;[/&lt;cont&gt;]]
  [!]manageDSAit
  [!]noop
  ppolicy
  [!]postread[=&lt;attrs&gt;] (a comma-separated attribute list)
  [!]preread[=&lt;attrs&gt;]  (a comma-separated attribute list)
  [!]relax
  sessiontracking[=&lt;username&gt;]
  abandon,cancel,ignore (SIGINT sends abandon/cancel,
  or ignores response; if critical, doesn't wait for SIGINT.
  not really controls)</pre> <p>Search extensions:</p> <pre>  !dontUseCopy
  [!]domainScope                       (domain scope)
  [!]mv=&lt;filter&gt;                       (matched values filter)
  [!]pr=&lt;size&gt;[/prompt|noprompt]       (paged results/prompt)
  [!]sss=[-]&lt;attr[:OID]&gt;[/[-]&lt;attr[:OID]&gt;...]  (server side sorting)
  [!]subentries[=true|false]           (subentries)
  [!]sync=ro[/&lt;cookie&gt;]                (LDAP Sync refreshOnly)
          rp[/&lt;cookie&gt;][/&lt;slimit&gt;]     (LDAP Sync refreshAndPersist)
  [!]vlv=&lt;before&gt;/&lt;after&gt;(/&lt;offset&gt;/&lt;count&gt;|:&lt;value&gt;)  (virtual list view)
  [!]deref=derefAttr:attr[,attr[...]][;derefAttr:attr[,attr[...]]]
  [!]&lt;oid&gt;[=:&lt;value&gt;|=::&lt;b64value&gt;]</pre> </dd> 
<dt><b>-o</b><i> opt</i><b>[=</b><i>optparam</i><b>]</b></dt> 
<dd> <p>Specify any <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5) option or one of the following:</p> <pre>  nettimeout=&lt;timeout&gt;  (in seconds, or &quot;none&quot; or &quot;max&quot;)
  ldif_wrap=&lt;width&gt;     (in columns, or &quot;no&quot; for no wrapping)</pre>  </dd> 
<dt><b>-O</b><i> security-properties</i></dt> 
<dd>Specify SASL security properties.</dd> 
<dt><b>-I</b></dt> 
<dd>Enable SASL Interactive mode. Always prompt. Default is to prompt only as needed.</dd> 
<dt><b>-Q</b></dt> 
<dd>Enable SASL Quiet mode. Never prompt.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not use reverse DNS to canonicalize SASL host name.</dd> 
<dt><b>-U</b><i> authcid</i></dt> 
<dd>Specify the authentication ID for SASL bind. The form of the ID depends on the actual SASL mechanism used.</dd> 
<dt><b>-R</b><i> realm</i></dt> 
<dd>Specify the realm of authentication ID for SASL bind. The form of the realm depends on the actual SASL mechanism used.</dd> 
<dt><b>-X</b><i> authzid</i></dt> 
<dd>Specify the requested authorization ID for SASL bind. <i>authzid</i> must be one of the following formats: <b>dn:</b><i>&lt;distinguished name&gt;</i> or <b>u:</b><i>&lt;username&gt;</i></dd> 
<dt><b>-Y</b><i> mech</i></dt> 
<dd>Specify the SASL mechanism to be used for authentication. If it's not specified, the program will choose the best mechanism the server knows.</dd> 
<dt><b>-Z</b>[<b>Z</b>]</dt> 
<dd>Issue StartTLS (Transport Layer Security) extended operation. If you use <b>-ZZ</b>, the command will require the operation to be successful.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>If one or more entries are found, each entry is written to standard output in LDAP Data Interchange Format or <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5):</p>

<pre>    version: 1
    # bjensen, example, net
    dn: uid=bjensen,dc=example,dc=net
    objectClass: person
    objectClass: dcObject
    uid: bjensen
    cn: Barbara Jensen
    sn: Jensen
    ...</pre>
<p>If the <b>-t</b> option is used, the URI of a temporary file is used in place of the actual value. If the <b>-A</b> option is given, only the &quot;attributename&quot; part is written.</p> <h2>EXAMPLE</h2>
<p>The following command:</p>

<pre>    ldapsearch -LLL &quot;(sn=smith)&quot; cn sn telephoneNumber</pre>
<p>will perform a subtree search (using the default search base and other parameters defined in <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5)) for entries with a surname (sn) of smith. The common name (cn), surname (sn) and telephoneNumber values will be retrieved and printed to standard output. The output might look something like this if two entries are found:</p>

<pre>    dn: uid=jts,dc=example,dc=com
    cn: John Smith
    cn: John T. Smith
    sn: Smith
    sn;lang-en: Smith
    sn;lang-de: Schmidt
    telephoneNumber: 1 555 123-4567
    dn: uid=sss,dc=example,dc=com
    cn: Steve Smith
    cn: Steve S. Smith
    sn: Smith
    sn;lang-en: Smith
    sn;lang-de: Schmidt
    telephoneNumber: 1 555 765-4321</pre>
<p>The command:</p>

<pre>    ldapsearch -LLL -u -t &quot;(uid=xyz)&quot; jpegPhoto audio</pre>
<p>will perform a subtree search using the default search base for entries with user id of &quot;xyz&quot;. The user friendly form of the entry's DN will be output after the line that contains the DN itself, and the jpegPhoto and audio values will be retrieved and written to temporary files. The output might look like this if one entry with one value for each of the requested attributes is found:</p>

<pre>    dn: uid=xyz,dc=example,dc=com
    ufn: xyz, example, com
    audio:&lt; file:///tmp/ldapsearch-audio-a19924
    jpegPhoto:&lt; file:///tmp/ldapsearch-jpegPhoto-a19924</pre>
<p>This command:</p>

<pre>    ldapsearch -LLL -s one -b &quot;c=US&quot; &quot;(o=University*)&quot; o description</pre>
<p>will perform a one-level search at the c=US level for all entries whose organization name (o) begins with <b>University</b>. The organization name and description attribute values will be retrieved and printed to standard output, resulting in output similar to this:</p>

<pre>    dn: o=University of Alaska Fairbanks,c=US
    o: University of Alaska Fairbanks
    description: Naturally Inspiring
    description: leaf node only
    dn: o=University of Colorado at Boulder,c=US
    o: University of Colorado at Boulder
    description: No personnel information
    description: Institution of education and research
    dn: o=University of Colorado at Denver,c=US
    o: University of Colorado at Denver
    o: UCD
    o: CU/Denver
    o: CU-Denver
    description: Institute for Higher Learning and Research
    dn: o=University of Florida,c=US
    o: University of Florida
    o: UFl
    description: Warper of young minds
    ...</pre> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/1-ldapdelete/">ldapdelete</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodrdn/">ldapmodrdn</a></b>(1), <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_search_ext/">ldap_search_ext</a></b>(3), <b><a href="/docs/linux/man/3-ldap_sort/">ldap_sort</a></b>(3)</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
