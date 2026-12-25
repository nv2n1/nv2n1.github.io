---

title: "ldap_attributetype_free(3)"
name: "ldap_attributetype_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_attributetype_free/"
description: "ldap_str2syntax, ldap_syntax2str, ldap_syntax2name, ldap_syntax_free, ldap_str2matchingrule, ldap_matchingrule2str, ldap_matchingrule2name, ldap_matchingrule_free, ldap_str2attributetype, ldap_attributetype2str, ldap_attributetype2name, ldap_attributetype_free, ldap_str2objectclass, ldap_objectclass2str, ldap_objectclass2name, ldap_objectclass_free, ldap_scherr2str – Schema definition handling routines"
---

<p>ldap_str2syntax, ldap_syntax2str, ldap_syntax2name, ldap_syntax_free, ldap_str2matchingrule, ldap_matchingrule2str, ldap_matchingrule2name, ldap_matchingrule_free, ldap_str2attributetype, ldap_attributetype2str, ldap_attributetype2name, ldap_attributetype_free, ldap_str2objectclass, ldap_objectclass2str, ldap_objectclass2name, ldap_objectclass_free, ldap_scherr2str - Schema definition handling routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
#include &lt;ldap_schema.h&gt;
LDAPSyntax * ldap_str2syntax(s, code, errp, flags)
const char * s;
int * code;
const char ** errp;
const int flags;
char * ldap_syntax2str(syn)
const LDAPSyntax * syn;
const char * ldap_syntax2name(syn)
LDAPSyntax * syn;
ldap_syntax_free(syn)
LDAPSyntax * syn;
LDAPMatchingRule * ldap_str2matchingrule(s, code, errp, flags)
const char * s;
int * code;
const char ** errp;
const int flags;
char * ldap_matchingrule2str(mr);
const LDAPMatchingRule * mr;
const char * ldap_matchingrule2name(mr)
LDAPMatchingRule * mr;
ldap_matchingrule_free(mr)
LDAPMatchingRule * mr;
LDAPAttributeType * ldap_str2attributetype(s, code, errp, flags)
const char * s;
int * code;
const char ** errp;
const int flags;
char * ldap_attributetype2str(at)
const LDAPAttributeType * at;
const char * ldap_attributetype2name(at)
LDAPAttributeType * at;
ldap_attributetype_free(at)
LDAPAttributeType * at;
LDAPObjectClass * ldap_str2objectclass(s, code, errp, flags)
const char * s;
int * code;
const char ** errp;
const int flags;
char * ldap_objectclass2str(oc)
const LDAPObjectClass * oc;
const char * ldap_objectclass2name(oc)
LDAPObjectClass * oc;
ldap_objectclass_free(oc)
LDAPObjectClass * oc;
char * ldap_scherr2str(code)
int code;</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to parse schema definitions in the syntax defined in RFC 4512 into structs and handle these structs. These routines handle four kinds of definitions: syntaxes, matching rules, attribute types and object classes. For each definition kind, four routines are provided.</p>
<p><b>ldap_str2xxx()</b> takes a definition in RFC 4512 format in argument <i>s</i> as a NUL-terminated string and returns, if possible, a pointer to a newly allocated struct of the appropriate kind. The caller is responsible for freeing the struct by calling <b>ldap_xxx_free()</b> when not needed any longer. The routine returns NULL if some problem happened. In this case, the integer pointed at by argument <i>code</i> will receive an error code (see below the description of <b>ldap_scherr2str()</b> for an explanation of the values) and a pointer to a NUL-terminated string will be placed where requested by argument <i>errp</i> , indicating where in argument <i>s</i> the error happened, so it must not be freed by the caller. Argument <i>flags</i> is a bit mask of parsing options controlling the relaxation of the syntax recognized. The following values are defined:</p>
<dl> 
<dt><b>LDAP_SCHEMA_ALLOW_NONE</b></dt> 
<dd>strict parsing according to RFC 4512.</dd> 
<dt><b>LDAP_SCHEMA_ALLOW_NO_OID</b></dt> 
<dd>permit definitions that do not contain an initial OID.</dd> 
<dt><b>LDAP_SCHEMA_ALLOW_QUOTED</b></dt> 
<dd>permit quotes around some items that should not have them.</dd> 
<dt><b>LDAP_SCHEMA_ALLOW_DESCR</b></dt> 
<dd>permit a <b>descr</b> instead of a numeric OID in places where the syntax expect the latter.</dd> 
<dt><b>LDAP_SCHEMA_ALLOW_DESCR_PREFIX</b></dt> 
<dd>permit that the initial numeric OID contains a prefix in <b>descr</b> format.</dd> 
<dt><b>LDAP_SCHEMA_ALLOW_ALL</b></dt> 
<dd>be very liberal, include all options.</dd>
</dl>
<p>The structures returned are as follows:</p>
 <pre>typedef struct ldap_schema_extension_item {
	char *lsei_name;	/* Extension name */
	char **lsei_values;	/* Extension values */
} LDAPSchemaExtensionItem;
typedef struct ldap_syntax {
	char *syn_oid;		/* OID */
	char **syn_names;	/* Names */
	char *syn_desc;		/* Description */
	LDAPSchemaExtensionItem **syn_extensions; /* Extension */
} LDAPSyntax;
typedef struct ldap_matchingrule {
	char *mr_oid;		/* OID */
	char **mr_names;	/* Names */
	char *mr_desc;		/* Description */
	int  mr_obsolete;	/* Is obsolete? */
	char *mr_syntax_oid;	/* Syntax of asserted values */
	LDAPSchemaExtensionItem **mr_extensions; /* Extensions */
} LDAPMatchingRule;
typedef struct ldap_attributetype {
	char *at_oid;		/* OID */
	char **at_names;	/* Names */
	char *at_desc;		/* Description */
	int  at_obsolete;	/* Is obsolete? */
	char *at_sup_oid;	/* OID of superior type */
	char *at_equality_oid;	/* OID of equality matching rule */
	char *at_ordering_oid;	/* OID of ordering matching rule */
	char *at_substr_oid;	/* OID of substrings matching rule */
	char *at_syntax_oid;	/* OID of syntax of values */
	int  at_syntax_len;	/* Suggested minimum maximum length */
	int  at_single_value;	/* Is single-valued?  */
	int  at_collective;	/* Is collective? */
	int  at_no_user_mod;	/* Are changes forbidden through LDAP? */
	int  at_usage;		/* Usage, see below */
	LDAPSchemaExtensionItem **at_extensions; /* Extensions */
} LDAPAttributeType;
typedef struct ldap_objectclass {
	char *oc_oid;		/* OID */
	char **oc_names;	/* Names */
	char *oc_desc;		/* Description */
	int  oc_obsolete;	/* Is obsolete? */
	char **oc_sup_oids;	/* OIDs of superior classes */
	int  oc_kind;		/* Kind, see below */
	char **oc_at_oids_must;	/* OIDs of required attribute types */
	char **oc_at_oids_may;	/* OIDs of optional attribute types */
	LDAPSchemaExtensionItem **oc_extensions; /* Extensions */
} LDAPObjectClass;
</pre> <p>Some integer fields (those described with a question mark) have a truth value, for these fields the possible values are:</p>
<dl> 
<dt><b>LDAP_SCHEMA_NO</b></dt> 
<dd>The answer to the question is no.</dd> 
<dt><b>LDAP_SCHEMA_YES</b></dt> 
<dd>The answer to the question is yes.</dd>
</dl>
<p>For attribute types, the following usages are possible:</p>
<dl> 
<dt><b>LDAP_SCHEMA_USER_APPLICATIONS</b></dt> 
<dd>the attribute type is non-operational.</dd> 
<dt><b>LDAP_SCHEMA_DIRECTORY_OPERATION</b></dt> 
<dd>the attribute type is operational and is pertinent to the directory itself, i.e. it has the same value on all servers that provide the entry containing this attribute type.</dd> 
<dt><b>LDAP_SCHEMA_DISTRIBUTED_OPERATION</b></dt> 
<dd>the attribute type is operational and is pertinent to replication, shadowing or other distributed directory aspect. TBC.</dd> 
<dt><b>LDAP_SCHEMA_DSA_OPERATION</b></dt> 
<dd>the attribute type is operational and is pertinent to the directory server itself, i.e. it may have different values for the same entry when retrieved from different servers that provide the entry.</dd>
</dl>
<p>Object classes can be of three kinds:</p>
<dl> 
<dt><b>LDAP_SCHEMA_ABSTRACT</b></dt> 
<dd>the object class is abstract, i.e. there cannot be entries of this class alone.</dd> 
<dt><b>LDAP_SCHEMA_STRUCTURAL</b></dt> 
<dd>the object class is structural, i.e. it describes the main role of the entry. On some servers, once the entry is created the set of structural object classes assigned cannot be changed: none of those present can be removed and none other can be added.</dd> 
<dt><b>LDAP_SCHEMA_AUXILIARY</b></dt> 
<dd>the object class is auxiliary, i.e. it is intended to go with other, structural, object classes. These can be added or removed at any time if attribute types are added or removed at the same time as needed by the set of object classes resulting from the operation.</dd>
</dl>
<p>Routines <b>ldap_xxx2name()</b> return a canonical name for the definition.</p>
<p>Routines <b>ldap_xxx2str()</b> return a string representation in the format described by RFC 4512 of the struct passed in the argument. The string is a newly allocated string that must be freed by the caller. These routines may return NULL if no memory can be allocated for the string.</p>
<p><b>ldap_scherr2str()</b> returns a NUL-terminated string with a text description of the error found. This is a pointer to a static area, so it must not be freed by the caller. The argument <i>code</i> comes from one of the parsing routines and can adopt the following values:</p>
<dl> 
<dt><b>LDAP_SCHERR_OUTOFMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>LDAP_SCHERR_UNEXPTOKEN</b></dt> 
<dd>Unexpected token.</dd> 
<dt><b>LDAP_SCHERR_NOLEFTPAREN</b></dt> 
<dd>Missing opening parenthesis.</dd> 
<dt><b>LDAP_SCHERR_NORIGHTPAREN</b></dt> 
<dd>Missing closing parenthesis.</dd> 
<dt><b>LDAP_SCHERR_NODIGIT</b></dt> 
<dd>Expecting digit.</dd> 
<dt><b>LDAP_SCHERR_BADNAME</b></dt> 
<dd>Expecting a name.</dd> 
<dt><b>LDAP_SCHERR_BADDESC</b></dt> 
<dd>Bad description.</dd> 
<dt><b>LDAP_SCHERR_BADSUP</b></dt> 
<dd>Bad superiors.</dd> 
<dt><b>LDAP_SCHERR_DUPOPT</b></dt> 
<dd>Duplicate option.</dd> 
<dt><b>LDAP_SCHERR_EMPTY</b></dt> 
<dd>Unexpected end of data.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
