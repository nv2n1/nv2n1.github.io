---
title: "Tcl_HandleTblUseCount(3)"
name: "tcl_handletblusecount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_handletblusecount/"
description: "Tcl_HandleAlloc, Tcl_HandleFree, Tcl_HandleTblInit, Tcl_HandleTblRelease, Tcl_HandleTblUseCount, Tcl_HandleWalk, Tcl_HandleXlate – Dynamic, handle addressable tables."
---

<p>Tcl_HandleAlloc, Tcl_HandleFree, Tcl_HandleTblInit, Tcl_HandleTblRelease, Tcl_HandleTblUseCount, Tcl_HandleWalk, Tcl_HandleXlate – Dynamic, handle addressable tables.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tclExtend.h&gt;
void_pt
Tcl_HandleTblInit (const char *handleBase,
                   int         entrySize,
                   int         initEntries);
int
Tcl_HandleTblUseCount (void_pt  headerPtr,
                       int      amount);
void
Tcl_HandleTblRelease (void_pt headerPtr);
void_pt
Tcl_HandleAlloc (void_pt   headerPtr,
                 char     *handlePtr);
void_pt
Tcl_HandleXlate (Tcl_Interp *interp,
                 void_pt     headerPtr,
                 const char *handle);
void_pt
Tcl_HandleWalk (void_pt   headerPtr,
                int      *walkKeyPtr);
void
Tcl_WalkKeyToHandle (void_pt   headerPtr,
                     int       walkKey,
                     char     *handlePtr);
void
Tcl_HandleFree (void_pt headerPtr,
                void_pt entryPtr);</code></pre><h2>DESCRIPTION</h2>
<p>The Tcl handle facility provides a way to manage table entries that may be referenced by a textual handle from Tcl code. This is provided for applications that need to create data structures in one command, return a reference (i.e. pointer) to that particular data structure and then access that data structure in other commands. An example application is file handles.</p>
<p>A handle consists of a base name, which is some unique, meaningful name, such as `<b>file</b>' and a numeric value appended to the base name (e.g. `file3'). The handle facility is designed to provide a standard mechanism for building Tcl commands that allocate and access table entries based on an entry index. The tables are expanded when needed, consequently pointers to entries should not be kept, as they will become invalid when the table is expanded. If the table entries are large or pointers must be kept to the entries, then the the entries should be allocated separately and pointers kept in the handle table. A use count is kept on the table. This use count is intended to determine when a table shared by multiple commands is to be release.</p> <h3>Tcl_HandleTblInit</h3>
<p>Create and initialize a Tcl dynamic handle table. The use count on the table is set to one.</p>
<p>Parameters:</p>
<p><b>o </b><i>handleBase</i> - The base name of the handle, the handle will be returned in the form &quot;baseNN&quot;, where NN is the table entry number.
<br/>
<b>o </b><i>entrySize</i> - The size of an entry, in bytes.
<br/>
<b>o </b><i>initEntries</i> - Initial size of the table, in entries.</p>
<p>Returns:</p>
<p>A pointer to the table header.</p> <h3>Tcl_HandleTblUseCount</h3>
<p>Alter the handle table use count by the specified amount, which can be positive or negative. Amount may be zero to retrieve the use count.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - Pointer to the table header.
<br/>
<b>o </b><i>amount</i> - The amount to alter the use count by.</p>
<p>Returns:</p>
<p>The resulting use count.</p> <h3>Tcl_HandleTblRelease</h3>
<p>Decrement the use count on a Tcl dynamic handle table. If the count goes to zero or negative, then release the table.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - Pointer to the table header.</p> <h3>Tcl_HandleAlloc</h3>
<p>Allocate an entry and associate a handle with it.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - A pointer to the table header.
<br/>
<b>o </b><i>handlePtr</i> - Buffer to return handle in. It must be big enough to hold the name.</p>
<p>Returns:</p>
<p>A pointer to the allocated entry (user part).</p> <h3>Tcl_HandleXlate</h3>
<p>Translate a handle to a entry pointer.</p>
<p>Parameters:</p>
<p><b>o </b><i>interp</i> - A error message may be returned in result.
<br/>
<b>o </b><i>headerPtr</i> - A pointer to the table header.</p><p>o <i>handle</i> - The handle assigned to the entry.</p> <p>Returns:</p>
<p>A pointer to the entry, or NULL if an error occurred.</p> <h3>Tcl_HandleWalk</h3>
<p>Walk through and find every allocated entry in a table. Entries may be deallocated during a walk, but should not be allocated.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - A pointer to the table header.
<br/>
<b>o </b><i>walkKeyPtr</i> - Pointer to a variable to use to keep track of the place in the table. The variable should be initialized to -1 before the first call.</p><p>Returns:</p><p>A pointer to the next allocated entry, or NULL if there are not more.</p> <h3>Tcl_WalkKeyToHandle</h3>
<p>Convert a walk key, as returned from a call to Tcl_HandleWalk into a handle. The Tcl_HandleWalk must have succeeded.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - A pointer to the table header.
<br/>
<b>o </b><i>walkKey</i> - The walk key.
<br/>
<b>o </b><i>handlePtr</i> - Buffer to return handle in. It must be big enough to hold the name.</p> <h3>Tcl_HandleFree</h3>
<p>Frees a handle table entry.</p>
<p>Parameters:</p>
<p><b>o </b><i>headerPtr</i> - A pointer to the table header.
<br/>
<b>o </b><i>entryPtr</i> - Entry to free.</p>
