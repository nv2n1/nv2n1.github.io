---
title: "ldap_get_attribute_ber(3)"
name: "ldap_get_attribute_ber"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_get_attribute_ber/"
description: "ldap_first_attribute, ldap_next_attribute – step through LDAP entry attributes"
---

<p>ldap_first_attribute, ldap_next_attribute – step through LDAP entry attributes</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
char *ldap_first_attribute(
	LDAP *ld, LDAPMessage *entry, BerElement **berptr )
char *ldap_next_attribute(
	LDAP *ld, LDAPMessage *entry, BerElement *ber )
int ldap_get_attribute_ber(
	LDAP *ld, LDAPMessage *entry, BerElement *ber,
	BerValue *attr, BerVarray *vals )</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ldap_first_attribute()</b>, <b>ldap_next_attribute()</b> and <b>ldap_get_attribute_ber()</b> routines are used to step through the attributes in an LDAP entry. <b>ldap_first_attribute()</b> takes an <i>entry</i> as returned by <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_next_entry/">ldap_next_entry</a></b>(3) and returns a pointer to character string containing the first attribute description in the entry. <b>ldap_next_attribute()</b> returns the next attribute description in the entry.</p>
<p>It also returns, in <i>berptr</i>, a pointer to a BerElement it has allocated to keep track of its current position. This pointer should be passed to subsequent calls to <b>ldap_next_attribute()</b> and is used to effectively step through the entry's attributes. The caller is solely responsible for freeing the BerElement pointed to by <i>berptr</i> when it is no longer needed by calling <b><a href="/docs/linux/man/3-ber_free/">ber_free</a></b>(3). When calling <b><a href="/docs/linux/man/3-ber_free/">ber_free</a></b>(3) in this instance, be sure the second argument is 0.</p>
<p>The attribute names returned are suitable for inclusion in a call to <b><a href="/docs/linux/man/3-ldap_get_values/">ldap_get_values</a></b>(3) to retrieve the attribute's values.</p>
<p>The <b>ldap_get_attribute_ber()</b> routine allows one to iterate over all attributes in-place, without allocating memory to hold text for the attribute name or its values, if requested. The use case is similar to <b>ldap_next_attribute()</b> except that the attribute name is returned into <i>attr</i> and, if <i>vals</i> is non-NULL, the list of values is stored there. Both point into the LDAP message and remain valid only while the entry is valid. The caller is still responsible for freeing <i>vals</i> with <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3), if used.</p> <h2>ERRORS</h2>
<p>If an error occurs, NULL is returned and the ld_errno field in the <i>ld</i> parameter is set to indicate the error. See <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3) for a description of possible error codes.</p> <h2>NOTES</h2>
<p>The <b>ldap_first_attribute()</b> and <b>ldap_next_attribute()</b> return dynamically allocated memory that must be freed by the caller via <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3). For <b>ldap_get_attribute_ber()</b>, only the actual <i>vals</i> pointer needs to be freed with <b><a href="/docs/linux/man/3-ldap_memfree/">ldap_memfree</a></b>(3), other data is accounted for as part of <i>ber</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3), <b><a href="/docs/linux/man/3-ldap_get_values/">ldap_get_values</a></b>(3), <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
