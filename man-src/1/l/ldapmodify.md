---

title: "ldapmodify(1)"
name: "ldapmodify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapmodify/"
description: "ldapmodify, ldapadd – LDAP modify entry and LDAP add entry tools"
---

<p>ldapmodify, ldapadd – LDAP modify entry and LDAP add entry tools</p> <h2>SYNOPSIS</h2>
<p>ldapmodify [-V[V]] [-d debuglevel] [-n] [-v] [-a] [-c] [-f file] [-j lineno] [-S file] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]]</p><p>ldapadd [-V[V]] [-d debuglevel] [-n] [-v] [-c] [-f file] [-j lineno] [-S file] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]]</p><h2>DESCRIPTION</h2>
<p><b>ldapmodify</b> is a shell-accessible interface to the <b><a href="/docs/linux/man/3-ldap_add_ext/">ldap_add_ext</a></b>(3), <b><a href="/docs/linux/man/3-ldap_modify_ext/">ldap_modify_ext</a></b>(3), <b><a href="/docs/linux/man/3-ldap_delete_ext/">ldap_delete_ext</a></b>(3) and <b><a href="/docs/linux/man/3-ldap_rename/">ldap_rename</a></b>(3). library calls. <b>ldapadd</b> is implemented as a hard link to the ldapmodify tool. When invoked as <b>ldapadd</b> the <b>-a</b> (add new entry) flag is turned on automatically.</p>
<p><b>ldapmodify</b> opens a connection to an LDAP server, binds, and modifies or adds entries. The entry information is read from standard input or from <i>file</i> through the use of the <b>-f</b> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>[<b>V</b>]</dt> 
<dd>Print version info. If <b>-VV</b> is given, only the version information is printed.</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>. <b>ldapmodify</b> must be compiled with LDAP_DEBUG defined for this option to have any effect.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done, but don't actually modify entries. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Use verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-a</b></dt> 
<dd>Add new entries. The default for <b>ldapmodify</b> is to modify existing entries. If invoked as <b>ldapadd</b>, this flag is always set.</dd> 
<dt><b>-c</b></dt> 
<dd>Continuous operation mode. Errors are reported, but <b>ldapmodify</b> will continue with modifications. The default is to exit after reporting an error.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Read the entry modification information from <i>file</i> instead of from standard input.</dd> 
<dt><b>-j</b><i> lineno</i></dt> 
<dd>Jump to the specified line number in the LDIF file before processing any entries. This allows a load that was aborted due to errors in the input LDIF to be resumed after the errors are corrected.</dd> 
<dt><b>-S</b><i> file</i></dt> 
<dd>Add or change records which were skipped due to an error are written to <i>file</i> and the error message returned by the server is added as a comment. Most useful in conjunction with <b>-c</b>.</dd> 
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
<dd>Specify URI(s) referring to the ldap server(s); only the protocol/host/port fields are allowed; a list of URI, separated by whitespace or commas is expected.</dd> 
<dt><b>-P</b> {<b>2</b>|<b>3</b>}</dt> 
<dd>Specify the LDAP protocol version to use.</dd> 
<dt><b>-e</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
 
<dt><b>-E</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd> <p>Specify general extensions with <b>-e</b> and modify extensions with <b>-E</b>. ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre> <p>Modify extensions:</p> <pre>  [!]txn[=abort|commit]</pre> </dd> 
<dt><b>-o</b><i> opt</i><b>[=</b><i>optparam</i><b>]]</b></dt> 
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
</dl> <h2>INPUT FORMAT</h2>
<p>The contents of <i>file</i> (or standard input if no <b>-f</b> flag is given on the command line) must conform to the format defined in <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5) (LDIF as defined in RFC 2849).</p> <h2>EXAMPLES</h2>
<p>Assuming that the file <b>/tmp/entrymods</b> exists and has the contents:</p>

<pre>    dn: cn=Modify Me,dc=example,dc=com
    changetype: modify
    replace: mail
    mail: modme@example.com
    -
    add: title
    title: Grand Poobah
    -
    add: jpegPhoto
    jpegPhoto:&lt; file:///tmp/modme.jpeg
    -
    delete: description
    -</pre>
<p>the command:</p>

<pre>    ldapmodify -f /tmp/entrymods</pre>
<p>will replace the contents of the &quot;Modify Me&quot; entry's <i>mail</i> attribute with the value &quot;modme@example.com&quot;, add a <i>title</i> of &quot;Grand Poobah&quot;, and the contents of the file &quot;/tmp/modme.jpeg&quot; as a <i>jpegPhoto</i>, and completely remove the <i>description</i> attribute.</p>
<p>Assuming that the file <b>/tmp/newentry</b> exists and has the contents:</p>

<pre>    dn: cn=Barbara Jensen,dc=example,dc=com
    objectClass: person
    cn: Barbara Jensen
    cn: Babs Jensen
    sn: Jensen
    title: the world's most famous mythical manager
    mail: bjensen@example.com
    uid: bjensen</pre>
<p>the command:</p>

<pre>    ldapadd -f /tmp/newentry</pre>
<p>will add a new entry for Babs Jensen, using the values from the file <b>/tmp/newentry.</b></p>
<p>Assuming that the file <b>/tmp/entrymods</b> exists and has the contents:</p>

<pre>    dn: cn=Barbara Jensen,dc=example,dc=com
    changetype: delete</pre>
<p>the command:</p>

<pre>    ldapmodify -f /tmp/entrymods</pre>
<p>will remove Babs Jensen's entry.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/1-ldapdelete/">ldapdelete</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodrdn/">ldapmodrdn</a></b>(1), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_add_ext/">ldap_add_ext</a></b>(3), <b><a href="/docs/linux/man/3-ldap_delete_ext/">ldap_delete_ext</a></b>(3), <b><a href="/docs/linux/man/3-ldap_modify_ext/">ldap_modify_ext</a></b>(3), <b>ldap_modrdn_ext</b>(3), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5).</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
