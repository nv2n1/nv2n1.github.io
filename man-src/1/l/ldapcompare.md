---

title: "ldapcompare(1)"
name: "ldapcompare"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapcompare/"
description: "ldapcompare – LDAP compare tool"
---

<p>ldapcompare – LDAP compare tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldapcompare [-V[V]] [-d debuglevel] [-n] [-v] [-z] [-M[M]] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H ldapuri] [-P {2|3}] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]] DN {attr:value | attr::b64value}</code></pre><h2>DESCRIPTION</h2>
<p><i>ldapcompare</i> is a shell-accessible interface to the <b><a href="/docs/linux/man/3-ldap_compare_ext/">ldap_compare_ext</a></b>(3) library call.</p>
<p><b>ldapcompare</b> opens a connection to an LDAP server, binds, and performs a compare using specified parameters. The <i>DN</i> should be a distinguished name in the directory. <i>Attr</i> should be a known attribute. If followed by one colon, the assertion <i>value</i> should be provided as a string. If followed by two colons, the base64 encoding of the value is provided. The result code of the compare is provided as the exit code and, unless ran with <b>-z</b>, the program prints TRUE, FALSE, or UNDEFINED on standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>[<b>V</b>]</dt> 
<dd>Print version info. If <b>-VV</b> is given, only the version information is printed.</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>. <b>ldapcompare</b> must be compiled with LDAP_DEBUG defined for this option to have any effect.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done, but don't actually perform the compare. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Run in verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-z</b></dt> 
<dd>Run in quiet mode, no output is written. You must check the return status. Useful in shell scripts.</dd> 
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
<dd>Use complete contents of <i>passwdfile</i> as the password for simple authentication. Note that <i>complete</i> means that any leading or trailing whitespaces, including newlines, will be considered part of the password and, unlike other software, they will not be stripped. As a consequence, passwords stored in files by commands like <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) will not behave as expected, since <b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) by default appends a trailing newline to the echoed string. The recommended portable way to store a cleartext password in a file for use with this option is to use <b><a href="/docs/linux/man/8-slappasswd/">slappasswd</a></b>(8) with <i>{CLEARTEXT}</i> as hash and the option <b>-n</b>.</dd> 
<dt><b>-H</b><i> ldapuri</i></dt> 
<dd>Specify URI(s) referring to the ldap server(s); only the protocol/host/port fields are allowed; a list of URI, separated by whitespace or commas is expected.</dd> 
<dt><b>-P</b> {<b>2</b>|<b>3</b>}</dt> 
<dd>Specify the LDAP protocol version to use.</dd> 
<dt><b>-e</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
 
<dt><b>-E</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd> <p>Specify general extensions with <b>-e</b> and compare extensions with <b>-E</b>. ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre> <p>Compare extensions:</p> <pre>  !dontUseCopy</pre> </dd> 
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
</dl> <h2>EXAMPLES</h2>
<pre>    ldapcompare &quot;uid=babs,dc=example,dc=com&quot;  sn:Jensen
    ldapcompare &quot;uid=babs,dc=example,dc=com&quot;  sn::SmVuc2Vu</pre>
<p>are all equivalent.</p> <h2>LIMITATIONS</h2>
<p>Requiring the value be passed on the command line is limiting and introduces some security concerns. The command should support a mechanism to specify the location (file name or URL) to read the value from.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_compare_ext/">ldap_compare_ext</a></b>(3)</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
