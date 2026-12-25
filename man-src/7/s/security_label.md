---
title: "security_label(7)"
name: "security_label"
section: "7"
letter: "s"
url: "/docs/linux/man/7-security_label/"
description: "security_label – define or change a security label applied to an object"
---

<p>SECURITY_LABEL – define or change a security label applied to an object</p> <h2>SYNOPSIS</h2>
<pre><code>SECURITY LABEL [ FOR provider ] ON
{
  TABLE object_name |
  COLUMN table_name.column_name |
  AGGREGATE aggregate_name ( aggregate_signature ) |
  DATABASE object_name |
  DOMAIN object_name |
  EVENT TRIGGER object_name |
  FOREIGN TABLE object_name |
  FUNCTION function_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  LARGE OBJECT large_object_oid |
  MATERIALIZED VIEW object_name |
  [ PROCEDURAL ] LANGUAGE object_name |
  PROCEDURE procedure_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  PUBLICATION object_name |
  ROLE object_name |
  ROUTINE routine_name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] |
  SCHEMA object_name |
  SEQUENCE object_name |
  SUBSCRIPTION object_name |
  TABLESPACE object_name |
  TYPE object_name |
  VIEW object_name
} IS { string_literal | NULL }
where aggregate_signature is:
* |
[ argmode ] [ argname ] argtype [ , ... ] |
[ [ argmode ] [ argname ] argtype [ , ... ] ] ORDER BY [ argmode ] [ argname ] argtype [ , ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>SECURITY LABEL</b> applies a security label to a database object. An arbitrary number of security labels, one per label provider, can be associated with a given database object. Label providers are loadable modules which register themselves by using the function <b>register_label_provider</b>.</p>

<p><br/>
<b>Note</b>
</p><p><b>register_label_provider</b> is not an SQL function; it can only be called from C code loaded into the backend.</p>
 <p>The label provider determines whether a given label is valid and whether it is permissible to assign that label to a given object. The meaning of a given label is likewise at the discretion of the label provider. PostgreSQL places no restrictions on whether or how a label provider must interpret security labels; it merely provides a mechanism for storing them. In practice, this facility is intended to allow integration with label-based mandatory access control (MAC) systems such as SELinux. Such systems make all access control decisions based on object labels, rather than traditional discretionary access control (DAC) concepts such as users and groups.</p>
<p>You must own the database object to use <b>SECURITY LABEL</b>.</p> <h2>PARAMETERS</h2>
<p><i>object_name</i> <br/> <i>table_name.column_name</i> <br/> <i>aggregate_name</i> <br/> <i>function_name</i> <br/> <i>procedure_name</i> <br/> <i>routine_name</i></p>
<p>The name of the object to be labeled. Names of objects that reside in schemas (tables, functions, etc.) can be schema-qualified.</p>
<p><i>provider</i></p>
<p>The name of the provider with which this label is to be associated. The named provider must be loaded and must consent to the proposed labeling operation. If exactly one provider is loaded, the provider name may be omitted for brevity.</p>
<p><i>argmode</i></p>
<p>The mode of a function, procedure, or aggregate argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN. Note that <b>SECURITY LABEL</b> does not actually pay any attention to OUT arguments, since only the input arguments are needed to determine the function's identity. So it is sufficient to list the IN, INOUT, and VARIADIC arguments.</p>
<p><i>argname</i></p>
<p>The name of a function, procedure, or aggregate argument. Note that <b>SECURITY LABEL</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the function's identity.</p>
<p><i>argtype</i></p>
<p>The data type of a function, procedure, or aggregate argument.</p>
<p><i>large_object_oid</i></p>
<p>The OID of the large object.</p>
<p>PROCEDURAL</p>
<p>This is a noise word.</p>
<p><i>string_literal</i></p>
<p>The new setting of the security label, written as a string literal.</p>
<p>NULL</p>
<p>Write NULL to drop the security label.</p> <h2>EXAMPLES</h2>
<p>The following example shows how the security label of a table could be set or changed:</p>
 <pre>SECURITY LABEL FOR selinux ON TABLE mytable IS 'system_u:object_r:sepgsql_table_t:s0';</pre> <p>To remove the label:</p>
 <pre>SECURITY LABEL FOR selinux ON TABLE mytable IS NULL;</pre>  <h2>COMPATIBILITY</h2>
<p>There is no <b>SECURITY LABEL</b> command in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>sepgsql, src/test/modules/dummy_seclabel</p>
