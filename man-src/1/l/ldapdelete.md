---

title: "ldapdelete(1)"
name: "ldapdelete"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapdelete/"
description: "ldapdelete – LDAP delete entry tool"
---

<p>ldapdelete – LDAP delete entry tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldapdelete [-V[V]] [-d debuglevel] [-n] [-v] [-c] [-f file] [-r] [-z sizelimit] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]] [DN [...]]</code></pre><h2>DESCRIPTION</h2>
<p><i>ldapdelete</i> is a shell-accessible interface to the <b><a href="/docs/linux/man/3-ldap_delete_ext/">ldap_delete_ext</a></b>(3) library call.</p>
<p><b>ldapdelete</b> opens a connection to an LDAP server, binds, and deletes one or more entries. If one or more <i>DN</i> arguments are provided, entries with those Distinguished Names are deleted. Each <i>DN</i> should be provided using the LDAPv3 string representation as defined in RFC 4514. If no <i>DN</i> arguments are provided, a list of DNs is read from standard input (or from <i>file</i> if the <b>-f</b> flag is used).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>[<b>V</b>]</dt> 
<dd>Print version info. If <b>-VV</b> is given, only the version information is printed.</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>. <b>ldapdelete</b> must be compiled with LDAP_DEBUG defined for this option to have any effect.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done, but don't actually delete entries. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Use verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-c</b></dt> 
<dd>Continuous operation mode. Errors are reported, but <b>ldapdelete</b> will continue with deletions. The default is to exit after reporting an error.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Read a series of DNs from <i>file</i>, one per line, performing an LDAP delete for each.</dd> 
<dt><b>-r</b></dt> 
<dd>Do a recursive delete. If the DN specified isn't a leaf, its children, and all their children are deleted down the tree. No verification is done, so if you add this switch, ldapdelete will happily delete large portions of your tree. Use with care.</dd> 
<dt><b>-z</b><i> sizelimit</i></dt> 
<dd>Use <i>sizelimit</i> when searching for children DN to delete, to circumvent any server-side size limit. Only useful in conjunction with <b>-r</b>.</dd> 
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
<dd> <p>Specify general extensions with <b>-e</b> and delete extensions with <b>-E</b>. ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre> <p>Delete extensions:</p> <pre>  (none)</pre> </dd> 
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
<dd>Specify the authentication ID for SASL bind. The form of the identity depends on the actual SASL mechanism used.</dd> 
<dt><b>-R</b><i> realm</i></dt> 
<dd>Specify the realm of authentication ID for SASL bind. The form of the realm depends on the actual SASL mechanism used.</dd> 
<dt><b>-X</b><i> authzid</i></dt> 
<dd>Specify the requested authorization ID for SASL bind. <i>authzid</i> must be one of the following formats: <b>dn:</b><i>&lt;distinguished name&gt;</i> or <b>u:</b><i>&lt;username&gt;</i></dd> 
<dt><b>-Y</b><i> mech</i></dt> 
<dd>Specify the SASL mechanism to be used for authentication. If it's not specified, the program will choose the best mechanism the server knows.</dd> 
<dt><b>-Z</b>[<b>Z</b>]</dt> 
<dd>Issue StartTLS (Transport Layer Security) extended operation. If you use <b>-ZZ</b>, the command will require the operation to be successful.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following command:</p>

<pre>    ldapdelete &quot;cn=Delete Me,dc=example,dc=com&quot;</pre>
<p>will attempt to delete the entry named &quot;cn=Delete Me,dc=example,dc=com&quot;. Of course it would probably be necessary to supply authentication credentials.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5), <b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodrdn/">ldapmodrdn</a></b>(1), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_delete_ext/">ldap_delete_ext</a></b>(3)</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
