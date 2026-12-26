---

title: "ldapurl(1)"
name: "ldapurl"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapurl/"
description: "ldapurl – LDAP URL formatting tool"
---

<p>ldapurl – LDAP URL formatting tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldapurl [-a attrs] [-b searchbase] [-e [!]ext[=extparam]] [-E [!]ext[=extparam]] [-f filter] [-H ldapuri] [-h ldaphost] [-p ldapport] [-s {base|one|sub|children}] [-S scheme]</code></pre><h2>DESCRIPTION</h2>
<p><i>ldapurl</i> is a command that allows one to either compose or decompose LDAP URIs.</p>
<p>When invoked with the <b>-H</b> option, <b>ldapurl</b> extracts the components of the <i>ldapuri</i> option argument, unescaping hex-escaped chars as required. It basically acts as a frontend to the <b><a href="/docs/linux/man/3-ldap_url_parse/">ldap_url_parse</a></b>(3) call. Otherwise, it builds an LDAP URI based on the components passed with the appropriate options, performing the inverse operation. Option <b>-H</b> is incompatible with options <b>-a</b>, <b>-b</b>, <b>-E</b>, <b>-f</b>, <b>-H</b>, <b>-h</b>, <b>-p</b>, <b>-S</b>, and <b>-s</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> attrs</i></dt> 
<dd>Set a comma-separated list of attribute selectors.</dd> 
<dt><b>-b</b><i> searchbase</i></dt> 
<dd>Set the <i>searchbase</i>.</dd> 
<dt><b>-e</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd> <p>Specify general extensions with <b>-e</b> ´<b>!</b>´ indicates criticality.</p> <p>General extensions:</p> <pre>  [!]assert=&lt;filter&gt;    (an RFC 4515 Filter)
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
  not really controls)</pre>  </dd> 
<dt><b>-E</b> [<b>!</b>]<b><i>ext</i></b>[<b>=<i>extparam</i></b>]</dt> 
<dd>Set URL extensions; incompatible with <b>-H</b>.</dd> 
<dt><b>-f</b><i> filter</i></dt> 
<dd>Set the URL filter. No particular check on conformity with RFC 4515 LDAP filters is performed, but the value is hex-escaped as required.</dd> 
<dt><b>-H</b><i> ldapuri</i></dt> 
<dd>Specify URI to be exploded.</dd> 
<dt><b>-h</b><i> ldaphost</i></dt> 
<dd>Set the host.</dd> 
<dt><b>-p</b><i> ldapport</i></dt> 
<dd>Set the TCP port.</dd> 
<dt><b>-S</b><i> scheme</i></dt> 
<dd>Set the URL scheme. Defaults for other fields, like <i>ldapport</i>, may depend on the value of <i>scheme</i>.</dd> 
<dt><b>-s</b> {<b>base</b>|<b>one</b>|<b>sub</b>|<b>children</b>}</dt> 
<dd>Specify the scope of the search to be one of <b>base</b>, <b>one</b>, <b>sub</b>, or <b>children</b> to specify a base object, one-level, subtree, or children search. The default is <b>sub</b>. Note: <b>children</b> scope requires LDAPv3 subordinate feature extension.  </dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>If the <b>-H</b> option is used, the <i>ldapuri</i> supplied is exploded in its components, which are printed to standard output in an LDIF-like form.</p>
<p>Otherwise, the URI built using the values passed with the other options is printed to standard output.</p> <h2>EXAMPLE</h2>
<p>The following command:</p>

<pre>    ldapurl -h ldap.example.com -b dc=example,dc=com -s sub -f &quot;(cn=Some One)&quot;</pre>
<p>returns</p>

<pre>    ldap://ldap.example.com:389/dc=example,dc=com??sub?(cn=Some%20One)</pre>
<p>The command:</p>

<pre>    ldapurl -H ldap://ldap.example.com:389/dc=example,dc=com??sub?(cn=Some%20One)</pre>
<p>returns</p>

<pre>    scheme: ldap
    host: ldap.example.com
    port: 389
    dn: dc=example,dc=com
    scope: sub
    filter: (cn=Some One)</pre> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_url_parse/">ldap_url_parse</a></b>(3),</p> <h2>AUTHOR</h2>
<p>The OpenLDAP Project &lt;http://www.openldap.org/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
