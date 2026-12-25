---

title: "ldap_dn2ad_canonical(3)"
name: "ldap_dn2ad_canonical"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_dn2ad_canonical/"
description: "ldap_get_dn, ldap_explode_dn, ldap_explode_rdn, ldap_dn2ufn – LDAP DN handling routines"
---

<p>ldap_get_dn, ldap_explode_dn, ldap_explode_rdn, ldap_dn2ufn – LDAP DN handling routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
char *ldap_get_dn( LDAP *ld, LDAPMessage *entry )
int ldap_str2dn( const char *str, LDAPDN *dn, unsigned flags )
void ldap_dnfree( LDAPDN dn )
int ldap_dn2str( LDAPDN dn, char **str, unsigned flags )
char **ldap_explode_dn( const char *dn, int notypes )
char **ldap_explode_rdn( const char *rdn, int notypes )
char *ldap_dn2ufn( const char * dn )
char *ldap_dn2dcedn( const char * dn )
char *ldap_dcedn2dn( const char * dn )
char *ldap_dn2ad_canonical( const char * dn )</code></pre><h2>DESCRIPTION</h2>
<p>These routines allow LDAP entry names (Distinguished Names, or DNs) to be obtained, parsed, converted to a user-friendly form, and tested. A DN has the form described in RFC 4414 &quot;Lightweight Directory Access Protocol (LDAP): String Representation of Distinguished Names&quot;.</p>
<p>The <b>ldap_get_dn()</b> routine takes an <i>entry</i> as returned by <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_next_entry/">ldap_next_entry</a></b>(3) and returns a copy of the entry's DN. Space for the DN will be obtained dynamically and should be freed by the caller using <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3).</p>
<p><b>ldap_str2dn()</b> parses a string representation of a distinguished name contained in <b>str</b> into its components, which are stored in <b>dn</b> as <b>ldap_ava</b> structures, arranged in <b>LDAPAVA,</b> <b>LDAPRDN,</b> and <b>LDAPDN</b> terms. Space for <b>dn</b> will be obtained dynamically and should be freed by the caller using <b><a href="/docs/linux/man/3-ldap_dnfree/">ldap_dnfree</a></b>(3). The <b>LDAPDN</b> is defined as:</p>
<pre><b>typedef struct ldap_ava {</b>
<b>    struct berval la_attr;</b>
<b>    struct berval la_value;</b>
<b>    unsigned la_flags;</b>
<b>} LDAPAVA;</b>
<b>typedef LDAPAVA** LDAPRDN;</b>
<b>typedef LDAPRDN* LDAPDN;</b>
</pre><p>The attribute types and the attribute values are not normalized. The <b>la_flags</b> can be either <b>LDAP_AVA_STRING</b> or <b>LDAP_AVA_BINARY,</b> the latter meaning that the value is BER/DER encoded and thus must be represented as, quoting from RFC 4514, &quot; ... an octothorpe character ('#' ASCII 35) followed by the hexadecimal representation of each of the bytes of the BER encoding of the X.500 AttributeValue.&quot; The <b>flags</b> parameter to <b>ldap_str2dn()</b> can be</p>
<pre>	LDAP_DN_FORMAT_LDAPV3
	LDAP_DN_FORMAT_LDAPV2
	LDAP_DN_FORMAT_DCE
</pre><p>which defines what DN syntax is expected (according to RFC 4514, RFC 1779 and DCE, respectively). The format can be <i>OR</i>ed to the flags</p>
<pre>	LDAP_DN_P_NO_SPACES
	LDAP_DN_P_NO_SPACE_AFTER_RDN
	...
	LDAP_DN_PEDANTIC
</pre><p>The latter is a shortcut for all the previous limitations.</p><p><b>LDAP_DN_P_NO_SPACES</b> does not allow extra spaces in the dn; the default is to silently eliminate spaces around AVA separators ('='), RDN component separators ('+' for LDAPv3/LDAPv2 or ',' for DCE) and RDN separators (',' LDAPv3/LDAPv2 or '/' for DCE).</p>
<p><b>LDAP_DN_P_NO_SPACE_AFTER_RDN</b> does not allow a single space after RDN separators.</p>
<p><b>ldap_dn2str()</b> performs the inverse operation, yielding in <b>str</b> a string representation of <b>dn.</b> It allows the same values for <b>flags</b> as <b>ldap_str2dn(),</b> plus</p>

