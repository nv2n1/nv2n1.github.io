---

title: "ldapmodrdn(1)"
name: "ldapmodrdn"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapmodrdn/"
description: "ldapmodrdn – LDAP rename entry tool"
---

<p>ldapmodrdn – LDAP rename entry tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldapmodrdn [-V[V]] [-d debuglevel] [-n] [-v] [-r] [-s newsup] [-c] [-f file] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]] [dn rdn]</code></pre><h2>DESCRIPTION</h2>
<p><b>ldapmodrdn</b> is a shell-accessible interface to the <b><a href="/docs/linux/man/3-ldap_rename/">ldap_rename</a></b>(3) library call.</p>
<p><b>ldapmodrdn</b> opens a connection to an LDAP server, binds, and modifies the RDN of entries. The entry information is read from standard input, from <i>file</i> through the use of the -<i>f</i> option, or from the command-line pair <i>dn</i> and <i>rdn</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>[<b>V</b>]</dt> 
<dd>Print version info. If <b>-VV</b> is given, only the version information is printed.</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>. <b>ldapmodrdn</b> must be compiled with LDAP_DEBUG defined for this option to have any effect.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done, but don't actually change entries. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Use verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove old RDN values from the entry. Default is to keep old values.</dd> 
<dt><b>-s</b><i> newsup</i></dt> 
<dd>Specify a new superior entry. (I.e., move the target entry and make it a child of the new superior.) This option is not supported in LDAPv2.</dd> 
<dt><b>-c</b></dt> 
<dd>Continuous operation mode. Errors are reported, but ldapmodrdn will continue with modifications. The default is to exit after reporting an error.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Read the entry modification information from <i>file</i> instead of from standard input or the command-line.</dd> 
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
<dd> <p>Specify general extensions with <b>-e</b> and modrdn extensions with <b>-E</b>. ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre> <p>Modrdn extensions:</p> <pre>  (none)</pre> </dd> 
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
</dl> <h2>INPUT FORMAT</h2>
<p>If the command-line arguments <i>dn</i> and <i>rdn</i> are given, <i>rdn</i> will replace the RDN of the entry specified by the DN, <i>dn</i>.</p>
<p>Otherwise, the contents of <i>file</i> (or standard input if no <b>-f</b> flag is given) should consist of one or more entries.</p>

<pre>    Distinguished Name (DN)
    Relative Distinguished Name (RDN)</pre>
<p>One or more blank lines may be used to separate each DN/RDN pair.</p> <h2>EXAMPLE</h2>
<p>Assuming that the file <b>/tmp/entrymods</b> exists and has the contents:</p>

<pre>    cn=Modify Me,dc=example,dc=com
    cn=The New Me</pre>
<p>the command:</p>

<pre>    ldapmodrdn -r -f /tmp/entrymods</pre>
<p>will change the RDN of the &quot;Modify Me&quot; entry from &quot;Modify Me&quot; to &quot;The New Me&quot; and the old cn, &quot;Modify Me&quot; will be removed.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ldapadd/">ldapadd</a></b>(1), <b><a href="/docs/linux/man/1-ldapdelete/">ldapdelete</a></b>(1), <b><a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a></b>(1), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_rename/">ldap_rename</a></b>(3)</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
