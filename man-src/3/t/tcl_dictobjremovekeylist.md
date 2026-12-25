---
title: "tcl_dictobjremovekeylist(3)"
name: "tcl_dictobjremovekeylist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_dictobjremovekeylist/"
description: "Tcl_NewDictObj, Tcl_DictObjPut, Tcl_DictObjGet, Tcl_DictObjRemove, Tcl_DictObjSize, Tcl_DictObjFirst, Tcl_DictObjNext, Tcl_DictObjDone, Tcl_DictObjPutKeyList, Tcl_DictObjRemoveKeyList – manipulate Tcl values as dictionaries"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_NewDictObj, Tcl_DictObjPut, Tcl_DictObjGet, Tcl_DictObjRemove, Tcl_DictObjSize, Tcl_DictObjFirst, Tcl_DictObjNext, Tcl_DictObjDone, Tcl_DictObjPutKeyList, Tcl_DictObjRemoveKeyList - manipulate Tcl values as dictionaries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Obj *
Tcl_NewDictObj()
int
Tcl_DictObjGet(interp, dictPtr, keyPtr, valuePtrPtr)
int
Tcl_DictObjPut(interp, dictPtr, keyPtr, valuePtr)
int
Tcl_DictObjRemove(interp, dictPtr, keyPtr)
int
Tcl_DictObjSize(interp, dictPtr, sizePtr)
int
Tcl_DictObjFirst(interp, dictPtr, searchPtr,
                 keyPtrPtr, valuePtrPtr, donePtr)
