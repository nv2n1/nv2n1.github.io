---
title: "tcmpool(3)"
name: "tcmpool"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcmpool/"
description: "tcutil – the utility API"
---

<p>tcutil – the utility API</p>
 <h2>DESCRIPTION</h2>
<p>The utility API is a set of routines to handle records on memory easily. Especially, extensible string, array list, hash map, and ordered tree are useful.</p>
<p>To use the utility API, include `<b>tcutil.h</b>' and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;time.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCXSTR</b>' are used for extensible string. An extensible string object is created with the function `<b>tcxstrnew</b>' and is deleted with the function `<b>tcxstrdel</b>'. Objects whose type is pointer to `<b>TCLIST</b>' are used for array list. A list object is created with the function `<b>tclistnew</b>' and is deleted with the function `<b>tclistdel</b>'. Objects whose type is pointer to `<b>TCMAP</b>' are used for hash map. A map object is created with the function `<b>tcmapnew</b>' and is deleted with the function `<b>tcmapdel</b>'. Objects whose type is pointer to `<b>TCTREE</b>' are used for ordered tree. A tree object is created with the function `<b>tctreenew</b>' and is deleted with the function `<b>tctreedel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
 <h2>API OF BASIC UTILITIES</h2>
<p>The constant `tcversion' is the string containing the version information.</p>

<p><br/>
<b>extern const char *tcversion;</b></p>
<p>The variable `tcfatalfunc' is the pointer to the call back function for handling a fatal error.</p>

<p><br/>
<b>extern void (*tcfatalfunc)(const char *);</b></p><p>The argument specifies the error message.</p>
<p>The initial value of this variable is `NULL'. If the value is `NULL', the default function is called when a fatal error occurs. A fatal error occurs when memory allocation is failed.</p> <p>The function `tcmalloc' is used in order to allocate a region on memory.</p>

<p><br/>
<b>void *tcmalloc(size_t </b><i>size</i><b>);</b></p><p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the pointer to the allocated region.</p>
<p>This function handles failure of memory allocation implicitly. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tccalloc' is used in order to allocate a nullified region on memory.</p>

