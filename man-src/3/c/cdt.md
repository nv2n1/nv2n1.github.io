---

title: "cdt(3)"
name: "cdt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdt/"
description: "Cdt – container data types"
---

<p><b>Cdt</b> - container data types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cdt.h&gt;</code></pre><h3>DICTIONARY TYPES</h3><pre><code>Dt_t;
Dtdisc_t;
Dtmethod_t;
Dtlink_t;
Dtstat_t;</code></pre><h3>DICTIONARY CONTROL</h3><pre><code>Dt_t*       dtopen(const Dtdisc_t* disc, const Dtmethod_t* meth);
int         dtclose(Dt_t* dt);
void        dtclear(dt);
Dtmethod_t* dtmethod(Dt_t* dt, const Dtmethod_t* meth);
Dtdisc_t*   dtdisc(Dt_t* dt, const Dtdisc_t* disc);
Dt_t*       dtview(Dt_t* dt, Dt_t* view);</code></pre><h3>STORAGE METHODS</h3><pre><code>Dtmethod_t* Dtset;
Dtmethod_t* Dtoset;
Dtmethod_t* Dtobag;</code></pre><h3>DISCIPLINE</h3><pre><code>#define DTDISC(disc,key,size,link,makef,freef,comparf)
typedef void*      (*Dtmake_f)(void*, Dtdisc_t*);
typedef void         (*Dtfree_f)(void*, Dtdisc_t*);
typedef int          (*Dtcompar_f)(Dt_t*, void*, void*, Dtdisc_t*);</code></pre><h3>OBJECT OPERATIONS</h3><pre><code>void*   dtinsert(Dt_t* dt, void* obj);
void*   dtdelete(Dt_t* dt, void* obj);
void*   dtdetach(Dt_t* dt, void* obj);
void*   dtsearch(Dt_t* dt, void* obj);
void*   dtmatch(Dt_t* dt, void* key);
void*   dtfirst(Dt_t* dt);
void*   dtnext(Dt_t* dt, void* obj);
void*   dtlast(Dt_t* dt);
void*   dtprev(Dt_t* dt, void* obj);
void*   dtfinger(Dt_t* dt);
void*   dtrenew(Dt_t* dt, void* obj);
int       dtwalk(Dt_t* dt, int (*userf)(void*, void*), void*);
Dtlink_t* dtflatten(Dt_t* dt);
Dtlink_t* dtlink(Dt_t*, Dtlink_t* link);
void*   dtobj(Dt_t* dt, Dtlink_t* link);
Dtlink_t* dtextract(Dt_t* dt);
int       dtrestore(Dt_t* dt, Dtlink_t* link);</code></pre><h3>DICTIONARY STATUS</h3><pre><code>int       dtsize(Dt_t* dt);
int       dtstat(Dt_t* dt, Dtstat_t*, int all);</code></pre><h3>HASH FUNCTIONS</h3><pre><code>unsigned int dtstrhash(void *str, int n);</code></pre><h2>DESCRIPTION</h2>
<p><i>Cdt</i> manages run-time dictionaries using standard container data types: unordered set/multiset, ordered set/multiset, list, and stack.</p> <h3>DICTIONARY TYPES</h3> <h3>Dt_t</h3>
<p>This is the type of a dictionary handle.</p> <h3>Dtdisc_t</h3>
<p>This defines the type of a discipline structure which describes object lay-out and manipulation functions.</p> <h3>Dtmethod_t</h3>
<p>This defines the type of a container method.</p> <h3>Dtlink_t</h3>
<p>This is the type of a dictionary object holder (see dtdisc()<i>.)</i></p> <h3>Dtstat_t</h3>
<p>This is the type of a structure to return dictionary statistics (see dtstat()<i>.)</i></p> <h3>DICTIONARY CONTROL</h3> <h3>Dt_t* dtopen(const Dtdisc_t* disc, const Dtmethod_t* meth)</h3>
<p>This creates a new dictionary. disc<i> is a discipline structure to describe object format.</i> <i>meth</i> specifies a manipulation method. dtopen()<i> returns the new dictionary or NULL</i> on error.</p> <h3>int dtclose(Dt_t* dt)</h3>
<p>This deletes dt<i> and its objects.</i> <i>Note that dtclose()</i> fails if dt<i> is being viewed by</i> <i>some other dictionaries (see dtview()</i>). dtclose()<i> returns 0</i> on success and -1<i> on error.</i></p> <h3>void dtclear(Dt_t* dt)</h3>
<p>This deletes all objects in dt<i> without closing dt</i>.</p> <h3>Dtmethod_t dtmethod(Dt_t* dt, const Dtmethod_t* meth)</h3>
<p>If meth<i> is NULL</i>, dtmethod()<i> returns the current method.</i> <i>Otherwise, it changes the storage method of dt</i> to meth<i>.</i> <i>Switching to and from Dtset</i> and Dtoset/Dtobag<i> may cause</i> <i>objects to be rehashed, reordered, or removed as the case requires.</i> <i>dtmethod()</i> returns the previous method or NULL<i> on error.</i></p> <h3>Dtdisc_t* dtdisc(Dt_t* dt, const Dtdisc_t* disc)</h3>
<p>If disc<i> is NULL</i>, dtdisc()<i> returns the current discipline.</i> <i>Otherwise, it changes the discipline of dt</i> to disc<i>.</i> <i>Objects may be rehashed, reordered, or removed as appropriate.</i> <i>dtdisc()</i> returns the previous discipline on success and NULL<i> on error.</i></p> <h3>Dt_t* dtview(Dt_t* dt, Dt_t* view)</h3>
<p>A viewpath allows a search or walk starting from a dictionary to continue to another. dtview()<i> first terminates any current view from dt</i> to another dictionary. Then, if view<i> is NULL</i>, dtview<i> returns the terminated view dictionary.</i> <i>If view</i> is not NULL<i>, a viewpath from dt</i> to view<i> is established.</i> <i>dtview()</i> returns dt<i> on success and NULL</i> on error.</p>
<p>It is an error to have dictionaries on a viewpath with different storage methods. In addition, dictionaries on the same view path should treat objects in a consistent manner with respect to comparison or hashing. If not, undefined behaviors may result.</p> <h3>STORAGE METHODS</h3>
<p>Storage methods are of type Dtmethod_t*<i>.</i> <i></i><i>Cdt</i><i> supports the following methods:</i></p> <h3>Dtoset</h3> <h3>Dtobag</h3>
<p>Objects are ordered by comparisons. Dtoset<i> keeps unique objects.</i> <i>Dtobag</i> allows repeatable objects.</p> <h3>Dtset</h3>
<p>Objects are unordered. Dtset<i> keeps unique objects.</i> <i>This method uses a hash table with chaining to manage the objects.</i></p> <h3>DISCIPLINE</h3>
<p>Object format and associated management functions are defined in the type Dtdisc_t<i>:</i></p>
<pre>    typedef struct
    { int        key, size;
      int        link;
      Dtmake_f   makef;
      Dtfree_f   freef;
      Dtcompar_f comparf;
    } Dtdisc_t;
