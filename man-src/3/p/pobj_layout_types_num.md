---
title: "pobj_layout_types_num(3)"
name: "pobj_layout_types_num"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pobj_layout_types_num/"
description: "POBJ_LAYOUT_BEGIN(), POBJ_LAYOUT_TOID(), POBJ_LAYOUT_ROOT(), POBJ_LAYOUT_NAME(), POBJ_LAYOUT_END(), POBJ_LAYOUT_TYPES_NUM() – persistent memory transactional object store layout"
---

<p><b>POBJ_LAYOUT_BEGIN</b>(), <b>POBJ_LAYOUT_TOID</b>(), <b>POBJ_LAYOUT_ROOT</b>(), <b>POBJ_LAYOUT_NAME</b>(), <b>POBJ_LAYOUT_END</b>(), <b>POBJ_LAYOUT_TYPES_NUM</b>() - persistent memory transactional object store layout</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
POBJ_LAYOUT_BEGIN(layout)
POBJ_LAYOUT_TOID(layout, TYPE)
POBJ_LAYOUT_ROOT(layout, ROOT_TYPE)
POBJ_LAYOUT_NAME(layout)
POBJ_LAYOUT_END(layout)
POBJ_LAYOUT_TYPES_NUM(layout)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmemobj</b>(7) defines a set of macros for convenient declaration of a pool’s layout. The layout declaration consists of declarations of a number of used types. The declared types will be assigned consecutive type numbers. Declared types may be used in conjunction with type safety macros (see <b>TOID_DECLARE</b>(3)). Once created, the layout declaration must not be changed unless any new types are added at the end of the existing layout declaration. Modifying any existing declaration may lead to changes in the type numbers of declared types, which in consequence may cause data corruption.</p>
<p>The <b>POBJ_LAYOUT_BEGIN</b>() macro indicates a begin of declaration of layout. The <i>LAYOUT</i> argument is a name of layout. This argument must be passed to all macros related to the declaration of layout.</p>
<p>The <b>POBJ_LAYOUT_TOID</b>() macro declares a typed <i>OID</i> for type passed as <i>TYPE</i> argument inside the declaration of layout. All types declared using this macro are assigned with consecutive type numbers. This macro must be used between the <b>POBJ_LAYOUT_BEGIN</b>() and <b>POBJ_LAYOUT_END</b>() macros, with the same name passed as <i>LAYOUT</i> argument.</p>
<p>The <b>POBJ_LAYOUT_ROOT</b>() macro declares a typed <i>OID</i> for type passed as <i>ROOT_TYPE</i> argument inside the declaration of layout. The typed <i>OID</i> will be assigned with type number for root object <b>POBJ_ROOT_TYPE_NUM</b>.</p>
<p>The <b>POBJ_LAYOUT_END</b>() macro ends the declaration of layout.</p>
<p>The <b>POBJ_LAYOUT_NAME</b>() macro returns the name of layout as a null-terminated string.</p>
<p>The <b>POBJ_LAYOUT_TYPES_NUM</b>() macro returns number of types declared using the <b>POBJ_LAYOUT_TOID</b>() macro within the layout declaration.</p> <h2>EXAMPLE</h2>
<p>This is an example of layout declaration:</p>
<dl> 
 
<dd> <pre>POBJ_LAYOUT_BEGIN(mylayout);
POBJ_LAYOUT_ROOT(mylayout, struct root);
POBJ_LAYOUT_TOID(mylayout, struct node);
POBJ_LAYOUT_TOID(mylayout, struct foo);
POBJ_LAYOUT_END(mylayout);
struct root
{
    TOID(struct node) node;
};
struct node
{
    TOID(struct node) next;
    TOID(struct foo) foo;
};
    </pre> </dd>
</dl>
<p>The name of layout and the number of declared types can be retrieved using the following code:</p>
<dl> 
 
<dd> <pre>const char *layout_name = POBJ_LAYOUT_NAME(mylayout);
int num_of_types = POBJ_LAYOUT_TYPES_NUM(mylayout);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>TOID_DECLARE</b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
