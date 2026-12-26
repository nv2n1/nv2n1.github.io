---

title: "ldapexop(1)"
name: "ldapexop"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapexop/"
description: "ldapexop – issue LDAP extended operations"
---

<p>ldapexop – issue LDAP extended operations</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapexop [-V[V]] [-d debuglevel] [-n] [-v] [-f file] [-x] [-D binddn] [-W] [-w passwd] [-y passwdfile] [-H URI] [-e [!]ext[=extparam]] [-o opt[=optparam]] [-O security-properties] [-I] [-Q] [-N] [-U authcid] [-R realm] [-X authzid] [-Y mech] [-Z[Z]] {oid | oid:data | oid::b64data | whoami | cancel cancel-id | refresh DN [ttl]}</code></pre><h2>DESCRIPTION</h2>
<p>ldapexop issues the LDAP extended operation specified by <b>oid</b> or one of the special keywords <b>whoami</b>, <b>cancel</b>, or <b>refresh</b>.</p>
<p>Additional data for the extended operation can be passed to the server using <i>data</i> or base-64 encoded as <i>b64data</i> in the case of <b>oid</b>, or using the additional parameters in the case of the specially named extended operations above.</p>
<p>Please note that ldapexop behaves differently for the same extended operation when it was given as an OID or as a specially named operation:</p>
<p>Calling ldapexop with the OID of the <b>whoami</b> (RFC 4532) extended operation</p>
<pre>  ldapexop [&lt;options&gt;] 1.3.6.1.4.1.4203.1.11.3
</pre><p>yields</p><pre>  # extended operation response
  data:: &lt;base64 encoded response data&gt;
</pre><p>while calling it with the keyword <b>whoami</b></p><pre>  ldapexop [&lt;options&gt;] whoami
</pre><p>results in</p><pre>  dn:&lt;client's identity&gt;
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b><i>[</i><b>V</b><i>]</i></dt> 
<dd>Print version info. If<b>-VV</b> is given, only the version information is printed.</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Set the LDAP debugging level to <i>debuglevel</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Show what would be done but don't actually do it. Useful for debugging in conjunction with <b>-v</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Run in verbose mode, with many diagnostics written to standard output.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Read operations from <i>file</i>.</dd> 
<dt><b>-x</b></dt> 
<dd>Use simple authentication instead of SASL.</dd> 
<dt><b>-D</b><i> binddn</i></dt> 
<dd>Use the Distinguished Name <i>binddn</i> to bind to the LDAP directory.</dd> 
<dt><b>-W</b></dt> 
<dd>Prompt for simple authentication. This is used instead of specifying the password on the command line.</dd> 
<dt><b>-w</b><i> passwd</i></dt> 
<dd>Use <i>passwd</i> as the password for simple authentication.</dd> 
<dt><b>-y</b><i> passwdfile</i></dt> 
<dd>Use complete contents of <i>passwdfile</i> as the password for simple authentication.</dd> 
<dt><b>-H</b><i> URI</i></dt> 
<dd>Specify URI(s) referring to the ldap server(s); only the protocol/host/port fields are allowed; a list of URI, separated by whitespace or commas is expected.</dd> 
<dt><b>-e</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd>Specify general extensions. ´!´ indicates criticality. <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre> </dd> 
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
<dd>Specify the SASL mechanism to be used for authentication. Without this option, the program will choose the best mechanism the server knows.</dd> 
<dt><b>-Z</b>[<b>Z</b>]</dt> 
<dd>Issue StartTLS (Transport Layer Security) extended operation. Giving it twice (<b>-ZZ</b>) will require the operation to be successful.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap_extended_operation_s/">ldap_extended_operation_s</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Peter Marschall based on <b>ldapexop</b>'s usage message and a few tests with <b>ldapexop</b>. Do not expect it to be complete or absolutely correct.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