<p><br/>
<b>void *tccalloc(size_t </b><i>nmemb</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>nmemb</i>' specifies the number of elements.</p>
<p>`<i>size</i>' specifies the size of each element.</p>
<p>The return value is the pointer to the allocated nullified region.</p>
<p>This function handles failure of memory allocation implicitly. Because the region of the return value is allocated with the `calloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcrealloc' is used in order to re-allocate a region on memory.</p>

<p><br/>
<b>void *tcrealloc(void *</b><i>ptr</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the pointer to the re-allocated region.</p>
<p>This function handles failure of memory allocation implicitly. Because the region of the return value is allocated with the `realloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmemdup' is used in order to duplicate a region on memory.</p>

<p><br/>
<b>void *tcmemdup(const void *</b><i>ptr</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the pointer to the allocated region of the duplicate.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcstrdup' is used in order to duplicate a string on memory.</p>

<p><br/>
<b>char *tcstrdup(const void *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>The return value is the allocated string equivalent to the specified string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcfree' is used in order to free a region on memory.</p>

<p><br/>
<b>void tcfree(void *</b><i>ptr</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region. If it is `NULL', this function has no effect.</p>
<p>Although this function is just a wrapper of `free' call, this is useful in applications using another package of the `malloc' series.</p>  <h2>API OF EXTENSIBLE STRING</h2>
<p>The function `tcxstrnew' is used in order to create an extensible string object.</p>

<p><br/>
<b>TCXSTR *tcxstrnew(void);</b></p><p>The return value is the new extensible string object.</p> <p>The function `tcxstrnew2' is used in order to create an extensible string object from a character string.</p>

<p><br/>
<b>TCXSTR *tcxstrnew2(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string of the initial content.</p>
<p>The return value is the new extensible string object containing the specified string.</p> <p>The function `tcxstrnew3' is used in order to create an extensible string object with the initial allocation size.</p>

<p><br/>
<b>TCXSTR *tcxstrnew3(int </b><i>asiz</i><b>);</b></p><p>`<i>asiz</i>' specifies the initial allocation size.</p>
<p>The return value is the new extensible string object.</p> <p>The function `tcxstrdup' is used in order to copy an extensible string object.</p>

<p><br/>
<b>TCXSTR *tcxstrdup(const TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>The return value is the new extensible string object equivalent to the specified object.</p> <p>The function `tcxstrdel' is used in order to delete an extensible string object.</p>

<p><br/>
<b>void tcxstrdel(TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tcxstrcat' is used in order to concatenate a region to the end of an extensible string object.</p>

<p><br/>
<b>void tcxstrcat(TCXSTR *</b><i>xstr</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>`<i>ptr</i>' specifies the pointer to the region to be appended.</p>
<p>`<i>size</i>' specifies the size of the region.</p> <p>The function `tcxstrcat2' is used in order to concatenate a character string to the end of an extensible string object.</p>

<p><br/>
<b>void tcxstrcat2(TCXSTR *</b><i>xstr</i><b>, const char *</b><i>str</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>`<i>str</i>' specifies the string to be appended.</p> <p>The function `tcxstrptr' is used in order to get the pointer of the region of an extensible string object.</p>

<p><br/>
<b>const void *tcxstrptr(const TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>The return value is the pointer of the region of the object.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string.</p> <p>The function `tcxstrsize' is used in order to get the size of the region of an extensible string object.</p>

<p><br/>
<b>int tcxstrsize(const TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>The return value is the size of the region of the object.</p> <p>The function `tcxstrclear' is used in order to clear an extensible string object.</p>

<p><br/>
<b>void tcxstrclear(TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>The internal buffer of the object is cleared and the size is set zero.</p> <p>The function `tcxstrprintf' is used in order to perform formatted output into an extensible string object.</p>

<p><br/>
<b>void tcxstrprintf(TCXSTR *</b><i>xstr</i><b>, const char *</b><i>format</i><b>, ...);</b></p><p>`<i>xstr</i>' specifies the extensible string object.</p>
<p>`<i>format</i>' specifies the printf-like format string. The conversion character `%' can be used with such flag characters as `s', `d', `o', `u', `x', `X', `c', `e', `E', `f', `g', `G', `@', `?', `b', and `%'. `@' works as with `s' but escapes meta characters of XML. `?' works as with `s' but escapes meta characters of URL. `b' converts an integer to the string as binary numbers. The other conversion character work as with each original.</p>
<p>The other arguments are used according to the format string.</p> <p>The function `tcsprintf' is used in order to allocate a formatted string on memory.</p>

<p><br/>
<b>char *tcsprintf(const char *</b><i>format</i><b>, ...);</b></p><p>`<i>format</i>' specifies the printf-like format string. The conversion character `%' can be used with such flag characters as `s', `d', `o', `u', `x', `X', `c', `e', `E', `f', `g', `G', `@', `?', `b', and `%'. `@' works as with `s' but escapes meta characters of XML. `?' works as with `s' but escapes meta characters of URL. `b' converts an integer to the string as binary numbers. The other conversion character work as with each original.</p>
<p>The other arguments are used according to the format string.</p>
<p>The return value is the pointer to the region of the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p>  <h2>API OF ARRAY LIST</h2>
<p>The function `tclistnew' is used in order to create a list object.</p>

<p><br/>
<b>TCLIST *tclistnew(void);</b></p><p>The return value is the new list object.</p> <p>The function `tclistnew2' is used in order to create a list object with expecting the number of elements.</p>

<p><br/>
<b>TCLIST *tclistnew2(int </b><i>anum</i><b>);</b></p><p>`<i>anum</i>' specifies the number of elements expected to be stored in the list.</p>
<p>The return value is the new list object.</p> <p>The function `tclistnew3' is used in order to create a list object with initial string elements.</p>

<p><br/>
<b>TCLIST *tclistnew3(const char *</b><i>str</i><b>, ...);</b></p><p>`<i>str</i>' specifies the string of the first element.</p>
<p>The other arguments are other elements. They should be trailed by a `NULL' argument.</p>
<p>The return value is the new list object.</p> <p>The function `tclistdup' is used in order to copy a list object.</p>

<p><br/>
<b>TCLIST *tclistdup(const TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>The return value is the new list object equivalent to the specified object.</p> <p>The function `tclistdel' is used in order to delete a list object.</p>

<p><br/>
<b>void tclistdel(TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tclistnum' is used in order to get the number of elements of a list object.</p>

<p><br/>
<b>int tclistnum(const TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>The return value is the number of elements of the list.</p> <p>The function `tclistval' is used in order to get the pointer to the region of an element of a list object.</p>

<p><br/>
<b>const void *tclistval(const TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the value.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. If `index' is equal to or more than the number of elements, the return value is `NULL'.</p> <p>The function `tclistval2' is used in order to get the string of an element of a list object.</p>

<p><br/>
<b>const char *tclistval2(const TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element.</p>
<p>The return value is the string of the value.</p>
<p>If `index' is equal to or more than the number of elements, the return value is `NULL'.</p> <p>The function `tclistpush' is used in order to add an element at the end of a list object.</p>

<p><br/>
<b>void tclistpush(TCLIST *</b><i>list</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the new element.</p>
<p>`<i>size</i>' specifies the size of the region.</p> <p>The function `tclistpush2' is used in order to add a string element at the end of a list object.</p>

<p><br/>
<b>void tclistpush2(TCLIST *</b><i>list</i><b>, const char *</b><i>str</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>str</i>' specifies the string of the new element.</p> <p>The function `tclistpop' is used in order to remove an element of the end of a list object.</p>

<p><br/>
<b>void *tclistpop(TCLIST *</b><i>list</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the removed element.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If the list is empty, the return value is `NULL'.</p> <p>The function `tclistpop2' is used in order to remove a string element of the end of a list object.</p>

<p><br/>
<b>char *tclistpop2(TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>The return value is the string of the removed element.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If the list is empty, the return value is `NULL'.</p> <p>The function `tclistunshift' is used in order to add an element at the top of a list object.</p>

<p><br/>
<b>void tclistunshift(TCLIST *</b><i>list</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the new element.</p>
<p>`<i>size</i>' specifies the size of the region.</p> <p>The function `tclistunshift2' is used in order to add a string element at the top of a list object.</p>

<p><br/>
<b>void tclistunshift2(TCLIST *</b><i>list</i><b>, const char *</b><i>str</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>str</i>' specifies the string of the new element.</p> <p>The function `tclistshift' is used in order to remove an element of the top of a list object.</p>

<p><br/>
<b>void *tclistshift(TCLIST *</b><i>list</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the removed element.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If the list is empty, the return value is `NULL'.</p> <p>The function `tclistshift2' is used in order to remove a string element of the top of a list object.</p>

<p><br/>
<b>char *tclistshift2(TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>The return value is the string of the removed element.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If the list is empty, the return value is `NULL'.</p> <p>The function `tclistinsert' is used in order to add an element at the specified location of a list object.</p>

<p><br/>
<b>void tclistinsert(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the new element.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the new element.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>If `index' is equal to or more than the number of elements, this function has no effect.</p> <p>The function `tclistinsert2' is used in order to add a string element at the specified location of a list object.</p>

<p><br/>
<b>void tclistinsert2(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, const char *</b><i>str</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the new element.</p>
<p>`<i>str</i>' specifies the string of the new element.</p>
<p>If `index' is equal to or more than the number of elements, this function has no effect.</p> <p>The function `tclistremove' is used in order to remove an element at the specified location of a list object.</p>

<p><br/>
<b>void *tclistremove(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element to be removed.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the removed element.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If `index' is equal to or more than the number of elements, no element is removed and the return value is `NULL'.</p> <p>The function `tclistremove2' is used in order to remove a string element at the specified location of a list object.</p>

<p><br/>
<b>char *tclistremove2(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element to be removed.</p>
<p>The return value is the string of the removed element.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. If `index' is equal to or more than the number of elements, no element is removed and the return value is `NULL'.</p> <p>The function `tclistover' is used in order to overwrite an element at the specified location of a list object.</p>

<p><br/>
<b>void tclistover(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element to be overwritten.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the new content.</p>
<p>`<i>size</i>' specifies the size of the new content.</p>
<p>If `index' is equal to or more than the number of elements, this function has no effect.</p> <p>The function `tclistover2' is used in order to overwrite a string element at the specified location of a list object.</p>

<p><br/>
<b>void tclistover2(TCLIST *</b><i>list</i><b>, int </b><i>index</i><b>, const char *</b><i>str</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>index</i>' specifies the index of the element to be overwritten.</p>
<p>`<i>str</i>' specifies the string of the new content.</p>
<p>If `index' is equal to or more than the number of elements, this function has no effect.</p> <p>The function `tclistsort' is used in order to sort elements of a list object in lexical order.</p>

<p><br/>
<b>void tclistsort(TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p> <p>The function `tclistlsearch' is used in order to search a list object for an element using liner search.</p>

<p><br/>
<b>int tclistlsearch(const TCLIST *</b><i>list</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the key.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the index of a corresponding element or -1 if there is no corresponding element.</p>
<p>If two or more elements correspond, the former returns.</p> <p>The function `tclistbsearch' is used in order to search a list object for an element using binary search.</p>

<p><br/>
<b>int tclistbsearch(const TCLIST *</b><i>list</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>list</i>' specifies the list object. It should be sorted in lexical order.</p>
<p>`<i>ptr</i>' specifies the pointer to the region of the key.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the index of a corresponding element or -1 if there is no corresponding element.</p>
<p>If two or more elements correspond, which returns is not defined.</p> <p>The function `tclistclear' is used in order to clear a list object.</p>

<p><br/>
<b>void tclistclear(TCLIST *</b><i>list</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>All elements are removed.</p> <p>The function `tclistdump' is used in order to serialize a list object into a byte array.</p>

<p><br/>
<b>void *tclistdump(const TCLIST *</b><i>list</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>list</i>' specifies the list object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result serial region.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tclistload' is used in order to create a list object from a serialized byte array.</p>

<p><br/>
<b>TCLIST *tclistload(const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region of serialized byte array.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is a new list object.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p>  <h2>API OF HASH MAP</h2>
<p>The function `tcmapnew' is used in order to create a map object.</p>

<p><br/>
<b>TCMAP *tcmapnew(void);</b></p><p>The return value is the new map object.</p> <p>The function `tcmapnew2' is used in order to create a map object with specifying the number of the buckets.</p>

<p><br/>
<b>TCMAP *tcmapnew2(uint32_t </b><i>bnum</i><b>);</b></p><p>`<i>bnum</i>' specifies the number of the buckets.</p>
<p>The return value is the new map object.</p> <p>The function `tcmapnew3' is used in order to create a map object with initial string elements.</p>

<p><br/>
<b>TCMAP *tcmapnew3(const char *</b><i>str</i><b>, ...);</b></p><p>`<i>str</i>' specifies the string of the first element.</p>
<p>The other arguments are other elements. They should be trailed by a `NULL' argument.</p>
<p>The return value is the new map object.</p>
<p>The key and the value of each record are situated one after the other.</p> <p>The function `tcmapdup' is used in order to copy a map object.</p>

<p><br/>
<b>TCMAP *tcmapdup(const TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The return value is the new map object equivalent to the specified object.</p> <p>The function `tcmapdel' is used in order to delete a map object.</p>

<p><br/>
<b>void tcmapdel(TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tcmapput' is used in order to store a record into a map object.</p>

<p><br/>
<b>void tcmapput(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If a record with the same key exists in the map, it is overwritten.</p> <p>The function `tcmapput2' is used in order to store a string record into a map object.</p>

<p><br/>
<b>void tcmapput2(TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If a record with the same key exists in the map, it is overwritten.</p> <p>The function `tcmapputkeep' is used in order to store a new record into a map object.</p>

<p><br/>
<b>bool tcmapputkeep(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the map, this function has no effect.</p> <p>The function `tcmapputkeep2' is used in order to store a new string record into a map object.</p>

<p><br/>
<b>bool tcmapputkeep2(TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the map, this function has no effect.</p> <p>The function `tcmapputcat' is used in order to concatenate a value at the end of the value of the existing record in a map object.</p>

<p><br/>
<b>void tcmapputcat(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcmapputcat2' is used in order to concatenate a string value at the end of the value of the existing record in a map object.</p>

<p><br/>
<b>void tcmapputcat2(TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcmapout' is used in order to remove a record of a map object.</p>

<p><br/>
<b>bool tcmapout(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmapout2' is used in order to remove a string record of a map object.</p>

<p><br/>
<b>bool tcmapout2(TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmapget' is used in order to retrieve a record in a map object.</p>

<p><br/>
<b>const void *tcmapget(const TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string.</p> <p>The function `tcmapget2' is used in order to retrieve a string record in a map object.</p>

<p><br/>
<b>const char *tcmapget2(const TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned when no record corresponds.</p> <p>The function `tcmapmove' is used in order to move a record to the edge of a map object.</p>

<p><br/>
<b>bool tcmapmove(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, bool </b><i>head</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of a key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>head</i>' specifies the destination which is the head if it is true or the tail if else.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmapmove2' is used in order to move a string record to the edge of a map object.</p>

<p><br/>
<b>bool tcmapmove2(TCMAP *</b><i>map</i><b>, const char *</b><i>kstr</i><b>, bool </b><i>head</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kstr</i>' specifies the string of a key.</p>
<p>`<i>head</i>' specifies the destination which is the head if it is true or the tail if else.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmapiterinit' is used in order to initialize the iterator of a map object.</p>

<p><br/>
<b>void tcmapiterinit(TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The iterator is used in order to access the key of every record stored in the map object.</p> <p>The function `tcmapiternext' is used in order to get the next key of the iterator of a map object.</p>

<p><br/>
<b>const void *tcmapiternext(TCMAP *</b><i>map</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcmapiternext2' is used in order to get the next key string of the iterator of a map object.</p>

<p><br/>
<b>const char *tcmapiternext2(TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcmaprnum' is used in order to get the number of records stored in a map object.</p>

<p><br/>
<b>uint64_t tcmaprnum(const TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The return value is the number of the records stored in the map object.</p> <p>The function `tcmapmsiz' is used in order to get the total size of memory used in a map object.</p>

<p><br/>
<b>uint64_t tcmapmsiz(const TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The return value is the total size of memory used in a map object.</p> <p>The function `tcmapkeys' is used in order to create a list object containing all keys in a map object.</p>

<p><br/>
<b>TCLIST *tcmapkeys(const TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The return value is the new list object containing all keys in the map object.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcmapvals' is used in order to create a list object containing all values in a map object.</p>

<p><br/>
<b>TCLIST *tcmapvals(const TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>The return value is the new list object containing all values in the map object.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcmapaddint' is used in order to add an integer to a record in a map object.</p>

<p><br/>
<b>int tcmapaddint(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcmapadddouble' is used in order to add a real number to a record in a map object.</p>

<p><br/>
<b>double tcmapadddouble(TCMAP *</b><i>map</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcmapclear' is used in order to clear a map object.</p>

<p><br/>
<b>void tcmapclear(TCMAP *</b><i>map</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>All records are removed.</p> <p>The function `tcmapcutfront' is used in order to remove front records of a map object.</p>

<p><br/>
<b>void tcmapcutfront(TCMAP *</b><i>map</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>num</i>' specifies the number of records to be removed.</p> <p>The function `tcmapdump' is used in order to serialize a map object into a byte array.</p>

<p><br/>
<b>void *tcmapdump(const TCMAP *</b><i>map</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>map</i>' specifies the map object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result serial region.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmapload' is used in order to create a map object from a serialized byte array.</p>

<p><br/>
<b>TCMAP *tcmapload(const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region of serialized byte array.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is a new map object.</p>
<p>Because the object of the return value is created with the function `tcmapnew', it should be deleted with the function `tcmapdel' when it is no longer in use.</p>  <h2>API OF ORDERED TREE</h2>
<p>The function `tctreenew' is used in order to create a tree object.</p>

<p><br/>
<b>TCTREE *tctreenew(void);</b></p><p>The return value is the new tree object.</p> <p>The function `tctreenew2' is used in order to create a tree object with specifying the custom comparison function.</p>

<p><br/>
<b>TCTREE *tctreenew2(TCCMP </b><i>cmp</i><b>, void *</b><i>cmpop</i><b>);</b></p><p>`<i>cmp</i>' specifies the pointer to the custom comparison function. It receives five parameters. The first parameter is the pointer to the region of one key. The second parameter is the size of the region of one key. The third parameter is the pointer to the region of the other key. The fourth parameter is the size of the region of the other key. The fifth parameter is the pointer to the optional opaque object. It returns positive if the former is big, negative if the latter is big, 0 if both are equivalent.</p>
<p>`<i>cmpop</i>' specifies an arbitrary pointer to be given as a parameter of the comparison function. If it is not needed, `NULL' can be specified.</p>
<p>The return value is the new tree object.</p>
<p>The default comparison function compares keys of two records by lexical order. The functions `tccmplexical' (default), `tccmpdecimal', `tccmpint32', and `tccmpint64' are built-in.</p> <p>The function `tctreedup' is used in order to copy a tree object.</p>

<p><br/>
<b>TCTREE *tctreedup(const TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The return value is the new tree object equivalent to the specified object.</p> <p>The function `tctreedel' is used in order to delete a tree object.</p>

<p><br/>
<b>void tctreedel(TCTREE *</b><i>tree</i><b>);</b></p><p>`tree' specifies the tree object.</p>
<p>Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tctreeput' is used in order to store a record into a tree object.</p>

<p><br/>
<b>void tctreeput(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If a record with the same key exists in the tree, it is overwritten.</p> <p>The function `tctreeput2' is used in order to store a string record into a tree object.</p>

<p><br/>
<b>void tctreeput2(TCTREE *</b><i>tree</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If a record with the same key exists in the tree, it is overwritten.</p> <p>The function `tctreeputkeep' is used in order to store a new record into a tree object.</p>

<p><br/>
<b>bool tctreeputkeep(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the tree, this function has no effect.</p> <p>The function `tctreeputkeep2' is used in order to store a new string record into a tree object.</p>

<p><br/>
<b>bool tctreeputkeep2(TCTREE *</b><i>tree</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the tree, this function has no effect.</p> <p>The function `tctreeputcat' is used in order to concatenate a value at the end of the value of the existing record in a tree object.</p>

<p><br/>
<b>void tctreeputcat(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tctreeputcat2' is used in order to concatenate a string value at the end of the value of the existing record in a tree object.</p>

<p><br/>
<b>void tctreeputcat2(TCTREE *</b><i>tree</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tctreeout' is used in order to remove a record of a tree object.</p>

<p><br/>
<b>bool tctreeout(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tctreeout2' is used in order to remove a string record of a tree object.</p>

<p><br/>
<b>bool tctreeout2(TCTREE *</b><i>tree</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tctreeget' is used in order to retrieve a record in a tree object.</p>

<p><br/>
<b>const void *tctreeget(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string.</p> <p>The function `tctreeget2' is used in order to retrieve a string record in a tree object.</p>

<p><br/>
<b>const char *tctreeget2(TCTREE *</b><i>tree</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned when no record corresponds.</p> <p>The function `tctreeiterinit' is used in order to initialize the iterator of a tree object.</p>

<p><br/>
<b>void tctreeiterinit(TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The iterator is used in order to access the key of every record stored in the tree object.</p> <p>The function `tctreeiternext' is used in order to get the next key of the iterator of a tree object.</p>

<p><br/>
<b>const void *tctreeiternext(TCTREE *</b><i>tree</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. The order of iteration is assured to be ascending of the keys.</p> <p>The function `tctreeiternext2' is used in order to get the next key string of the iterator of a tree object.</p>

<p><br/>
<b>const char *tctreeiternext2(TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>The order of iteration is assured to be ascending of the keys.</p> <p>The function `tctreernum' is used in order to get the number of records stored in a tree object.</p>

<p><br/>
<b>uint64_t tctreernum(const TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The return value is the number of the records stored in the tree object.</p> <p>The function `tctreemsiz' is used in order to get the total size of memory used in a tree object.</p>

<p><br/>
<b>uint64_t tctreemsiz(const TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The return value is the total size of memory used in a tree object.</p> <p>The function `tctreekeys' is used in order to create a list object containing all keys in a tree object.</p>

<p><br/>
<b>TCLIST *tctreekeys(const TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The return value is the new list object containing all keys in the tree object.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tctreevals' is used in order to create a list object containing all values in a tree object.</p>

<p><br/>
<b>TCLIST *tctreevals(const TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>The return value is the new list object containing all values in the tree object.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tctreeaddint' is used in order to add an integer to a record in a tree object.</p>

<p><br/>
<b>int tctreeaddint(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tctreeadddouble' is used in order to add a real number to a record in a tree object.</p>

<p><br/>
<b>double tctreeadddouble(TCTREE *</b><i>tree</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tctreeclear' is used in order to clear a tree object.</p>

<p><br/>
<b>void tctreeclear(TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>All records are removed.</p> <p>The function `tctreecutfringe' is used in order to remove fringe records of a tree object.</p>

<p><br/>
<b>void tctreecutfringe(TCTREE *</b><i>tree</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>num</i>' specifies the number of records to be removed.</p> <p>The function `tctreedump' is used in order to serialize a tree object into a byte array.</p>

<p><br/>
<b>void *tctreedump(const TCTREE *</b><i>tree</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>tree</i>' specifies the tree object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result serial region.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tctreeload' is used in order to create a tree object from a serialized byte array.</p>

<p><br/>
<b>TCTREE *tctreeload(const void *</b><i>ptr</i><b>, int </b><i>size</i><b>, TCCMP </b><i>cmp</i><b>, void *</b><i>cmpop</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region of serialized byte array.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>cmp</i>' specifies the pointer to the custom comparison function.</p>
<p>`<i>cmpop</i>' specifies an arbitrary pointer to be given as a parameter of the comparison function.</p>
<p>If it is not needed, `NULL' can be specified.</p>
<p>The return value is a new tree object.</p>
<p>Because the object of the return value is created with the function `tctreenew', it should be deleted with the function `tctreedel' when it is no longer in use.</p>  <h2>API OF ON-MEMORY HASH DATABASE</h2>
<p>The function `tcmdbnew' is used in order to create an on-memory hash database object.</p>

<p><br/>
<b>TCMDB *tcmdbnew(void);</b></p><p>The return value is the new on-memory hash database object.</p>
<p>The object can be shared by plural threads because of the internal mutex.</p> <p>The function `tcmdbnew2' is used in order to create an on-memory hash database object with specifying the number of the buckets.</p>

<p><br/>
<b>TCMDB *tcmdbnew2(uint32_t </b><i>bnum</i><b>);</b></p><p>`<i>bnum</i>' specifies the number of the buckets.</p>
<p>The return value is the new on-memory hash database object.</p>
<p>The object can be shared by plural threads because of the internal mutex.</p> <p>The function `tcmdbdel' is used in order to delete an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbdel(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p> <p>The function `tcmdbput' is used in order to store a record into an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbput(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcmdbput2' is used in order to store a string record into an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbput2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcmdbputkeep' is used in order to store a new record into an on-memory hash database object.</p>

<p><br/>
<b>bool tcmdbputkeep(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcmdbputkeep2' is used in order to store a new string record into an on-memory hash database object.</p>

<p><br/>
<b>bool tcmdbputkeep2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcmdbputcat' is used in order to concatenate a value at the end of the existing record in an on-memory hash database.</p>

<p><br/>
<b>void tcmdbputcat(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcmdbputcat2' is used in order to concatenate a string at the end of the existing record in an on-memory hash database.</p>

<p><br/>
<b>void tcmdbputcat2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcmdbout' is used in order to remove a record of an on-memory hash database object.</p>

<p><br/>
<b>bool tcmdbout(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmdbout2' is used in order to remove a string record of an on-memory hash database object.</p>

<p><br/>
<b>bool tcmdbout2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcmdbget' is used in order to retrieve a record in an on-memory hash database object.</p>

<p><br/>
<b>void *tcmdbget(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmdbget2' is used in order to retrieve a string record in an on-memory hash database object.</p>

<p><br/>
<b>char *tcmdbget2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmdbvsiz' is used in order to get the size of the value of a record in an on-memory hash database object.</p>

<p><br/>
<b>int tcmdbvsiz(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcmdbvsiz2' is used in order to get the size of the value of a string record in an on-memory hash database object.</p>

<p><br/>
<b>int tcmdbvsiz2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcmdbiterinit' is used in order to initialize the iterator of an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbiterinit(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>The iterator is used in order to access the key of every record stored in the on-memory hash database.</p> <p>The function `tcmdbiternext' is used in order to get the next key of the iterator of an on-memory hash database object.</p>

<p><br/>
<b>void *tcmdbiternext(TCMDB *</b><i>mdb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return</p>
<p>value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcmdbiternext2' is used in order to get the next key string of the iterator of an on-memory hash database object.</p>

<p><br/>
<b>char *tcmdbiternext2(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcmdbfwmkeys' is used in order to get forward matching keys in an on-memory hash database object.</p>

<p><br/>
<b>TCLIST *tcmdbfwmkeys(TCMDB *</b><i>mdb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcmdbfwmkeys2' is used in order to get forward matching string keys in an on-memory hash database object.</p>

<p><br/>
<b>TCLIST *tcmdbfwmkeys2(TCMDB *</b><i>mdb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcmdbrnum' is used in order to get the number of records stored in an on-memory hash database object.</p>

<p><br/>
<b>uint64_t tcmdbrnum(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>The return value is the number of the records stored in the database.</p> <p>The function `tcmdbmsiz' is used in order to get the total size of memory used in an on-memory hash database object.</p>

<p><br/>
<b>uint64_t tcmdbmsiz(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>The return value is the total size of memory used in the database.</p> <p>The function `tcmdbaddint' is used in order to add an integer to a record in an on-memory hash database object.</p>

<p><br/>
<b>int tcmdbaddint(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcmdbadddouble' is used in order to add a real number to a record in an on-memory hash database object.</p>

<p><br/>
<b>double tcmdbadddouble(TCMDB *</b><i>mdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcmdbvanish' is used in order to clear an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbvanish(TCMDB *</b><i>mdb</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>All records are removed.</p> <p>The function `tcmdbcutfront' is used in order to remove front records of an on-memory hash database object.</p>

<p><br/>
<b>void tcmdbcutfront(TCMDB *</b><i>mdb</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>mdb</i>' specifies the on-memory hash database object.</p>
<p>`<i>num</i>' specifies the number of records to be removed.</p>  <h2>API OF ON-MEMORY TREE DATABASE</h2>
<p>The function `tcndbnew' is used in order to create an on-memory tree database object.</p>

<p><br/>
<b>TCNDB *tcndbnew(void);</b></p><p>The return value is the new on-memory tree database object.</p>
<p>The object can be shared by plural threads because of the internal mutex.</p> <p>The function `tcndbnew2' is used in order to create an on-memory tree database object with specifying the custom comparison function.</p>

<p><br/>
<b>TCNDB *tcndbnew2(TCCMP </b><i>cmp</i><b>, void *</b><i>cmpop</i><b>);</b></p><p>`<i>cmp</i>' specifies the pointer to the custom comparison function.</p>
<p>`<i>cmpop</i>' specifies an arbitrary pointer to be given as a parameter of the comparison function. If it is not needed, `NULL' can be specified.</p>
<p>The return value is the new on-memory tree database object.</p>
<p>The default comparison function compares keys of two records by lexical order. The functions `tccmplexical' (default), `tccmpdecimal', `tccmpint32', and `tccmpint64' are built-in. The object can be shared by plural threads because of the internal mutex.</p> <p>The function `tcndbdel' is used in order to delete an on-memory tree database object.</p>

<p><br/>
<b>void tcndbdel(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p> <p>The function `tcndbput' is used in order to store a record into an on-memory tree database object.</p>

<p><br/>
<b>void tcndbput(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcndbput2' is used in order to store a string record into an on-memory tree database object.</p>

<p><br/>
<b>void tcndbput2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcndbputkeep' is used in order to store a new record into an on-memory tree database object.</p>

<p><br/>
<b>bool tcndbputkeep(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcndbputkeep2' is used in order to store a new string record into an on-memory tree database object.</p>

<p><br/>
<b>bool tcndbputkeep2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcndbputcat' is used in order to concatenate a value at the end of the existing record in an on-memory tree database.</p>

<p><br/>
<b>void tcndbputcat(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcndbputcat2' is used in order to concatenate a string at the end of the existing record in an on-memory tree database.</p>

<p><br/>
<b>void tcndbputcat2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcndbout' is used in order to remove a record of an on-memory tree database object.</p>

<p><br/>
<b>bool tcndbout(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcndbout2' is used in order to remove a string record of an on-memory tree database object.</p>

<p><br/>
<b>bool tcndbout2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true. False is returned when no record corresponds to the specified key.</p> <p>The function `tcndbget' is used in order to retrieve a record in an on-memory tree database object.</p>

<p><br/>
<b>void *tcndbget(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcndbget2' is used in order to retrieve a string record in an on-memory tree database object.</p>

<p><br/>
<b>char *tcndbget2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned when no record corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcndbvsiz' is used in order to get the size of the value of a record in an on-memory tree database object.</p>

<p><br/>
<b>int tcndbvsiz(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcndbvsiz2' is used in order to get the size of the value of a string record in an on-memory tree database object.</p>

<p><br/>
<b>int tcndbvsiz2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcndbiterinit' is used in order to initialize the iterator of an on-memory tree database object.</p>

<p><br/>
<b>void tcndbiterinit(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>The iterator is used in order to access the key of every record stored in the on-memory database.</p> <p>The function `tcndbiternext' is used in order to get the next key of the iterator of an on-memory tree database object.</p>

<p><br/>
<b>void *tcndbiternext(TCNDB *</b><i>ndb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcndbiternext2' is used in order to get the next key string of the iterator of an on-memory tree database object.</p>

<p><br/>
<b>char *tcndbiternext2(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record can be fetched from the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. The order of iteration is assured to be the same as the stored order.</p> <p>The function `tcndbfwmkeys' is used in order to get forward matching keys in an on-memory tree database object.</p>

<p><br/>
<b>TCLIST *tcndbfwmkeys(TCNDB *</b><i>ndb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcndbfwmkeys2' is used in order to get forward matching string keys in an on-memory tree database object.</p>

<p><br/>
<b>TCLIST *tcndbfwmkeys2(TCNDB *</b><i>ndb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcndbrnum' is used in order to get the number of records stored in an on-memory tree database object.</p>

<p><br/>
<b>uint64_t tcndbrnum(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>The return value is the number of the records stored in the database.</p> <p>The function `tcndbmsiz' is used in order to get the total size of memory used in an on-memory tree database object.</p>

<p><br/>
<b>uint64_t tcndbmsiz(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>The return value is the total size of memory used in the database.</p> <p>The function `tcndbaddint' is used in order to add an integer to a record in an on-memory tree database object.</p>

<p><br/>
<b>int tcndbaddint(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcndbadddouble' is used in order to add a real number to a record in an on-memory tree database object.</p>

<p><br/>
<b>double tcndbadddouble(TCNDB *</b><i>ndb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>The return value is the summation value.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcndbvanish' is used in order to clear an on-memory tree database object.</p>

<p><br/>
<b>void tcndbvanish(TCNDB *</b><i>ndb</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>All records are removed.</p> <p>The function `tcndbcutfringe' is used in order to remove fringe records of an on-memory tree database object.</p>

<p><br/>
<b>void tcndbcutfringe(TCNDB *</b><i>ndb</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>ndb</i>' specifies the on-memory tree database object.</p>
<p>`<i>num</i>' specifies the number of records to be removed.</p>  <h2>API OF MEMORY POOL</h2>
<p>The function `tcmpoolnew' is used in order to create a memory pool object.</p>

<p><br/>
<b>TCMPOOL *tcmpoolnew(void);</b></p><p>The return value is the new memory pool object.</p> <p>The function `tcmpooldel' is used in order to delete a memory pool object.</p>

<p><br/>
<b>void tcmpooldel(TCMPOOL *</b><i>mpool</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tcmpoolpush' is used in order to relegate an arbitrary object to a memory pool object.</p>

<p><br/>
<b>void *tcmpoolpush(TCMPOOL *</b><i>mpool</i><b>, void *</b><i>ptr</i><b>, void (*</b><i>del</i><b>)(void *));</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>ptr</i>' specifies the pointer to the object to be relegated. If it is `NULL', this function has no effect.</p>
<p>`<i>del</i>' specifies the pointer to the function to delete the object.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified object is deleted when the memory pool object is deleted.</p> <p>The function `tcmpoolpushptr' is used in order to relegate an allocated region to a memory pool object.</p>

<p><br/>
<b>void *tcmpoolpushptr(TCMPOOL *</b><i>mpool</i><b>, void *</b><i>ptr</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>ptr</i>' specifies the pointer to the region to be relegated. If it is `NULL', this function has no effect.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified region is released when the memory pool object is deleted.</p> <p>The function `tcmpoolpushxstr' is used in order to relegate an extensible string object to a memory pool object.</p>

<p><br/>
<b>TCXSTR *tcmpoolpushxstr(TCMPOOL *</b><i>mpool</i><b>, TCXSTR *</b><i>xstr</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>xstr</i>' specifies the extensible string object. If it is `NULL', this function has no effect.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified object is deleted when the memory pool object is deleted.</p> <p>The function `tcmpoolpushlist' is used in order to relegate a list object to a memory pool object.</p>

<p><br/>
<b>TCLIST *tcmpoolpushlist(TCMPOOL *</b><i>mpool</i><b>, TCLIST *</b><i>list</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>list</i>' specifies the list object. If it is `NULL', this function has no effect.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified object is deleted when the memory pool object is deleted.</p> <p>The function `tcmpoolpushmap' is used in order to relegate a map object to a memory pool object.</p>

<p><br/>
<b>TCMAP *tcmpoolpushmap(TCMPOOL *</b><i>mpool</i><b>, TCMAP *</b><i>map</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>map</i>' specifies the map object. If it is `NULL', this function has no effect.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified object is deleted when the memory pool object is deleted.</p> <p>The function `tcmpoolpushtree' is used in order to relegate a tree object to a memory pool object.</p>

<p><br/>
<b>TCTREE *tcmpoolpushtree(TCMPOOL *</b><i>mpool</i><b>, TCTREE *</b><i>tree</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>tree</i>' specifies the tree object. If it is `NULL', this function has no effect.</p>
<p>The return value is the pointer to the given object.</p>
<p>This function assures that the specified object is deleted when the memory pool object is deleted.</p> <p>The function `tcmpoolmalloc' is used in order to allocate a region relegated to a memory pool object.</p>

<p><br/>
<b>void *tcmpoolmalloc(TCMPOOL *</b><i>mpool</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>The return value is the pointer to the allocated region under the memory pool.</p> <p>The function `tcmpoolxstrnew' is used in order to create an extensible string object relegated to a memory pool object.</p>

<p><br/>
<b>TCXSTR *tcmpoolxstrnew(TCMPOOL *</b><i>mpool</i><b>);</b></p><p>The return value is the new extensible string object under the memory pool.</p> <p>The function `tcmpoollistnew' is used in order to create a list object relegated to a memory pool object.</p>

<p><br/>
<b>TCLIST *tcmpoollistnew(TCMPOOL *</b><i>mpool</i><b>);</b></p><p>The return value is the new list object under the memory pool.</p> <p>The function `tcmpoolmapnew' is used in order to create a map object relegated to a memory pool object.</p>

<p><br/>
<b>TCMAP *tcmpoolmapnew(TCMPOOL *</b><i>mpool</i><b>);</b></p><p>The return value is the new map object under the memory pool.</p> <p>The function `tcmpooltreenew' is used in order to create a tree object relegated to a memory pool object.</p>

<p><br/>
<b>TCTREE *tcmpooltreenew(TCMPOOL *</b><i>mpool</i><b>);</b></p><p>The return value is the new tree object under the memory pool.</p> <p>The function `tcmpoolpop' is used in order to remove the most recently installed cleanup handler of a memory pool object.</p>

<p><br/>
<b>void tcmpoolpop(TCMPOOL *</b><i>mpool</i><b>, bool </b><i>exe</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>exe</i>' specifies whether to execute the destructor of the removed handler.</p> <p>The function `tcmpoolclear' is used in order to remove all cleanup handler of a memory pool object.</p>

<p><br/>
<b>void tcmpoolclear(TCMPOOL *</b><i>mpool</i><b>, bool </b><i>exe</i><b>);</b></p><p>`<i>mpool</i>' specifies the memory pool object.</p>
<p>`<i>exe</i>' specifies whether to execute the destructors of the removed handlers.</p> <p>The function `tcmpoolglobal' is used in order to get the global memory pool object.</p>

<p><br/>
<b>TCMPOOL *tcmpoolglobal(void);</b></p><p>The return value is the global memory pool object.</p>
<p>The global memory pool object is a singleton and assured to be deleted when the process is terminating normally.</p>  <h2>API OF MISCELLANEOUS UTILITIES</h2>
<p>The function `tclmax' is used in order to get the larger value of two integers.</p>

<p><br/>
<b>long tclmax(long </b><i>a</i><b>, long </b><i>b</i><b>);</b></p><p>`<i>a</i>' specifies an integer.</p>
<p>`<i>b</i>' specifies the other integer.</p>
<p>The return value is the larger value of the two.</p> <p>The function `tclmin' is used in order to get the lesser value of two integers.</p>

<p><br/>
<b>long tclmin(long </b><i>a</i><b>, long </b><i>b</i><b>);</b></p><p>`<i>a</i>' specifies an integer.</p>
<p>`<i>b</i>' specifies the other integer.</p>
<p>The return value is the lesser value of the two.</p> <p>The function `tclrand' is used in order to get a random number as long integer based on uniform distribution.</p>

<p><br/>
<b>unsigned long tclrand(void);</b></p><p>The return value is the random number between 0 and `ULONG_MAX'.</p>
<p>This function uses the random number source device and generates a real random number if possible.</p> <p>The function `tcdrand' is used in order to get a random number as double decimal based on uniform distribution.</p>

<p><br/>
<b>double tcdrand(void);</b></p><p>The return value is the random number equal to or greater than 0, and less than 1.0.</p>
<p>This function uses the random number source device and generates a real random number if possible.</p> <p>The function `tcdrandnd' is used in order to get a random number as double decimal based on normal distribution.</p>

<p><br/>
<b>double tcdrandnd(double </b><i>avg</i><b>, double </b><i>sd</i><b>);</b></p><p>`<i>avg</i>' specifies the average.</p>
<p>`<i>sd</i>' specifies the standard deviation.</p>
<p>The return value is the random number.</p>
<p>This function uses the random number source device and generates a real random number if possible.</p> <p>The function `tcstricmp' is used in order to compare two strings with case insensitive evaluation.</p>

<p><br/>
<b>int tcstricmp(const char *</b><i>astr</i><b>, const char *</b><i>bstr</i><b>);</b></p><p>`<i>astr</i>' specifies a string.</p>
<p>`<i>bstr</i>' specifies of the other string.</p>
<p>The return value is positive if the former is big, negative if the latter is big, 0 if both are equivalent.</p> <p>The function `tcstrfwm' is used in order to check whether a string begins with a key.</p>

<p><br/>
<b>bool tcstrfwm(const char *</b><i>str</i><b>, const char *</b><i>key</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>key</i>' specifies the forward matching key string.</p>
<p>The return value is true if the target string begins with the key, else, it is false.</p> <p>The function `tcstrifwm' is used in order to check whether a string begins with a key with case insensitive evaluation.</p>

<p><br/>
<b>bool tcstrifwm(const char *</b><i>str</i><b>, const char *</b><i>key</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>key</i>' specifies the forward matching key string.</p>
<p>The return value is true if the target string begins with the key, else, it is false.</p> <p>The function `tcstrbwm' is used in order to check whether a string ends with a key.</p>

<p><br/>
<b>bool tcstrbwm(const char *</b><i>str</i><b>, const char *</b><i>key</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>key</i>' specifies the backward matching key string.</p>
<p>The return value is true if the target string ends with the key, else, it is false.</p> <p>The function `tcstribwm' is used in order to check whether a string ends with a key with case insensitive evaluation.</p>

<p><br/>
<b>bool tcstribwm(const char *</b><i>str</i><b>, const char *</b><i>key</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>key</i>' specifies the backward matching key string.</p>
<p>The return value is true if the target string ends with the key, else, it is false.</p> <p>The function `tcstrdist' is used in order to calculate the edit distance of two strings.</p>

<p><br/>
<b>int tcstrdist(const char *</b><i>astr</i><b>, const char *</b><i>bstr</i><b>);</b></p><p>`<i>astr</i>' specifies a string.</p>
<p>`<i>bstr</i>' specifies of the other string.</p>
<p>The return value is the edit distance which is known as the Levenshtein distance. The cost is calculated by byte.</p> <p>The function `tcstrdistutf' is used in order to calculate the edit distance of two UTF-8 strings.</p>

<p><br/>
<b>int tcstrdistutf(const char *</b><i>astr</i><b>, const char *</b><i>bstr</i><b>);</b></p><p>`<i>astr</i>' specifies a string.</p>
<p>`<i>bstr</i>' specifies of the other string.</p>
<p>The return value is the edit distance which is known as the Levenshtein distance. The cost is calculated by Unicode character.</p> <p>The function `tcstrtoupper' is used in order to convert the letters of a string into upper case.</p>

<p><br/>
<b>char *tcstrtoupper(char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string to be converted.</p>
<p>The return value is the string itself.</p> <p>The function `tcstrtolower' is used in order to convert the letters of a string into lower case.</p>

<p><br/>
<b>char *tcstrtolower(char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string to be converted.</p>
<p>The return value is the string itself.</p> <p>The function `tcstrtrim' is used in order to cut space characters at head or tail of a string.</p>

<p><br/>
<b>char *tcstrtrim(char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string to be converted.</p>
<p>The return value is the string itself.</p> <p>The function `tcstrsqzspc' is used in order to squeeze space characters in a string and trim it.</p>

<p><br/>
<b>char *tcstrsqzspc(char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string to be converted.</p>
<p>The return value is the string itself.</p> <p>The function `tcstrsubchr' is used in order to substitute characters in a string.</p>

<p><br/>
<b>char *tcstrsubchr(char *</b><i>str</i><b>, const char *</b><i>rstr</i><b>, const char *</b><i>sstr</i><b>);</b></p><p>`<i>str</i>' specifies the string to be converted.</p>
<p>`<i>rstr</i>' specifies the string containing characters to be replaced.</p>
<p>`<i>sstr</i>' specifies the string containing characters to be substituted.</p>
<p>If the substitute string is shorter then the replacement string, corresponding characters are removed.</p> <p>The function `tcstrcntutf' is used in order to count the number of characters in a string of UTF-8.</p>

<p><br/>
<b>int tcstrcntutf(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string of UTF-8.</p>
<p>The return value is the number of characters in the string.</p> <p>The function `tcstrcututf' is used in order to cut a string of UTF-8 at the specified number of characters.</p>

<p><br/>
<b>char *tcstrcututf(char *</b><i>str</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>str</i>' specifies the string of UTF-8.</p>
<p>`<i>num</i>' specifies the number of characters to be kept.</p>
<p>The return value is the string itself.</p> <p>The function `tcstrutftoucs' is used in order to convert a UTF-8 string into a UCS-2 array.</p>

<p><br/>
<b>void tcstrutftoucs(const char *</b><i>str</i><b>, uint16_t *</b><i>ary</i><b>, int *</b><i>np</i><b>);</b></p><p>`<i>str</i>' specifies the UTF-8 string.</p>
<p>`<i>ary</i>' specifies the pointer to the region into which the result UCS-2 codes are written. The size of the buffer should be sufficient.</p>
<p>`<i>np</i>' specifies the pointer to a variable into which the number of elements of the result array is assigned.</p> <p>The function `tcstrucstoutf' is used in order to convert a UCS-2 array into a UTF-8 string.</p>

<p><br/>
<b>int tcstrucstoutf(const uint16_t *</b><i>ary</i><b>, int </b><i>num</i><b>, char *</b><i>str</i><b>);</b></p><p>`<i>ary</i>' specifies the array of UCS-2 codes.</p>
<p>`<i>num</i>' specifies the number of the array.</p>
<p>`<i>str</i>' specifies the pointer to the region into which the result UTF-8 string is written. The size of the buffer should be sufficient.</p>
<p>The return value is the length of the result string.</p> <p>The function `tcstrsplit' is used in order to create a list object by splitting a string.</p>

<p><br/>
<b>TCLIST *tcstrsplit(const char *</b><i>str</i><b>, const char *</b><i>delims</i><b>);</b></p><p>`<i>str</i>' specifies the source string.</p>
<p>`<i>delims</i>' specifies a string containing delimiting characters.</p>
<p>The return value is a list object of the split elements.</p>
<p>If two delimiters are successive, it is assumed that an empty element is between the two. Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcstrjoin' is used in order to create a string by joining all elements of a list object.</p>

<p><br/>
<b>char *tcstrjoin(const TCLIST *</b><i>list</i><b>, char </b><i>delim</i><b>);</b></p><p>`<i>list</i>' specifies a list object.</p>
<p>`<i>delim</i>' specifies a delimiting character.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcatoi' is used in order to convert a string to an integer.</p>

<p><br/>
<b>int64_t tcatoi(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>The return value is the integer. If the string does not contain numeric expression, 0 is returned.</p>
<p>This function is equivalent to `atoll' except that it does not depend on the locale.</p> <p>The function `tcatoix' is used in order to convert a string with a metric prefix to an integer.</p>

<p><br/>
<b>int64_t tcatoix(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string, which can be trailed by a binary metric prefix. &quot;K&quot;, &quot;M&quot;, &quot;G&quot;, &quot;T&quot;, &quot;P&quot;, and &quot;E&quot; are supported. They are case-insensitive.</p>
<p>The return value is the integer. If the string does not contain numeric expression, 0 is returned. If the integer overflows the domain, `INT64_MAX' or `INT64_MIN' is returned according to the sign.</p> <p>The function `tcatof' is used in order to convert a string to a real number.</p>

<p><br/>
<b>double tcatof(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>The return value is the real number. If the string does not contain numeric expression, 0.0 is returned.</p>
<p>This function is equivalent to `atof' except that it does not depend on the locale.</p> <p>The function `tcregexmatch' is used in order to check whether a string matches a regular expression.</p>

<p><br/>
<b>bool tcregexmatch(const char *</b><i>str</i><b>, const char *</b><i>regex</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>regex</i>' specifies the regular expression string. If it begins with `*', the trailing substring is used as a case-insensitive regular expression.</p>
<p>The return value is true if matching is success, else, it is false.</p> <p>The function `tcregexreplace' is used in order to replace each substring matching a regular expression string.</p>

<p><br/>
<b>char *tcregexreplace(const char *</b><i>str</i><b>, const char *</b><i>regex</i><b>, const char *</b><i>alt</i><b>);</b></p><p>`<i>str</i>' specifies the target string.</p>
<p>`<i>regex</i>' specifies the regular expression string for substrings. If it begins with `*', the trailing substring is used as a case-insensitive regular expression.</p>
<p>`<i>alt</i>' specifies the alternative string with which each substrings is replaced. Each `&amp;' in the string is replaced with the matched substring. Each `´ in the string escapes the following character. Special escapes &quot;1&quot; through &quot;9&quot; referring to the corresponding matching sub-expressions in the regular expression string are supported.</p>
<p>The return value is a new converted string. Even if the regular expression is invalid, a copy of the original string is returned.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmd5hash' is used in order to get the MD5 hash value of a serial object.</p>

<p><br/>
<b>void tcmd5hash(const void *</b><i>ptr</i><b>, int </b><i>size</i><b>, char *</b><i>buf</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>buf</i>' specifies the pointer to the region into which the result string is written. The size of the buffer should be equal to or more than 48 bytes.</p> <p>The function `tcarccipher' is used in order to cipher or decipher a serial object with the Arcfour stream cipher.</p>

<p><br/>
<b>void tcarccipher(const void *</b><i>ptr</i><b>, int </b><i>size</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, void *</b><i>obuf</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the cipher key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the cipher key.</p>
<p>`<i>obuf</i>' specifies the pointer to the region into which the result data is written. The size of the buffer should be equal to or more than the input region.</p> <p>The function `tctime' is used in order to get the time of day in seconds.</p>

<p><br/>
<b>double tctime(void);</b></p><p>The return value is the time of day in seconds. The accuracy is in microseconds.</p> <p>The function `tccalendar' is used in order to get the Gregorian calendar of a time.</p>

<p><br/>
<b>void tccalendar(int64_t </b><i>t</i><b>, int </b><i>jl</i><b>, int *</b><i>yearp</i><b>, int *</b><i>monp</i><b>, int *</b><i>dayp</i><b>, int *</b><i>hourp</i><b>, int *</b><i>minp</i><b>, int *</b><i>secp</i><b>);</b></p><p>`<i>t</i>' specifies the source time in seconds from the epoch. If it is `INT64_MAX', the current time is specified.</p>
<p>`<i>jl</i>' specifies the jet lag of a location in seconds. If it is `INT_MAX', the local jet lag is specified.</p>
<p>`<i>yearp</i>' specifies the pointer to a variable to which the year is assigned. If it is `NULL', it is not used.</p>
<p>`<i>monp</i>' specifies the pointer to a variable to which the month is assigned. If it is `NULL', it is not used. 1 means January and 12 means December.</p>
<p>`<i>dayp</i>' specifies the pointer to a variable to which the day of the month is assigned. If it is `NULL', it is not used.</p>
<p>`<i>hourp</i>' specifies the pointer to a variable to which the hours is assigned. If it is `NULL', it is not used.</p>
<p>`<i>minp</i>' specifies the pointer to a variable to which the minutes is assigned. If it is `NULL', it is not used.</p>
<p>`<i>secp</i>' specifies the pointer to a variable to which the seconds is assigned. If it is `NULL', it is not used.</p> <p>The function `tcdatestrwww' is used in order to format a date as a string in W3CDTF.</p>

<p><br/>
<b>void tcdatestrwww(int64_t </b><i>t</i><b>, int </b><i>jl</i><b>, char *</b><i>buf</i><b>);</b></p><p>`<i>t</i>' specifies the source time in seconds from the epoch. If it is `INT64_MAX', the current time is specified.</p>
<p>`<i>jl</i>' specifies the jet lag of a location in seconds. If it is `INT_MAX', the local jet lag is specified.</p>
<p>`<i>buf</i>' specifies the pointer to the region into which the result string is written. The size of the buffer should be equal to or more than 48 bytes.</p>
<p>W3CDTF represents a date as &quot;YYYY-MM-DDThh:mm:ddTZD&quot;.</p> <p>The function `tcdatestrhttp' is used in order to format a date as a string in RFC 1123 format.</p>

<p><br/>
<b>void tcdatestrhttp(int64_t </b><i>t</i><b>, int </b><i>jl</i><b>, char *</b><i>buf</i><b>);</b></p><p>`<i>t</i>' specifies the source time in seconds from the epoch. If it is `INT64_MAX', the current time is specified.</p>
<p>`<i>jl</i>' specifies the jet lag of a location in seconds. If it is `INT_MAX', the local jet lag is specified.</p>
<p>`<i>buf</i>' specifies the pointer to the region into which the result string is written. The size of the buffer should be equal to or more than 48 bytes.</p>
<p>RFC 1123 format represents a date as &quot;Wdy, DD-Mon-YYYY hh:mm:dd TZD&quot;.</p> <p>The function `tcstrmktime' is used in order to get the time value of a date string.</p>

<p><br/>
<b>int64_t tcstrmktime(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the date string in decimal, hexadecimal, W3CDTF, or RFC 822 (1123). Decimal can be trailed by &quot;s&quot; for in seconds, &quot;m&quot; for in minutes, &quot;h&quot; for in hours, and &quot;d&quot; for in days.</p>
<p>The return value is the time value of the date or `INT64_MIN' if the format is invalid.</p> <p>The function `tcjetlag' is used in order to get the jet lag of the local time.</p>

<p><br/>
<b>int tcjetlag(void);</b></p><p>The return value is the jet lag of the local time in seconds.</p> <p>The function `tcdayofweek' is used in order to get the day of week of a date.</p>

<p><br/>
<b>int tcdayofweek(int </b><i>year</i><b>, int </b><i>mon</i><b>, int </b><i>day</i><b>);</b></p><p>`<i>year</i>' specifies the year of a date.</p>
<p>`<i>mon</i>' specifies the month of the date.</p>
<p>`<i>day</i>' specifies the day of the date.</p>
<p>The return value is the day of week of the date. 0 means Sunday and 6 means Saturday.</p>  <h2>API OF FILESYSTEM UTILITIES</h2>
<p>The function `tcrealpath' is used in order to get the canonicalized absolute path of a file.</p>

<p><br/>
<b>char *tcrealpath(const char *</b><i>path</i><b>);</b></p><p>`<i>path</i>' specifies the path of the file.</p>
<p>The return value is the canonicalized absolute path of a file, or `NULL' if the path is invalid.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcstatfile' is used in order to get the status information of a file.</p>

<p><br/>
<b>bool tcstatfile(const char *</b><i>path</i><b>, bool *</b><i>isdirp</i><b>, int64_t *</b><i>sizep</i><b>, int64_t *</b><i>mtimep</i><b>);</b></p><p>`<i>path</i>' specifies the path of the file.</p>
<p>`<i>isdirp</i>' specifies the pointer to a variable into which whether the file is a directory is assigned. If it is `NULL', it is ignored.</p>
<p>`<i>sizep</i>' specifies the pointer to a variable into which the size of the file is assigned. If it is `NULL', it is ignored.</p>
<p>`<i>ntimep</i>' specifies the pointer to a variable into which the size of the file is assigned. If it is `NULL', it is ignored.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcreadfile' is used in order to read whole data of a file.</p>

<p><br/>
<b>void *tcreadfile(const char *</b><i>path</i><b>, int </b><i>limit</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>path</i>' specifies the path of the file. If it is `NULL', the standard input is specified.</p>
<p>`<i>limit</i>' specifies the limiting size of reading data. If it is not more than 0, the limitation is not specified.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned. If it is `NULL', it is not used.</p>
<p>The return value is the pointer to the allocated region of the read data, or `NULL' if the file could not be opened.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when when is no longer in use.</p> <p>The function `tcreadfilelines' is used in order to read every line of a file.</p>

<p><br/>
<b>TCLIST *tcreadfilelines(const char *</b><i>path</i><b>);</b></p><p>`<i>path</i>' specifies the path of the file. If it is `NULL', the standard input is specified.</p>
<p>The return value is a list object of every lines if successful, else it is `NULL'.</p>
<p>Line separators are cut out. Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcwritefile' is used in order to write data into a file.</p>

<p><br/>
<b>bool tcwritefile(const char *</b><i>path</i><b>, const void *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>path</i>' specifies the path of the file. If it is `NULL', the standard output is specified.</p>
<p>`<i>ptr</i>' specifies the pointer to the data region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tccopyfile' is used in order to copy a file.</p>

<p><br/>
<b>bool tccopyfile(const char *</b><i>src</i><b>, const char *</b><i>dest</i><b>);</b></p><p>`<i>src</i>' specifies the path of the source file.</p>
<p>`<i>dest</i>' specifies the path of the destination file.</p>
<p>The return value is true if successful, else, it is false.</p>
<p>If the destination file exists, it is overwritten.</p> <p>The function `tcreaddir' is used in order to read names of files in a directory.</p>

<p><br/>
<b>TCLIST *tcreaddir(const char *</b><i>path</i><b>);</b></p><p>`<i>path</i>' specifies the path of the directory.</p>
<p>The return value is a list object of names if successful, else it is `NULL'.</p>
<p>Links to the directory itself and to the parent directory are ignored.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcglobpat' is used in order to expand a pattern into a list of matched paths.</p>

<p><br/>
<b>TCLIST *tcglobpat(const char *</b><i>pattern</i><b>);</b></p><p>`<i>pattern</i>' specifies the matching pattern.</p>
<p>The return value is a list object of matched paths. If no path is matched, an empty list is returned.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcremovelink' is used in order to remove a file or a directory and its sub ones recursively.</p>

<p><br/>
<b>bool tcremovelink(const char *</b><i>path</i><b>);</b></p><p>`<i>path</i>' specifies the path of the link.</p>
<p>If successful, the return value is true, else, it is false. False is returned when the link does not exist or the permission is denied.</p> <p>The function `tcwrite' is used in order to write data into a file.</p>

<p><br/>
<b>bool tcwrite(int </b><i>fd</i><b>, const void *</b><i>buf</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>fd</i>' specifies the file descriptor.</p>
<p>`<i>buf</i>' specifies the buffer to be written.</p>
<p>`<i>size</i>' specifies the size of the buffer.</p>
<p>The return value is true if successful, else, it is false.</p> <p>The function `tcread' is used in order to read data from a file.</p>

<p><br/>
<b>bool tcread(int </b><i>fd</i><b>, void *</b><i>buf</i><b>, size_t </b><i>size</i><b>);</b></p><p>`<i>fd</i>' specifies the file descriptor.</p>
<p>`<i>buf</i>' specifies the buffer to store into.</p>
<p>`<i>size</i>' specifies the size of the buffer.</p>
<p>The return value is true if successful, else, it is false.</p> <p>The function `tclock' is used in order to lock a file.</p>

<p><br/>
<b>bool tclock(int </b><i>fd</i><b>, bool </b><i>ex</i><b>, bool </b><i>nb</i><b>);</b></p><p>`<i>fd</i>' specifies the file descriptor.</p>
<p>`<i>ex</i>' specifies whether an exclusive lock or a shared lock is performed.</p>
<p>`<i>nb</i>' specifies whether to request with non-blocking.</p>
<p>The return value is true if successful, else, it is false.</p> <p>The function `tcunlock' is used in order to unlock a file.</p>

<p><br/>
<b>bool tcunlock(int </b><i>fd</i><b>);</b></p><p>`<i>fd</i>' specifies the file descriptor.</p>
<p>The return value is true if successful, else, it is false.</p> <p>The function `tcsystem' is used in order to execute a shell command.</p>

<p><br/>
<b>int tcsystem(const char **</b><i>args</i><b>, int </b><i>anum</i><b>);</b></p><p>`<i>args</i>' specifies an array of the command name and its arguments.</p>
<p>`<i>anum</i>' specifies the number of elements of the array.</p>
<p>The return value is the exit code of the command or `INT_MAX' on failure.</p>
<p>The command name and the arguments are quoted and meta characters are escaped.</p>  <h2>API OF ENCODING UTILITIES</h2>
<p>The function `tcurlencode' is used in order to encode a serial object with URL encoding.</p>

<p><br/>
<b>char *tcurlencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tcurldecode' is used in order to decode a string encoded with URL encoding.</p>

<p><br/>
<b>char *tcurldecode(const char *</b><i>str</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>str</i>' specifies the encoded string.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcurlbreak' is used in order to break up a URL into elements.</p>

<p><br/>
<b>TCMAP *tcurlbreak(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the URL string.</p>
<p>The return value is the map object whose keys are the name of elements. The key &quot;self&quot; indicates the URL itself. The key &quot;scheme&quot; indicates the scheme. The key &quot;host&quot; indicates the host of the server. The key &quot;port&quot; indicates the port number of the server. The key &quot;authority&quot; indicates the authority information. The key &quot;path&quot; indicates the path of the resource. The key &quot;file&quot; indicates the file name without the directory section. The key &quot;query&quot; indicates the query string. The key &quot;fragment&quot; indicates the fragment string.</p>
<p>Supported schema are HTTP, HTTPS, FTP, and FILE. Absolute URL and relative URL are supported. Because the object of the return value is created with the function `tcmapnew', it should be deleted with the function `tcmapdel' when it is no longer in use.</p> <p>The function `tcurlresolve' is used in order to resolve a relative URL with an absolute URL.</p>

<p><br/>
<b>char *tcurlresolve(const char *</b><i>base</i><b>, const char *</b><i>target</i><b>);</b></p><p>`<i>base</i>' specifies the absolute URL of the base location.</p>
<p>`<i>target</i>' specifies the URL to be resolved.</p>
<p>The return value is the resolved URL. If the target URL is relative, a new URL of relative location from the base location is returned. Else, a copy of the target URL is returned.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbaseencode' is used in order to encode a serial object with Base64 encoding.</p>

<p><br/>
<b>char *tcbaseencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tcbasedecode' is used in order to decode a string encoded with Base64 encoding.</p>

<p><br/>
<b>char *tcbasedecode(const char *</b><i>str</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>str</i>' specifies the encoded string.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcquoteencode' is used in order to encode a serial object with Quoted-printable encoding.</p>

<p><br/>
<b>char *tcquoteencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tcquotedecode' is used in order to decode a string encoded with Quoted-printable encoding.</p>

<p><br/>
<b>char *tcquotedecode(const char *</b><i>str</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>str</i>' specifies the encoded string.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmimeencode' is used in order to encode a string with MIME encoding.</p>

<p><br/>
<b>char *tcmimeencode(const char *</b><i>str</i><b>, const char *</b><i>encname</i><b>, bool </b><i>base</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>`<i>encname</i>' specifies the string of the name of the character encoding.</p>
<p>`<i>base</i>' specifies whether to use Base64 encoding. If it is false, Quoted-printable is used.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmimedecode' is used in order to decode a string encoded with MIME encoding.</p>

<p><br/>
<b>char *tcmimedecode(const char *</b><i>str</i><b>, char *</b><i>enp</i><b>);</b></p><p>`<i>str</i>' specifies the encoded string.</p>
<p>`<i>enp</i>' specifies the pointer to the region into which the name of encoding is written. If it is `NULL', it is not used. The size of the buffer should be equal to or more than 32 bytes.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmimebreak' is used in order to split a string of MIME into headers and the body.</p>

<p><br/>
<b>char *tcmimebreak(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, TCMAP *</b><i>headers</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region of MIME data.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>headers</i>' specifies a map object to store headers. If it is `NULL', it is not used. Each key of the map is an uncapitalized header name.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the body data.</p>
<p>If the content type is defined, the header map has the key &quot;TYPE&quot; specifying the type. If the character encoding is defined, the key &quot;CHARSET&quot; indicates the encoding name. If the boundary string of multipart is defined, the key &quot;BOUNDARY&quot; indicates the string. If the content disposition is defined, the key &quot;DISPOSITION&quot; indicates the direction. If the file name is defined, the key &quot;FILENAME&quot; indicates the name. If the attribute name is defined, the key &quot;NAME&quot; indicates the name. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcmimeparts' is used in order to split multipart data of MIME into its parts.</p>

<p><br/>
<b>TCLIST *tcmimeparts(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, const char *</b><i>boundary</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region of multipart data of MIME.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>boundary</i>' specifies the boundary string.</p>
<p>The return value is a list object. Each element of the list is the data of a part.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tchexencode' is used in order to encode a serial object with hexadecimal encoding.</p>

<p><br/>
<b>char *tchexencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the result string.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tchexdecode' is used in order to decode a string encoded with hexadecimal encoding.</p>

<p><br/>
<b>char *tchexdecode(const char *</b><i>str</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>str</i>' specifies the encoded string.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return</p>
<p>value is assigned.</p>
<p>The return value is the pointer to the region of the result.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcpackencode' is used in order to compress a serial object with Packbits encoding.</p>

<p><br/>
<b>char *tcpackencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcpackdecode' is used in order to decompress a serial object compressed with Packbits encoding.</p>

<p><br/>
<b>char *tcpackdecode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbsencode' is used in order to compress a serial object with TCBS encoding.</p>

<p><br/>
<b>char *tcbsencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbsdecode' is used in order to decompress a serial object compressed with TCBS encoding.</p>

<p><br/>
<b>char *tcbsdecode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcdeflate' is used in order to compress a serial object with Deflate encoding.</p>

<p><br/>
<b>char *tcdeflate(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcinflate' is used in order to decompress a serial object compressed with Deflate encoding.</p>

<p><br/>
<b>char *tcinflate(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcgzipencode' is used in order to compress a serial object with GZIP encoding.</p>

<p><br/>
<b>char *tcgzipencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcgzipdecode' is used in order to decompress a serial object compressed with GZIP encoding.</p>

<p><br/>
<b>char *tcgzipdecode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcgetcrc' is used in order to get the CRC32 checksum of a serial object.</p>

<p><br/>
<b>unsigned int tcgetcrc(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>The return value is the CRC32 checksum of the object.</p> <p>The function `tcbzipencode' is used in order to compress a serial object with BZIP2 encoding.</p>

<p><br/>
<b>char *tcbzipencode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbzipdecode' is used in order to decompress a serial object compressed with BZIP2 encoding.</p>

<p><br/>
<b>char *tcbzipdecode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the result object, else, it is `NULL'.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcberencode' is used in order to encode an array of nonnegative integers with BER encoding.</p>

<p><br/>
<b>char *tcberencode(const unsigned int *</b><i>ary</i><b>, int </b><i>anum</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>ary</i>' specifies the pointer to the array of nonnegative integers.</p>
<p>`<i>anum</i>' specifies the size of the array.</p>
<p>`<i>sp</i>' specifies the pointer to a variable into which the size of the region of the return value is assigned.</p>
<p>The return value is the pointer to the region of the result.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tcberdecode' is used in order to decode a serial object encoded with BER encoding.</p>

<p><br/>
<b>unsigned int *tcberdecode(const char *</b><i>ptr</i><b>, int </b><i>size</i><b>, int *</b><i>np</i><b>);</b></p><p>`<i>ptr</i>' specifies the pointer to the region.</p>
<p>`<i>size</i>' specifies the size of the region.</p>
<p>`<i>np</i>' specifies the pointer to a variable into which the number of elements of the return value is assigned.</p>
<p>The return value is the pointer to the array of the result.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call if when is no longer in use.</p> <p>The function `tcxmlescape' is used in order to escape meta characters in a string with the entity references of XML.</p>

<p><br/>
<b>char *tcxmlescape(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>The return value is the pointer to the escaped string.</p>
<p>This function escapes only `&amp;', `&lt;', `&gt;', and `&quot;'. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcxmlunescape' is used in order to unescape entity references in a string of XML.</p>

<p><br/>
<b>char *tcxmlunescape(const char *</b><i>str</i><b>);</b></p><p>`<i>str</i>' specifies the string.</p>
<p>The return value is the unescaped string.</p>
<p>This function restores only `&amp;amp;', `&amp;lt;', `&amp;gt;', and `&amp;quot;'. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcutest/">tcutest</a></b>(1), <b><a href="/docs/linux/man/1-tcucodec/">tcucodec</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