</pre> <h3>int key, size</h3>
<p>Each object obj is identified by a key used for object comparison or hashing. key should be non-negative and defines an offset into obj. If size is negative, the key is a null-terminated string with starting address *(void**)((char*)obj+key). If size is zero, the key is a null-terminated string with starting address (void*)((char*)obj+key). Finally, if size is positive, the key is a byte array of length size starting at (void*)((char*)obj+key).</p> <h3>int link</h3>
<p>Let obj be an object to be inserted into dt as discussed below. If link is negative, an internally allocated object holder is used to hold obj. Otherwise, obj should have a Dtlink_t structure embedded link bytes into it, i.e., at address (Dtlink_t*)((char*)obj+link).</p> <h3>void* (*makef)(void* obj, Dtdisc_t* disc)</h3>
<p>If makef is not NULL, dtinsert(dt,obj) will call it to make a copy of obj suitable for insertion into dt. If makef is NULL, obj itself will be inserted into dt.</p> <h3>void (*freef)(void* obj, Dtdisc_t* disc)</h3>
<p>If not NULL, freef is used to destroy data associated with obj.</p> <h3>int (*comparf)(Dt_t* dt, void* key1, void* key2, Dtdisc_t* disc)</h3>
<p>If not NULL, comparf is used to compare two keys. Its return value should be &lt;0, =0, or &gt;0 to indicate whether key1 is smaller, equal to, or larger than key2. All three values are significant for method Dtoset and Dtobag. For other methods, a zero value indicates equality and a non-zero value indicates inequality. If (*comparf)() is NULL, an internal function is used to compare the keys as defined by the Dtdisc_t.size field.</p> <h3>#define DTDISC(disc,key,size,link,makef,freef,comparf)</h3>
<p>This macro function initializes the discipline pointed to by disc with the given values.</p> <h3>OBJECT OPERATIONS</h3> <h3>void* dtinsert(Dt_t* dt, void* obj)</h3>
<p>This function adds an object prototyped by obj into dt. dtinsert() performs the same function for all methods. If there is an existing object in dt matching obj and the storage method is Dtset or Dtoset, dtinsert() will simply return the matching object. Otherwise, a new object is inserted according to the method in use. See Dtdisc_t.makef for object construction. The new object or a matching object as noted will be returned on success while NULL is returned on error.</p> <h3>void* dtdelete(Dt_t* dt, void* obj)</h3>
<p>If obj is not NULL, there are two cases. If the method in use is not Dtobag, the first object matching obj is deleted. On the other hand, if the method in use is or Dtobag, the library check to see if obj is in the dictionary and delete it. If obj is not in the dictionary, some object matching it will be deleted. See Dtdisc_t.freef for object destruction. dtdelete() returns the deleted object (even if it was deallocated) or NULL on error.</p> <h3>void* dtdetach(Dt_t* dt, void* obj)</h3>
<p>This function is similar to dtdelete() but the object to be deleted from dt will not be freed (via the discipline freef function).</p> <h3>void* dtsearch(Dt_t* dt, void* obj)</h3> <h3>void* dtmatch(Dt_t* dt, void* key)</h3>
<p>These functions find an object matching obj or key either from dt or from some dictionary accessible from dt via a viewpath (see dtview().) dtsearch() and dtmatch() return the matching object or NULL on failure.</p> <h3>void* dtfirst(Dt_t* dt)</h3> <h3>void* dtnext(Dt_t* dt, void* obj)</h3>
<p>dtfirst() returns the first object in dt. dtnext() returns the object following obj. Objects are ordered based on the storage method in use. For Dtoset and Dtobag, objects are ordered by object comparisons. For Dtset, objects are ordered by some internal order (more below). Thus, objects in a dictionary or a viewpath can be walked using a for(;;) loop as below.</p>
<pre>    for(obj = dtfirst(dt); obj; obj = dtnext(dt,obj))
</pre>
<p>When a dictionary uses Dtset, the object order is determined upon a call to dtfirst()/dtlast(). This order is frozen until a call dtnext()/dtprev() returns NULL or when these same functions are called with a NULL object argument. It is important that a dtfirst()/dtlast() call be balanced by a dtnext()/dtprev() call as described. Nested loops will require multiple balancing, once per loop. If loop balancing is not done carefully, either performance is degraded or unexpected behaviors may result.</p> <h3>void* dtlast(Dt_t* dt)</h3> <h3>void* dtprev(Dt_t* dt, void* obj)</h3>
<p>dtlast() and dtprev() are like dtfirst() and dtnext() but work in reverse order. Note that dictionaries on a viewpath are still walked in order but objects in each dictionary are walked in reverse order.</p> <h3>void* dtfinger(Dt_t* dt)</h3>
<p>This function returns the <i>current object</i> of dt<i>, if any.</i> <i>The current object is defined after a successful call to one of</i> <i>dtsearch()</i>, dtmatch()<i>, dtinsert()</i>, dtfirst()<i>, dtnext()</i>, dtlast()<i>, or dtprev()</i>. As a side effect of this implementation of <i>Cdt</i>, when a dictionary is based on Dtoset<i> and Dtobag</i>, the current object is always defined and is the root of the tree.</p> <h3>void* dtrenew(Dt_t* dt, void* obj)</h3>
<p>This function repositions and perhaps rehashes an object obj<i> after its key has been changed.</i> <i>dtrenew()</i> only works if obj<i> is the current object (see dtfinger()</i>).</p> <h3>dtwalk(Dt_t* dt, int (*userf)(void*, void*), void* data)</h3>
<p>This function calls (*userf)(obj,data)<i> on each object in dt</i> and other dictionaries viewable from it. If userf()<i> returns a &lt;0</i> value, dtwalk()<i> terminates and returns the same value.</i> <i>dtwalk()</i> returns 0<i> on completion.</i></p> <h3>Dtlink_t* dtflatten(Dt_t* dt)</h3> <h3>Dtlink_t* dtlink(Dt_t* dt, Dtlink_t* link)</h3> <h3>void* dtobj(Dt_t* dt, Dtlink_t* link)</h3>
<p>Using dtfirst()/dtnext()<i> or dtlast()/dtprev()</i> to walk a single dictionary can incur significant cost due to function calls. For efficient walking of a single directory (i.e., no viewpathing), dtflatten()<i> and dtlink()</i> can be used. Objects in dt<i> are made into a linked list and walked as follows:</i></p>
<pre>    for(link = dtflatten(dt); link; link = dtlink(dt,link) )
</pre>
<p>Note that dtflatten() returns a list of type Dtlink_t*, not void*. That is, it returns a dictionary holder pointer, not a user object pointer (although both are the same if the discipline field link is zero.) The macro function dtlink() returns the dictionary holder object following link. The macro function dtobj(dt,link) returns the user object associated with link, Beware that the flattened object list is unflattened on any dictionary operations other than dtlink().</p> <h3>Dtlink_t* dtextract(Dt_t* dt)</h3> <h3>int dtrestore(Dt_t* dt, Dtlink_t* link)</h3>
<p>dtextract() extracts all objects from dt and makes it appear empty. dtrestore() repopulates dt with objects previously obtained via dtextract(). dtrestore() will fail if dt is not empty. These functions can be used to share a same dt handle among many sets of objects. They are useful to reduce dictionary overhead in an application that creates many concurrent dictionaries. It is important that the same discipline and method are in use at both extraction and restoration. Otherwise, undefined behaviors may result.</p> <h3>DICTIONARY INFORMATION</h3> <h3>int dtsize(Dt_t* dt)</h3>
<p>This function returns the number of objects stored in dt.</p> <h3>int dtstat(Dt_t *dt, Dtstat_t* st, int all)</h3>
<p>This function reports dictionary statistics. If all is non-zero, all fields of st are filled. Otherwise, only the dt_type and dt_size fields are filled. It returns 0 on success and -1 on error.</p>
<p>Dtstat_t contains the below fields:</p>
<dl> 
<dt>int dt_type:</dt> 
<dd>This is one of DT_SET, DT_OSET, and DT_OBAG.</dd> 
<dt>int dt_size:</dt> 
<dd>This contains the number of objects in the dictionary.</dd> 
<dt>size_t dt_n:</dt> 
<dd>For Dtset, this is the number of non-empty chains in the hash table. For Dtoset and Dtobag, this is the deepest level in the tree (counting from zero.) Each level in the tree contains all nodes of equal distance from the root node. dt_n and the below two fields are undefined for other methods.</dd> 
<dt>size_t dt_max:</dt> 
<dd>For Dtset, this is the size of a largest chain. For Dtoset and Dtobag, this is the size of a largest level.</dd> 
<dt>size_t *dt_count:</dt> 
<dd>For Dtset, this is the list of counts for chains of particular sizes. For example, dt_count[1] is the number of chains of size 1. For Dtoset and Dtobag, this is the list of sizes of the levels. For example, dt_count[1] is the size of level 1.</dd>
</dl> <h3>HASH FUNCTIONS</h3> <h3>unsigned int dtstrhash(void *str, int n)</h3>
<p>This function computes hash values from bytes or strings. dtstrhash() computes a new hash value from string str. If n is positive, str is a byte array of length n; otherwise, str is a null-terminated string.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Dtset are based on hash tables with move-to-front collision chains. Dtoset and Dtobag are based on top-down splay trees.</p> <h2>AUTHOR</h2>
<p>Kiem-Phong Vo, kpv@research.att.com</p>