<pre>	LDAP_DN_FORMAT_UFN
	LDAP_DN_FORMAT_AD_CANONICAL
</pre><p>for user-friendly naming (RFC 1781) and AD canonical.</p><p>The following routines are viewed as deprecated in favor of <b>ldap_str2dn()</b> and <b>ldap_dn2str().</b> They are provided to support legacy applications.</p>
<p>The <b>ldap_explode_dn()</b> routine takes a DN as returned by <b>ldap_get_dn()</b> and breaks it up into its component parts. Each part is known as a Relative Distinguished Name, or RDN. <b>ldap_explode_dn()</b> returns a NULL-terminated array, each component of which contains an RDN from the DN. The <i>notypes</i> parameter is used to request that only the RDN values be returned, not their types. For example, the DN &quot;cn=Bob, c=US&quot; would return as either { &quot;cn=Bob&quot;, &quot;c=US&quot;, NULL } or { &quot;Bob&quot;, &quot;US&quot;, NULL }, depending on whether notypes was 0 or 1, respectively. Assertion values in RDN strings may included escaped characters. The result can be freed by calling <b><a href="/docs/linux/man/3-ldap_value_free/">ldap_value_free</a></b>(3).</p>
<p>Similarly, the <b>ldap_explode_rdn()</b> routine takes an RDN as returned by <b>ldap_explode_dn(dn,0)</b> and breaks it up into its &quot;type=value&quot; component parts (or just &quot;value&quot;, if the <i>notypes</i> parameter is set). Note the value is not unescaped. The result can be freed by calling <b><a href="/docs/linux/man/3-ldap_value_free/">ldap_value_free</a></b>(3).</p>
<p><b>ldap_dn2ufn()</b> is used to turn a DN as returned by <b><a href="/docs/linux/man/3-ldap_get_dn/">ldap_get_dn</a></b>(3) into a more user-friendly form, stripping off all type names. See &quot;Using the Directory to Achieve User Friendly Naming&quot; (RFC 1781) for more details on the UFN format. Due to the ambiguous nature of the format, it is generally only used for display purposes. The space for the UFN returned is obtained dynamically and the user is responsible for freeing it via a call to <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3).</p>
<p><b>ldap_dn2dcedn()</b> is used to turn a DN as returned by <b><a href="/docs/linux/man/3-ldap_get_dn/">ldap_get_dn</a></b>(3) into a DCE-style DN, e.g. a string with most-significant to least significant rdns separated by slashes ('/'); rdn components are separated by commas (','). Only printable chars (e.g. LDAPv2 printable string) are allowed, at least in this implementation. <b>ldap_dcedn2dn()</b> performs the opposite operation. <b>ldap_dn2ad_canonical()</b> turns a DN into a AD canonical name, which is basically a DCE dn with attribute types omitted. The trailing domain, if present, is turned in a DNS-like domain. The space for the returned value is obtained dynamically and the user is responsible for freeing it via a call to <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3).</p> <h2>ERRORS</h2>
<p>If an error occurs in <b>ldap_get_dn()</b>, NULL is returned and the <b>ld_errno</b> field in the <i>ld</i> parameter is set to indicate the error. See <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3) for a description of possible error codes. <b>ldap_explode_dn()</b>, <b>ldap_explode_rdn()</b>, <b>ldap_dn2ufn(),</b> <b>ldap_dn2dcedn(),</b> <b>ldap_dcedn2dn(),</b> and <b>ldap_dn2ad_canonical()</b> will return NULL with <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) set appropriately in case of trouble.</p> <h2>NOTES</h2>
<p>These routines dynamically allocate memory that the caller must free.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3), <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3), <b><a href="/docs/linux/man/3-ldap_value_free/">ldap_value_free</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
