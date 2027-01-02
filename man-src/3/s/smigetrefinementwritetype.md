---
title: "smiGetRefinementWriteType(3)"
name: "smigetrefinementwritetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetrefinementwritetype/"
description: "smiGetRefinementWriteType – SMI type information routines"
---

<p>smiGetNode, smiGetNodeByOID, smiGetFirstNode, smiGetNextNode, smiGetParentNode, smiGetRelatedNode, smiGetFirstChildNode, smiGetNextChildNode, smiGetNodeModule, smiGetNodeType, smiGetNodeLine, smiGetFirstElement, smiGetNextElement, smiGetElementNode, smiGetFirstOption, smiGetNextOption, smiGetOptionNode, smiGetFirstRefinement, smiGetNextRefinement, smiGetRefinementModule, smiGetRefinementNode, smiGetRefinementType, smiGetRefinementWriteType - SMI type information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
SmiNode *smiGetNode(SmiModule *smiModulePtr, char *node);
SmiNode *smiGetNodeByOID(unsigned int oidlen, SmiSubid oid[]);
SmiNode *smiGetFirstNode(SmiModule *smiModulePtr, SmiNodekind kinds);
SmiNode *smiGetNextNode(SmiNode *smiNodePtr, SmiNodekind kinds);
SmiNode *smiGetParentNode(SmiNode *smiNodePtr);
SmiNode *smiGetRelatedNode(SmiNode *smiNodePtr);
SmiNode *smiGetFirstChildNode(SmiNode *smiNodePtr);
SmiNode *smiGetNextChildNode(SmiNode *smiNodePtr);
SmiModule *smiGetNodeModule(SmiNode *smiNodePtr);
SmiType *smiGetNodeType(SmiNode *smiNodePtr);
int smiGetNodeLine(SmiNode *smiNodePtr);
SmiElement *smiGetFirstElement(SmiNode *smiNodePtr);
SmiElement *smiGetNextElement(SmiElement *smiElementPtr);
SmiNode *smiGetElementNode(SmiElement *smiElementPtr);
SmiOption *smiGetFirstOption(SmiNode *smiComplianceNodePtr);
SmiOption *smiGetNextOption(SmiOption *smiOptionPtr);
SmiNode *smiGetOptionNode(SmiOption *smiOptionPtr);
SmiRefinement *smiGetFirstRefinement(SmiNode *smiComplianceNodePtr);
SmiRefinement *smiGetNextRefinement(SmiRefinement *smiRefinementPtr);
SmiNode *smiGetRefinementNode(SmiRefinement *smiRefinementPtr);
SmiType *smiGetRefinementType(SmiRefinement *smiRefinementPtr);
SmiType *smiGetRefinementWriteType(SmiRefinement *smiRefinementPtr);
typedef struct SmiNode {
    SmiIdentifier       name;
    int                 oidlen;
    SmiSubid            *oid;         /* array of length oidlen */
    SmiDecl             decl;
    SmiAccess           access;
    SmiStatus           status;
    char                *format;
    SmiValue            value;
    char                *units;
    char                *description;
    char                *reference;
    SmiIndexkind        indexkind;
    int                 implied;
    int                 create;
    SmiNodekind         nodekind;
} SmiNode;
typedef struct SmiElement {
    /* no visible attributes */
} SmiElement;
typedef struct SmiOption {
    char                *description;
} SmiOption;
typedef struct SmiRefinement {
    SmiAccess           access;
    char                *description;
} SmiRefinement;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on any SMI node definition in the object identifier tree, these are ASN.1 object identifier assignments, MODULE-IDENTITYs, OBJECT-IDENTITYs, OBJECT-TYPEs, NOTIFICATION-TYPEs, TRAP-TYPEs, OBJECT-GROUPs, NOTIFICATION-GROUPs, MODULE-COMPLIANCEs, and AGENT-CAPABILITYs in SMIv1/v2 and node, scalar, table, row, column, notification, group, and compliance statements in SMIng.</p>
<p>The <b>smiGetNode()</b> function retrieves a <b>struct SmiNode</b> that represents a node of any kind. <i>Node</i> may be either a fully qualified descriptor, a simple node name, or a numerical OID. Nodes are also found, if <i>node</i> contains an instance identifier suffix. If <i>smiModulePtr</i> is not NULL it used to limit the search to the given module. If the node is not found, <b>smiGetNode()</b> returns NULL.</p>
<p>The <b>smiGetNodeByOID()</b> function retrieves a <b>struct SmiNode</b> that matches the longest prefix of the node that is specified by the object identifier <i>oid[]</i> with the length <i>oidlen</i>. If no such node is not found, <b>smiGetNodeByOID()</b> returns NULL.</p>
<p>The <b>smiGetFirstNode()</b> and <b>smiGetNextNode()</b> functions are used to iteratively retrieve <b>struct SmiNode</b>s in tree pre-order. <b>smiGetFirstNode()</b> returns the first node defined in the module specified by <i>smiModulePtr</i> that is of any kind specified in the <i>kinds</i> bitset. Subsequent calls to <b>smiGetNextNode()</b> return the next node of any kind specified in the <i>kinds</i> bitset. If there are no more node definitions in the module, NULL is returned.</p>
<p>The <b>smiGetFirstChildNode()</b> and <b>smiGetNextChildNode()</b> functions are used to iteratively retrieve <b>struct SmiNode</b>s that represent the immediate child nodes of the node specified by <i>smiNodePtr</i> passed to the <b>smiGetFirstChildNode()</b> call.</p>
<p>The <b>smiGetParentNode()</b> function is used to retrieve a <b>struct SmiNode</b>s that represents the parent node of the node specified by <i>smiNodePtr</i>.</p>
<p>The <b>smiGetRelatedNode()</b> function is used to retrieve a <b>struct SmiNode</b>s that is related to the node specified by <i>smiNodePtr</i>. Actually, this is used for SMIv2 table augmentation entries and similar SMIng constructs.</p>
<p>The <b>smiGetNodeModule()</b> function returns the module that defines the node given by <i>struct SmiNodePtr</i>.</p>
<p>The <b>smiGetNodeType()</b> function returns the type of the (scalar or columnar) node given by <i>struct SmiNodePtr</i>. If <i>struct SmiNodePtr</i> does not specify a scalar or columnar node, NULL is returned.</p>
<p>The <b>smiGetFirstElement()</b> and <b>smiGetNextElement()</b> functions are used to iteratively retrieve <b>struct SmiElement</b>s that represent elements of index clauses or notification object lists, groups of object types or notification types, and mandatory groups of module compliance statements. The node to which the list belongs has to be specified by <i>smiNodePtr</i>. To retrieve the node that is represented by a <b>struct SmiElement</b>, the <b>smiGetElementNode()</b> function has to be called.</p>
<p>The <b>smiGetFirstOption()</b> and <b>smiGetNextOption()</b> functions are used to iteratively retrieve <b>struct SmiOption</b>s that represent statements on optional (object or notification) groups within the compliance statement specified by <i>smiComplianceNodePtr</i>. The group node which is subject of such a statement can be retrieved by the <b>smiGetOptionNode()</b> function.</p>
<p>Similarly, the <b>smiGetFirstRefinement()</b> and <b>smiGetNextRefinement()</b> functions are used to iteratively retrieve <b>struct SmiRefinement</b>s that represent statements on optional object refinements within the compliance statement specified by <i>smiComplianceNodePtr</i>. The node which is subject of such a refinement can be retrieved by the <b>smiGetRefinementNode()</b> function. The optional refined type and write-type of a refinement can be retrieved by the <b>smiGetRefinementType()</b> and <b>smiGetRefinementWriteType()</b> functions. If they are not present, NULL is returned.</p>
<p>The <b>smiGetNodeLine()</b> function returns the line number within the module where the node specified by <i>smiNodePtr</i> is defined.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_config</b>(3), <b>smi_type</b>(3), <b>smi_module</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 1999-2004 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
