---
title: "toid_declare_root(3)"
name: "toid_declare_root"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toid_declare_root/"
description: "toid_declare_root – libpmemobj type safety mechanism"
---

<p><b>TOID_DECLARE</b>(), <b>TOID_DECLARE_ROOT</b>(), <b>TOID</b>(), <b>TOID_TYPE_NUM</b>(), <b>TOID_TYPE_NUM_OF</b>(), <b>TOID_VALID</b>(), <b>OID_INSTANCEOF</b>(), <b>TOID_ASSIGN</b>(), <b>TOID_IS_NULL</b>(), <b>TOID_EQUALS</b>(), <b>TOID_TYPEOF</b>(), <b>TOID_OFFSETOF</b>(), <b>DIRECT_RW</b>(), <b>D_RW</b>(), <b>DIRECT_RO</b>(), <b>D_RO</b>() - libpmemobj type safety mechanism</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
TOID_DECLARE(TYPE, uint64_t type_num)
TOID_DECLARE_ROOT(ROOT_TYPE)
TOID(TYPE)
TOID_TYPE_NUM(TYPE)
TOID_TYPE_NUM_OF(TOID oid)
TOID_VALID(TOID oid)
OID_INSTANCEOF(PMEMoid oid, TYPE)
TOID_ASSIGN(TOID o, VALUE)
TOID_IS_NULL(TOID o)
TOID_EQUALS(TOID lhs, TOID rhs)
TOID_TYPEOF(TOID o)
TOID_OFFSETOF(TOID o, FILED)
DIRECT_RW(TOID oid)
D_RW(TOID oid)
DIRECT_RO(TOID oid)
D_RO(TOID oid)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Operating on untyped object handles, as well as on direct untyped object pointers (<i>void*</i>), may be confusing and error-prone. To facilitate type safety, <b>libpmemobj</b>(7) defines a set of macros that provide static type enforcement, catching potential errors at compile time. For example, a compile-time error is generated when an attempt is made to assign a handle to an object of one type to the object handle variable of another type of object.</p>
<p>The <b>TOID_DECLARE</b>() macro declares a typed <i>OID</i> of user-defined type <i>TYPE</i> and type number <i>type_num</i>.</p>
<p>The <b>TOID_DECLARE_ROOT</b>() macro declares a typed <i>OID</i> of user-defined type <i>ROOT_TYPE</i> and root object type number <b>POBJ_ROOT_TYPE_NUM</b>.</p>
<p>The <b>TOID</b>() macro declares a handle to an object of type <i>TYPE</i>, where <i>TYPE</i> is the name of a user-defined structure. The typed <i>OID</i> must be declared first using the <b>TOID_DECLARE</b>(), <b>TOID_DECLARE_ROOT</b>(), <b><a href="/docs/linux/man/3-pobj_layout_toid/">POBJ_LAYOUT_TOID</a></b>(3) or <b><a href="/docs/linux/man/3-pobj_layout_root/">POBJ_LAYOUT_ROOT</a></b>(3) macros.</p>
<p>The <b>TOID_TYPE_NUM</b>() macro returns the type number of the type specified by <i>TYPE</i>.</p>
<p>The <b>TOID_TYPE_NUM_OF</b>() macro returns the type number of the object specified by <i>oid</i>. The type number is read from the typed <i>OID</i>.</p>
<p>The <b>TOID_VALID</b>() macro validates whether the type number stored in the object’s metadata is equal to the type number read from the typed <i>OID</i>.</p>
<p>The <b>OID_INSTANCEOF</b>() macro checks whether the <i>oid</i> is of type <i>TYPE</i>.</p>
<p>The <b>TOID_ASSIGN</b>() macro assigns the object handle <i>VALUE</i> to typed <i>OID</i> <i>o</i>.</p>
<p>The <b>TOID_IS_NULL</b>() macro evaluates to true if the object handle represented by <i>o</i> is <b>OID_NULL</b>.</p>
<p>The <b>TOID_EQUALS</b>() macro evaluates to true if both the <i>lhs</i> and <i>rhs</i> object handles reference the same persistent object.</p>
<p>The <b>TOID_TYPEOF</b>() macro returns the type of the object handle represented by typed <i>OID</i> <i>o</i>.</p>
<p>The <b>TOID_OFFSETOF</b>() macro returns the offset of the <i>FIELD</i> member from the start of the object represented by <i>o</i>.</p>
<p>The <b>DIRECT_RW</b>() macro and its shortened form <b>D_RW</b>() return a typed write pointer (<i>TYPE*</i>) to an object represented by <i>oid</i>. If <i>oid</i> is <b>OID_NULL</b>, the macro evaluates to NULL.</p>
<p>The <b>DIRECT_RO</b>() macro and its shortened form <b>D_RO</b>() return a typed read-only (const) pointer (<i>TYPE*</i>) to an object represented by <i>oid</i>. If <i>oid</i> is <b>OID_NULL</b>, the macro evaluates to NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-oid_is_null/">OID_IS_NULL</a></b>(3), <b><a href="/docs/linux/man/3-pobj_layout_root/">POBJ_LAYOUT_ROOT</a></b>(3), <b><a href="/docs/linux/man/3-pobj_layout_toid/">POBJ_LAYOUT_TOID</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