void
Tcl_DictObjNext(searchPtr, keyPtrPtr, valuePtrPtr, donePtr)
void
Tcl_DictObjDone(searchPtr)
int
Tcl_DictObjPutKeyList(interp, dictPtr, keyc, keyv, valuePtr)
int
Tcl_DictObjRemoveKeyList(interp, dictPtr, keyc, keyv)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>If an error occurs while converting a value to be a dictionary value, an error message is left in the interpreter's result value unless <i>interp</i> is NULL.</dd> 
<dt>Tcl_Obj <i>*dictPtr</i> (in/out)</dt> 
<dd>Points to the dictionary value to be manipulated. If <i>dictPtr</i> does not already point to a dictionary value, an attempt will be made to convert it to one.</dd> 
<dt>Tcl_Obj <i>*keyPtr</i> (in)</dt> 
<dd>Points to the key for the key/value pair being manipulated within the dictionary value.</dd> 
<dt>Tcl_Obj <i>**keyPtrPtr</i> (out)</dt> 
<dd>Points to a variable that will have the key from a key/value pair placed within it. May be NULL to indicate that the caller is not interested in the key.</dd> 
<dt>Tcl_Obj <i>*valuePtr</i> (in)</dt> 
<dd>Points to the value for the key/value pair being manipulated within the dictionary value (or sub-value, in the case of <b>Tcl_DictObjPutKeyList</b>.)</dd> 
<dt>Tcl_Obj <i>**valuePtrPtr</i> (out)</dt> 
<dd>Points to a variable that will have the value from a key/value pair placed within it. For <b>Tcl_DictObjFirst</b> and <b>Tcl_DictObjNext</b>, this may be NULL to indicate that the caller is not interested in the value.</dd> 
<dt>int <i>*sizePtr</i> (out)</dt> 
<dd>Points to a variable that will have the number of key/value pairs contained within the dictionary placed within it.</dd> 
<dt>Tcl_DictSearch <i>*searchPtr</i> (in/out)</dt> 
<dd>Pointer to record to use to keep track of progress in enumerating all key/value pairs in a dictionary. The contents of the record will be initialized by the call to <b>Tcl_DictObjFirst</b>. If the enumerating is to be terminated before all values in the dictionary have been returned, the search record <i>must</i> be passed to <b>Tcl_DictObjDone</b> to enable the internal locks to be released.</dd> 
<dt>int <i>*donePtr</i> (out)</dt> 
<dd>Points to a variable that will have a non-zero value written into it when the enumeration of the key/value pairs in a dictionary has completed, and a zero otherwise.</dd> 
<dt>int <i>keyc</i> (in)</dt> 
<dd>Indicates the number of keys that will be supplied in the <i>keyv</i> array.</dd> 
<dt>Tcl_Obj *const <i>*keyv</i> (in)</dt> 
<dd>Array of <i>keyc</i> pointers to values that <b>Tcl_DictObjPutKeyList</b> and <b>Tcl_DictObjRemoveKeyList</b> will use to locate the key/value pair to manipulate within the sub-dictionaries of the main dictionary value passed to them. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Tcl dictionary values have an internal representation that supports efficient mapping from keys to values and which guarantees that the particular ordering of keys within the dictionary remains the same modulo any keys being deleted (which removes them from the order) or added (which adds them to the end of the order). If reinterpreted as a list, the values at the even-valued indices in the list will be the keys of the dictionary, and each will be followed (in the odd-valued index) by the value associated with that key.</p>
<p>The procedures described in this man page are used to create, modify, index, and iterate over dictionary values from C code.</p>
<p><b>Tcl_NewDictObj</b> creates a new, empty dictionary value. The string representation of the value will be invalid, and the reference count of the value will be zero.</p>
<p><b>Tcl_DictObjGet</b> looks up the given key within the given dictionary and writes a pointer to the value associated with that key into the variable pointed to by <i>valuePtrPtr</i>, or a NULL if the key has no mapping within the dictionary. The result of this procedure is <b>TCL_OK</b>, or <b>TCL_ERROR</b> if the <i>dictPtr</i> cannot be converted to a dictionary.</p>
<p><b>Tcl_DictObjPut</b> updates the given dictionary so that the given key maps to the given value; any key may exist at most once in any particular dictionary. The dictionary must not be shared, but the key and value may be. This procedure may increase the reference count of both key and value if it proves necessary to store them. Neither key nor value should be NULL. The result of this procedure is <b>TCL_OK</b>, or <b>TCL_ERROR</b> if the <i>dictPtr</i> cannot be converted to a dictionary.</p>
<p><b>Tcl_DictObjRemove</b> updates the given dictionary so that the given key has no mapping to any value. The dictionary must not be shared, but the key may be. The key actually stored in the dictionary will have its reference count decremented if it was present. It is not an error if the key did not previously exist. The result of this procedure is <b>TCL_OK</b>, or <b>TCL_ERROR</b> if the <i>dictPtr</i> cannot be converted to a dictionary.</p>
<p><b>Tcl_DictObjSize</b> updates the given variable with the number of key/value pairs currently in the given dictionary. The result of this procedure is <b>TCL_OK</b>, or <b>TCL_ERROR</b> if the <i>dictPtr</i> cannot be converted to a dictionary.</p>
<p><b>Tcl_DictObjFirst</b> commences an iteration across all the key/value pairs in the given dictionary, placing the key and value in the variables pointed to by the <i>keyPtrPtr</i> and <i>valuePtrPtr</i> arguments (which may be NULL to indicate that the caller is uninterested in they key or variable respectively.) The next key/value pair in the dictionary may be retrieved with <b>Tcl_DictObjNext</b>. Concurrent updates of the dictionary's internal representation will not modify the iteration processing unless the dictionary is unshared, when this will trigger premature termination of the iteration instead (which Tcl scripts cannot trigger via the <b>dict</b> command.) The <i>searchPtr</i> argument points to a piece of context that is used to identify which particular iteration is being performed, and is initialized by the call to <b>Tcl_DictObjFirst</b>. The <i>donePtr</i> argument points to a variable that is updated to be zero of there are further key/value pairs to be iterated over, or non-zero if the iteration is complete. The order of iteration is implementation-defined. If the <i>dictPtr</i> argument cannot be converted to a dictionary, <b>Tcl_DictObjFirst</b> returns <b>TCL_ERROR</b> and the iteration is not commenced, and otherwise it returns <b>TCL_OK</b>.</p>
<p>When <b>Tcl_DictObjFirst</b> is called upon a dictionary, a lock is placed on the dictionary to enable that dictionary to be iterated over safely without regard for whether the dictionary is modified during the iteration. Because of this, once the iteration over a dictionary's keys has finished (whether because all values have been iterated over as indicated by the variable indicated by the <i>donePtr</i> argument being set to one, or because no further values are required) the <b>Tcl_DictObjDone</b> function must be called with the same <i>searchPtr</i> as was passed to <b>Tcl_DictObjFirst</b> so that the internal locks can be released. Once a particular <i>searchPtr</i> is passed to <b>Tcl_DictObjDone</b>, passing it to <b>Tcl_DictObjNext</b> (without first initializing it with <b>Tcl_DictObjFirst</b>) will result in no values being produced and the variable pointed to by <i>donePtr</i> being set to one. It is safe to call <b>Tcl_DictObjDone</b> multiple times on the same <i>searchPtr</i> for each call to <b>Tcl_DictObjFirst</b>.</p>
<p>The procedures <b>Tcl_DictObjPutKeyList</b> and <b>Tcl_DictObjRemoveKeyList</b> are the close analogues of <b>Tcl_DictObjPut</b> and <b>Tcl_DictObjRemove</b> respectively, except that instead of working with a single dictionary, they are designed to operate on a nested tree of dictionaries, with inner dictionaries stored as values inside outer dictionaries. The <i>keyc</i> and <i>keyv</i> arguments specify a list of keys (with outermost keys first) that acts as a path to the key/value pair to be affected. Note that there is no corresponding operation for reading a value for a path as this is easy to construct from repeated use of <b>Tcl_DictObjGet</b>. With <b>Tcl_DictObjPutKeyList</b>, nested dictionaries are created for non-terminal keys where they do not already exist. With <b>Tcl_DictObjRemoveKeyList</b>, all non-terminal keys must exist and have dictionaries as their values.</p> <h2>EXAMPLE</h2>
<p>Using the dictionary iteration interface to search determine if there is a key that maps to itself:</p>
 <pre>Tcl_DictSearch search;
