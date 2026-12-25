---

title: "ldap_free_urldesc(3)"
name: "ldap_free_urldesc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_free_urldesc/"
description: "ldap_is_ldap_url, ldap_url_parse, ldap_free_urldesc – LDAP Uniform Resource Locator routines"
---

<p>ldap_is_ldap_url, ldap_url_parse, ldap_free_urldesc – LDAP Uniform Resource Locator routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_is_ldap_url( const char *url )
int ldap_url_parse( const char *url, LDAPURLDesc **ludpp )
typedef struct ldap_url_desc {
    char *      lud_scheme;     /* URI scheme */
    char *      lud_host;       /* LDAP host to contact */
    int         lud_port;       /* port on host */
    char *      lud_dn;         /* base for search */
    char **     lud_attrs;      /* list of attributes */
    int         lud_scope;      /* a LDAP_SCOPE_... value */
    char *      lud_filter;     /* LDAP search filter */
    char **     lud_exts;       /* LDAP extensions */
    int         lud_crit_exts;  /* true if any extension is critical */
    /* may contain additional fields for internal use */
} LDAPURLDesc;
void ldap_free_urldesc( LDAPURLDesc *ludp );</code></pre><h2>DESCRIPTION</h2>
<p>These routines support the use of LDAP URLs (Uniform Resource Locators) as detailed in RFC 4516. LDAP URLs look like this:</p>
<pre>  <b>ldap://</b><i>hostport</i><b>/</b><i>dn</i>[<b>?</b><i>attrs</i>[<b>?</b><i>scope</i>[<b>?</b><i>filter</i>[<b>?</b><i>exts</i>]]]]
where:
  <i>hostport</i> is a host name with an optional &quot;:portnumber&quot;
  <i>dn</i> is the search base
  <i>attrs</i> is a comma separated list of attributes to request
  <i>scope</i> is one of these three strings:
    base one sub (default=base)
  <i>filter</i> is filter
  <i>exts</i> are recognized set of LDAP and/or API extensions.
Example:
  ldap://ldap.example.net/dc=example,dc=net?cn,sn?sub?(cn=*)
</pre>
<p>URLs that are wrapped in angle-brackets and/or preceded by &quot;URL:&quot; are also tolerated. Alternative LDAP schemes such as ldaps:// and ldapi:// may be parsed using the below routines as well.</p>
<p><b>ldap_is_ldap_url()</b> returns a non-zero value if <i>url</i> looks like an LDAP URL (as opposed to some other kind of URL). It can be used as a quick check for an LDAP URL; the <b>ldap_url_parse()</b> routine should be used if a more thorough check is needed.</p>
<p><b>ldap_url_parse()</b> breaks down an LDAP URL passed in <i>url</i> into its component pieces. If successful, zero is returned, an LDAP URL description is allocated, filled in, and <i>ludpp</i> is set to point to it. If an error occurs, a non-zero URL error code is returned.</p>
<p><b>ldap_free_urldesc()</b> should be called to free an LDAP URL description that was obtained from a call to <b>ldap_url_parse().</b></p> <h2>SEE ALSO</h2>
<pre><b>ldap</b>(3)
<b>RFC 4516</b> &lt;http://www.rfc-editor.org/rfc/rfc4516.txt&gt;</pre> <h2>ACKNOWLEDGEMENTS</h2><p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
