---

title: "ldap_control_create(3)"
name: "ldap_control_create"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_control_create/"
description: "ldap_control_create, ldap_control_find, ldap_control_dup, ldap_controls_dup, ldap_control_free, ldap_controls_free – LDAP control manipulation routines"
---

<p>ldap_control_create, ldap_control_find, ldap_control_dup, ldap_controls_dup, ldap_control_free, ldap_controls_free – LDAP control manipulation routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_control_create(const char *oid, int
    iscritical, struct berval *value, int
    dupval, LDAPControl **ctrlp);
LDAPControl *ldap_control_find( const char *oid,
    LDAPControl **ctrls, LDAPControl
    ***nextctrlp);
LDAPControl *ldap_control_dup(LDAPControl
    *ctrl);
LDAPControl **ldap_controls_dup(LDAPControl
    **ctrls);
void ldap_control_free(LDAPControl
  *ctrl);
void ldap_controls_free(LDAPControl
  **ctrls);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to manipulate structures used for LDAP controls.</p>
<p><b>ldap_control_create</b>() creates a control with the specified <i>OID</i> using the contents of the <i>value</i> parameter for the control value, if any. The content of <i>value</i> is duplicated if <i>dupval</i> is non-zero. The <i>iscritical</i> parameter must be non-zero for a critical control. The created control is returned in the <i>ctrlp</i> parameter. The routine returns <b>LDAP_SUCCESS</b> on success or some other error code on failure. The content of <i>value</i>, for supported control types, can be prepared using helpers provided by this implementation of libldap, usually in the form <b>ldap_create_&lt;control name&gt;_control_value</b>(). Otherwise, it can be BER-encoded using the functionalities of liblber.</p>
<p><b>ldap_control_find</b>() searches the NULL-terminated <i>ctrls</i> array for a control whose OID matches the <i>oid</i> parameter. The routine returns a pointer to the control if found, NULL otherwise. If the parameter <i>nextctrlp</i> is not NULL, on return it will point to the next control in the array, and can be passed to the <b>ldap_control_find</b>() routine for subsequent calls, to find further occurrences of the same control type. The use of this function is discouraged; the recommended way of handling controls in responses consists in going through the array of controls, dealing with each of them in the returned order, since it could matter.</p>
<p><b>ldap_control_dup</b>() duplicates an individual control structure, and <b>ldap_controls_dup</b>() duplicates a NULL-terminated array of controls.</p>
<p><b>ldap_control_free</b>() frees an individual control structure, and <b>ldap_controls_free</b>() frees a NULL-terminated array of controls.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