Tcl_Obj *key, *value;
int done;
/*
 * Assume interp and objPtr are parameters.  This is the
 * idiomatic way to start an iteration over the dictionary; it
 * sets a lock on the internal representation that ensures that
 * there are no concurrent modification issues when normal
 * reference count management is also used.  The lock is
 * released automatically when the loop is finished, but must
 * be released manually when an exceptional exit from the loop
 * is performed. However it is safe to try to release the lock
 * even if we've finished iterating over the loop.
 */
if (<b>Tcl_DictObjFirst</b>(interp, objPtr, &amp;search,
        &amp;key, &amp;value, &amp;done) != TCL_OK) {
    return TCL_ERROR;
}
for (; !done ; <b>Tcl_DictObjNext</b>(&amp;search, &amp;key, &amp;value, &amp;done)) {
    /*
     * Note that strcmp() is not a good way of comparing
     * values and is just used here for demonstration
     * purposes.
     */
    if (!strcmp(Tcl_GetString(key), Tcl_GetString(value))) {
        break;
    }
}
<b>Tcl_DictObjDone</b>(&amp;search);
Tcl_SetObjResult(interp, Tcl_NewBooleanObj(!done));
return TCL_OK;</pre> <h2>SEE ALSO</h2>
<p>Tcl_NewObj, Tcl_DecrRefCount, Tcl_IncrRefCount, Tcl_InitObjHashTable</p> <h2>KEYWORDS</h2>
<p>dict, dict value, dictionary, dictionary value, hash table, iteration, value</p>
