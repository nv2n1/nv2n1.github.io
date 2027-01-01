---
title: "TclX_KeyedListGetKeys(3)"
name: "tclx_keyedlistgetkeys"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclx_keyedlistgetkeys/"
description: "TclX_NewKeyedListObj, TclX_KeyedListGet, TclX_KeyedListSet, TclX_KeyedListDelete, TclX_KeyedListGetKeys – Keyed list management routines."
---

<p>TclX_NewKeyedListObj, TclX_KeyedListGet, TclX_KeyedListSet, TclX_KeyedListDelete, TclX_KeyedListGetKeys – Keyed list management routines.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tclExtend.h&gt;
Tcl_Obj *
TclX_NewKeyedListObj (void);
int
TclX_KeyedListGet (Tcl_Interp *interp,
                   Tcl_Obj    *keylPtr,
                   char       *key,
                   Tcl_Obj   **valuePtrPtr);
int
TclX_KeyedListSet (Tcl_Interp *interp,
                   Tcl_Obj    *keylPtr,
                   char       *key,
                   Tcl_Obj    *valuePtr);
int
TclX_KeyedListDelete (Tcl_Interp *interp,
                      Tcl_Obj    *keylPtr,
                      char       *key);
int
TclX_KeyedListGetKeys (Tcl_Interp *interp,
                       Tcl_Obj    *keylPtr,
                       char       *key,
                       Tcl_Obj   **listObjPtrPtr);</code></pre><h2>DESCRIPTION</h2>
<p>These routines perform operations on keyed lists. See the <i>Extended Tcl</i> man page for a description of keyed lists.</p> <h3>TclX_NewKeyedListObj</h3>
<p>Create and initialize a new keyed list object.</p>
<p>Returns:</p>
<p>A pointer to the object.</p> <h3>TclX_KeyedListGet</h3><p> Retrieve a key value from a keyed list.</p>
<p>Parameters:</p>
<p><b>o </b><i>interp</i> - Error message will be return in result if there is an error.
<br/>
<b>o </b><i>keylPtr</i> - Keyed list object to get key from.
<br/>
<b>o </b><i>key</i> - The name of the key to extract. Will recusively process sub-keys separated by `.'.
<br/>
<b>o </b><i>valueObjPtrPtr</i> - If the key is found, a pointer to the key object
<br/> is returned here. NULL is returned if the key is not present.
</p>
<p>Returns:</p>
<p><b>o </b><b>TCL_OK</b> - If the key value was returned.
<br/>
<b>o </b><b>TCL_BREAK</b> - If the key was not found.
<br/>
<b>o </b><b>TCL_ERROR</b> - If an error occurred.
</p> <h3>TclX_KeyedListSet</h3><p> Set a key value in keyed list object.</p>
<p>Parameters:</p>
<p><b>o </b><i>interp</i> - Error message will be return in result object.
<br/>
<b>o </b><i>keylPtr</i> - Keyed list object to update.
<br/>
<b>o </b><i>key</i> - The name of the key to extract. Will recusively process sub-key separated by `.'.
<br/>
<b>o </b><i>valueObjPtr</i> - The value to set for the key.
</p>
<p>Returns:</p>
<p><br/> TCL_OK or TCL_ERROR.</p> <h3>TclX_KeyedListDelete</h3><p> Delete a key value from keyed list.</p>
<p>Parameters:</p>
<p><b>o </b><i>interp</i> - Error message will be return in result if there is an error.
<br/>
<b>o </b><i>keylPtr</i> - Keyed list object to update.
<br/>
<b>o </b><i>key</i> - The name of the key to extract. Will recusively process sub-key separated by `.'.
</p>
<p>Returns:</p>
<p><b>o </b><b>TCL_OK</b> - If the key was deleted.
<br/>
<b>o </b><b>TCL_BREAK</b> - If the key was not found.
<br/>
<b>o </b><b>TCL_ERROR</b> - If an error occurred.
</p> <h3>TclX_KeyedListGetKeys</h3><p> Retrieve a list of keyed list keys.</p>
<p>Parameters:</p>
<p><b>o </b><i>interp</i> - Error message will be return in result if there is an error.
<br/>
<b>o </b><i>keylPtr</i> - Keyed list object to get key from.
<br/>
<b>o </b><i>key</i> - The name of the key to get the sub keys for. NULL or empty to retrieve all top level keys.
<br/>
<b>o </b><i>listObjPtrPtr</i> - List object is returned here with key as values.</p>
<p>Returns:</p>
<p><b>o </b><b>TCL_OK</b> - If the zero or more key where returned.
<br/>
<b>o </b><b>TCL_BREAK</b> - If the key was not found.
<br/>
<b>o </b><b>TCL_ERROR</b> - If an error occurred.
</p>
