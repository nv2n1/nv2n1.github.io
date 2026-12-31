---
title: "tcbdb(3)"
name: "tcbdb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcbdb/"
description: "tcbdb – the B+ tree database API"
---

<p>tcbdb – the B+ tree database API</p>
 <h2>DESCRIPTION</h2>
<p>B+ tree database is a file containing a B+ tree and is handled with the B+ tree database API.</p>
<p>To use the B+ tree database API, include `<b>tcutil.h</b>', `<b>tcbdb.h</b>', and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;tcbdb.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;time.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCBDB</b>' are used to handle B+ tree databases. A B+ tree database object is created with the function `<b>tcbdbnew</b>' and is deleted with the function `<b>tcbdbdel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
<p>Before operations to store or retrieve records, it is necessary to open a database file and connect the B+ tree database object to it. The function `<b>tcbdbopen</b>' is used to open a database file and the function `<b>tcbdbclose</b>' is used to close the database file. To avoid data missing or corruption, it is important to close every database file when it is no longer in use. It is forbidden for multiple database objects in a process to open the same database at the same time.</p>
 <h2>API</h2>
<p>The function `tcbdberrmsg' is used in order to get the message string corresponding to an error code.</p>

<p><br/>
<b>const char *tcbdberrmsg(int </b><i>ecode</i><b>);</b></p><p>`<i>ecode</i>' specifies the error code.</p>
<p>The return value is the message string of the error code.</p> <p>The function `tcbdbnew' is used in order to create a B+ tree database object.</p>

<p><br/>
<b>TCBDB *tcbdbnew(void);</b></p><p>The return value is the new B+ tree database object.</p> <p>The function `tcbdbdel' is used in order to delete a B+ tree database object.</p>

<p><br/>
<b>void tcbdbdel(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>If the database is not closed, it is closed implicitly. Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tcbdbecode' is used in order to get the last happened error code of a B+ tree database object.</p>

<p><br/>
<b>int tcbdbecode(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>The return value is the last happened error code.</p>
<p>The following error codes are defined: `TCESUCCESS' for success, `TCETHREAD' for threading error, `TCEINVALID' for invalid operation, `TCENOFILE' for file not found, `TCENOPERM' for no permission, `TCEMETA' for invalid meta data, `TCERHEAD' for invalid record header, `TCEOPEN' for open error, `TCECLOSE' for close error, `TCETRUNC' for trunc error, `TCESYNC' for sync error, `TCESTAT' for stat error, `TCESEEK' for seek error, `TCEREAD' for read error, `TCEWRITE' for write error, `TCEMMAP' for mmap error, `TCELOCK' for lock error, `TCEUNLINK' for unlink error, `TCERENAME' for rename error, `TCEMKDIR' for mkdir error, `TCERMDIR' for rmdir error, `TCEKEEP' for existing record, `TCENOREC' for no record found, and `TCEMISC' for miscellaneous error.</p> <p>The function `tcbdbsetmutex' is used in order to set mutual exclusion control of a B+ tree database object for threading.</p>

<p><br/>
<b>bool tcbdbsetmutex(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mutual exclusion control of the database should be set before the database is opened.</p> <p>The function `tcbdbsetcmpfunc' is used in order to set the custom comparison function of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbsetcmpfunc(TCBDB *</b><i>bdb</i><b>, TCCMP </b><i>cmp</i><b>, void *</b><i>cmpop</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>cmp</i>' specifies the pointer to the custom comparison function. It receives five parameters. The first parameter is the pointer to the region of one key. The second parameter is the size of the region of one key. The third parameter is the pointer to the region of the other key. The fourth parameter is the size of the region of the other key. The fifth parameter is the pointer to the optional opaque object. It returns positive if the former is big, negative if the latter is big, 0 if both are equivalent.</p>
<p>`<i>cmpop</i>' specifies an arbitrary pointer to be given as a parameter of the comparison function. If it is not needed, `NULL' can be specified.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The default comparison function compares keys of two records by lexical order. The functions `tccmplexical' (default), `tccmpdecimal', `tccmpint32', and `tccmpint64' are built-in. Note that the comparison function should be set before the database is opened. Moreover, user-defined comparison functions should be set every time the database is being opened.</p> <p>The function `tcbdbtune' is used in order to set the tuning parameters of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbtune(TCBDB *</b><i>bdb</i><b>, int32_t </b><i>lmemb</i><b>, int32_t </b><i>nmemb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>lmemb</i>' specifies the number of members in each leaf page. If it is not more than 0, the default value is specified. The default value is 128.</p>
<p>`<i>nmemb</i>' specifies the number of members in each non-leaf page. If it is not more than 0, the default value is specified. The default value is 256.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is 16381. Suggested size of the bucket array is about from 1 to 4 times of the number of all pages to be stored.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the default value is specified. The default value is 8 standing for 2^8=256.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the default value is specified. The default value is 10 standing for 2^10=1024.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `BDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `BDBTDEFLATE' specifies that each page is compressed with Deflate encoding, `BDBTBZIP' specifies that each page is compressed with BZIP2 encoding, `BDBTTCBS' specifies that each page is compressed with TCBS encoding.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the tuning parameters should be set before the database is opened.</p> <p>The function `tcbdbsetcache' is used in order to set the caching parameters of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbsetcache(TCBDB *</b><i>bdb</i><b>, int32_t </b><i>lcnum</i><b>, int32_t </b><i>ncnum</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>lcnum</i>' specifies the maximum number of leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 1024.</p>
<p>`<i>ncnum</i>' specifies the maximum number of non-leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 512.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the caching parameters should be set before the database is opened.</p> <p>The function `tcbdbsetxmsiz' is used in order to set the size of the extra mapped memory of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbsetxmsiz(TCBDB *</b><i>bdb</i><b>, int64_t </b><i>xmsiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>xmsiz</i>' specifies the size of the extra mapped memory. If it is not more than 0, the extra mapped memory is disabled. It is disabled by default.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mapping parameters should be set before the database is opened.</p> <p>The function `tcbdbsetdfunit' is used in order to set the unit step number of auto defragmentation of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbsetdfunit(TCBDB *</b><i>bdb</i><b>, int32_t </b><i>dfunit</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>dfunit</i>' specifie the unit step number. If it is not more than 0, the auto defragmentation is disabled. It is disabled by default.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the defragmentation parameter should be set before the database is opened.</p> <p>The function `tcbdbopen' is used in order to open a database file and connect a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbopen(TCBDB *</b><i>bdb</i><b>, const char *</b><i>path</i><b>, int </b><i>omode</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object which is not opened.</p>
<p>`<i>path</i>' specifies the path of the database file.</p>
<p>`<i>omode</i>' specifies the connection mode: `BDBOWRITER' as a writer, `BDBOREADER' as a reader. If the mode is `BDBOWRITER', the following may be added by bitwise-or: `BDBOCREAT', which means it creates a new database if not exist, `BDBOTRUNC', which means it creates a new database regardless if one exists, `BDBOTSYNC', which means every transaction synchronizes updated contents with the device. Both of `BDBOREADER' and `BDBOWRITER' can be added to by bitwise-or: `BDBONOLCK', which means it opens the database file without file locking, or `BDBOLCKNB', which means locking is performed without blocking.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcbdbclose' is used in order to close a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbclose(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update of a database is assured to be written when the database is closed. If a writer opens a database but does not close it appropriately, the database will be broken.</p> <p>The function `tcbdbput' is used in order to store a record into a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbput(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcbdbput2' is used in order to store a string record into a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbput2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcbdbputkeep' is used in order to store a new record into a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbputkeep(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcbdbputkeep2' is used in order to store a new string record into a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbputkeep2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcbdbputcat' is used in order to concatenate a value at the end of the existing record in a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbputcat(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcbdbputcat2' is used in order to concatenate a string value at the end of the existing record in a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbputcat2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcbdbputdup' is used in order to store a record into a B+ tree database object with allowing duplication of keys.</p>

<p><br/>
<b>bool tcbdbputdup(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, the new record is placed after the existing one.</p> <p>The function `tcbdbputdup2' is used in order to store a string record into a B+ tree database object with allowing duplication of keys.</p>

<p><br/>
<b>bool tcbdbputdup2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, the new record is placed after the existing one.</p> <p>The function `tcbdbputdup3' is used in order to store records into a B+ tree database object with allowing duplication of keys.</p>

<p><br/>
<b>bool tcbdbputdup3(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const TCLIST *</b><i>vals</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the common key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the common key.</p>
<p>`<i>vals</i>' specifies a list object containing values.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, the new records are placed after the existing one.</p> <p>The function `tcbdbout' is used in order to remove a record of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbout(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If the key of duplicated records is specified, the first one is selected.</p> <p>The function `tcbdbout2' is used in order to remove a string record of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbout2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If the key of duplicated records is specified, the first one is selected.</p> <p>The function `tcbdbout3' is used in order to remove records of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbout3(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If the key of duplicated records is specified, all of them are removed.</p> <p>The function `tcbdbget' is used in order to retrieve a record in a B+ tree database object.</p>

<p><br/>
<b>void *tcbdbget(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>If the key of duplicated records is specified, the first one is selected. Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbget2' is used in order to retrieve a string record in a B+ tree database object.</p>

<p><br/>
<b>char *tcbdbget2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>If the key of duplicated records is specified, the first one is selected. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbget3' is used in order to retrieve a record in a B+ tree database object as a volatile buffer.</p>

<p><br/>
<b>const void *tcbdbget3(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>If the key of duplicated records is specified, the first one is selected. Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is volatile and it may be spoiled by another operation of the database, the data should be copied into another involatile buffer immediately.</p> <p>The function `tcbdbget4' is used in order to retrieve records in a B+ tree database object.</p>

<p><br/>
<b>TCLIST *tcbdbget4(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is a list object of the values of the corresponding records. `NULL' is returned if no record corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcbdbvnum' is used in order to get the number of records corresponding a key in a B+ tree database object.</p>

<p><br/>
<b>int tcbdbvnum(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the number of the corresponding records, else, it is 0.</p> <p>The function `tcbdbvnum2' is used in order to get the number of records corresponding a string key in a B+ tree database object.</p>

<p><br/>
<b>int tcbdbvnum2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the number of the corresponding records, else, it is 0.</p> <p>The function `tcbdbvsiz' is used in order to get the size of the value of a record in a B+ tree database object.</p>

<p><br/>
<b>int tcbdbvsiz(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p>
<p>If the key of duplicated records is specified, the first one is selected.</p> <p>The function `tcbdbvsiz2' is used in order to get the size of the value of a string record in a B+ tree database object.</p>

<p><br/>
<b>int tcbdbvsiz2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p>
<p>If the key of duplicated records is specified, the first one is selected.</p> <p>The function `tcbdbrange' is used in order to get keys of ranged records in a B+ tree database object.</p>

<p><br/>
<b>TCLIST *tcbdbrange(TCBDB *</b><i>bdb</i><b>, const void *</b><i>bkbuf</i><b>, int </b><i>bksiz</i><b>, bool </b><i>binc</i><b>, const void *</b><i>ekbuf</i><b>, int </b><i>eksiz</i><b>, bool </b><i>einc</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>bkbuf</i>' specifies the pointer to the region of the key of the beginning border. If it is `NULL', the first record is specified.</p>
<p>`<i>bksiz</i>' specifies the size of the region of the beginning key.</p>
<p>`<i>binc</i>' specifies whether the beginning border is inclusive or not.</p>
<p>`<i>ekbuf</i>' specifies the pointer to the region of the key of the ending border. If it is `NULL', the last record is specified.</p>
<p>`<i>eksiz</i>' specifies the size of the region of the ending key.</p>
<p>`<i>einc</i>' specifies whether the ending border is inclusive or not.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the keys of the corresponding records. This function does never fail. It returns an empty list even if no record corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcbdbrange2' is used in order to get string keys of ranged records in a B+ tree database object.</p>

<p><br/>
<b>TCLIST *tcbdbrange2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>bkstr</i><b>, bool </b><i>binc</i><b>, const char *</b><i>ekstr</i><b>, bool </b><i>einc</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>bkstr</i>' specifies the string of the key of the beginning border. If it is `NULL', the first record is specified.</p>
<p>`<i>binc</i>' specifies whether the beginning border is inclusive or not.</p>
<p>`<i>ekstr</i>' specifies the string of the key of the ending border. If it is `NULL', the last record is specified.</p>
<p>`<i>einc</i>' specifies whether the ending border is inclusive or not.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the keys of the corresponding records. This function does never fail. It returns an empty list even if no record corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcbdbfwmkeys' is used in order to get forward matching keys in a B+ tree database object.</p>

<p><br/>
<b>TCLIST *tcbdbfwmkeys(TCBDB *</b><i>bdb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcbdbfwmkeys2' is used in order to get forward matching string keys in a B+ tree database object.</p>

<p><br/>
<b>TCLIST *tcbdbfwmkeys2(TCBDB *</b><i>bdb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tcbdbaddint' is used in order to add an integer to a record in a B+ tree database object.</p>

<p><br/>
<b>int tcbdbaddint(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is `INT_MIN'.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcbdbadddouble' is used in order to add a real number to a record in a B+ tree database object.</p>

<p><br/>
<b>double tcbdbadddouble(TCBDB *</b><i>bdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is Not-a-Number.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcbdbsync' is used in order to synchronize updated contents of a B+ tree database object with the file and the device.</p>

<p><br/>
<b>bool tcbdbsync(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful when another process connects to the same database file.</p> <p>The function `tcbdboptimize' is used in order to optimize the file of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdboptimize(TCBDB *</b><i>bdb</i><b>, int32_t </b><i>lmemb</i><b>, int32_t </b><i>nmemb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>`<i>lmemb</i>' specifies the number of members in each leaf page. If it is not more than 0, the current setting is not changed.</p>
<p>`<i>nmemb</i>' specifies the number of members in each non-leaf page. If it is not more than 0, the current setting is not changed.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is two times of the number of pages.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `BDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `BDBTDEFLATE' specifies that each record is compressed with Deflate encoding, `BDBTBZIP' specifies that each page is compressed with BZIP2 encoding, `BDBTTCBS' specifies that each page is compressed with TCBS encoding. If it is `UINT8_MAX', the current setting is not changed.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful to reduce the size of the database file with data fragmentation by successive updating.</p> <p>The function `tcbdbvanish' is used in order to remove all records of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbvanish(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcbdbcopy' is used in order to copy the database file of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbcopy(TCBDB *</b><i>bdb</i><b>, const char *</b><i>path</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>`<i>path</i>' specifies the path of the destination file. If it begins with `@', the trailing substring is executed as a command line.</p>
<p>If successful, the return value is true, else, it is false. False is returned if the executed command returns non-zero code.</p>
<p>The database file is assured to be kept synchronized and not modified while the copying or executing operation is in progress. So, this function is useful to create a backup file of the database file.</p> <p>The function `tcbdbtranbegin' is used in order to begin the transaction of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbtranbegin(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The database is locked by the thread while the transaction so that only one transaction can be activated with a database object at the same time. Thus, the serializable isolation level is assumed if every database operation is performed in the transaction. Because all pages are cached on memory while the transaction, the amount of referred records is limited by the memory capacity. If the database is closed during transaction, the transaction is aborted implicitly.</p> <p>The function `tcbdbtrancommit' is used in order to commit the transaction of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbtrancommit(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is fixed when it is committed successfully.</p> <p>The function `tcbdbtranabort' is used in order to abort the transaction of a B+ tree database object.</p>

<p><br/>
<b>bool tcbdbtranabort(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is discarded when it is aborted. The state of the database is rollbacked to before transaction.</p> <p>The function `tcbdbpath' is used in order to get the file path of a B+ tree database object.</p>

<p><br/>
<b>const char *tcbdbpath(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>The return value is the path of the database file or `NULL' if the object does not connect to any database file.</p> <p>The function `tcbdbrnum' is used in order to get the number of records of a B+ tree database object.</p>

<p><br/>
<b>uint64_t tcbdbrnum(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>The return value is the number of records or 0 if the object does not connect to any database file.</p> <p>The function `tcbdbfsiz' is used in order to get the size of the database file of a B+ tree database object.</p>

<p><br/>
<b>uint64_t tcbdbfsiz(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>The return value is the size of the database file or 0 if the object does not connect to any database file.</p> <p>The function `tcbdbcurnew' is used in order to create a cursor object.</p>

<p><br/>
<b>BDBCUR *tcbdbcurnew(TCBDB *</b><i>bdb</i><b>);</b></p><p>`<i>bdb</i>' specifies the B+ tree database object.</p>
<p>The return value is the new cursor object.</p>
<p>Note that the cursor is available only after initialization with the `tcbdbcurfirst' or the `tcbdbcurjump' functions and so on. Moreover, the position of the cursor will be indefinite when the database is updated after the initialization of the cursor.</p> <p>The function `tcbdbcurdel' is used in order to delete a cursor object.</p>

<p><br/>
<b>void tcbdbcurdel(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p> <p>The function `tcbdbcurfirst' is used in order to move a cursor object to the first record.</p>

<p><br/>
<b>bool tcbdbcurfirst(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no record in the database.</p> <p>The function `tcbdbcurlast' is used in order to move a cursor object to the last record.</p>

<p><br/>
<b>bool tcbdbcurlast(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no record in the database.</p> <p>The function `tcbdbcurjump' is used in order to move a cursor object to the front of records corresponding a key.</p>

<p><br/>
<b>bool tcbdbcurjump(BDBCUR *</b><i>cur</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no record corresponding the condition.</p>
<p>The cursor is set to the first record corresponding the key or the next substitute if completely matching record does not exist.</p> <p>The function `tcbdbcurjump2' is used in order to move a cursor object to the front of records corresponding a key string.</p>

<p><br/>
<b>bool tcbdbcurjump2(BDBCUR *</b><i>cur</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no record corresponding the condition.</p>
<p>The cursor is set to the first record corresponding the key or the next substitute if completely matching record does not exist.</p> <p>The function `tcbdbcurprev' is used in order to move a cursor object to the previous record.</p>

<p><br/>
<b>bool tcbdbcurprev(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no previous record.</p> <p>The function `tcbdbcurnext' is used in order to move a cursor object to the next record.</p>

<p><br/>
<b>bool tcbdbcurnext(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is true, else, it is false. False is returned if there is no next record.</p> <p>The function `tcbdbcurput' is used in order to insert a record around a cursor object.</p>

<p><br/>
<b>bool tcbdbcurput(BDBCUR *</b><i>cur</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>, int </b><i>cpmode</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object of writer connection.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>`<i>cpmode</i>' specifies detail adjustment: `BDBCPCURRENT', which means that the value of the current record is overwritten, `BDBCPBEFORE', which means that the new record is inserted before the current record, `BDBCPAFTER', which means that the new record is inserted after the current record.</p>
<p>If successful, the return value is true, else, it is false. False is returned when the cursor is at invalid position.</p>
<p>After insertion, the cursor is moved to the inserted record.</p> <p>The function `tcbdbcurput2' is used in order to insert a string record around a cursor object.</p>

<p><br/>
<b>bool tcbdbcurput2(BDBCUR *</b><i>cur</i><b>, const char *</b><i>vstr</i><b>, int </b><i>cpmode</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object of writer connection.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>`<i>cpmode</i>' specifies detail adjustment: `BDBCPCURRENT', which means that the value of the current record is overwritten, `BDBCPBEFORE', which means that the new record is inserted before the current record, `BDBCPAFTER', which means that the new record is inserted after the current record.</p>
<p>If successful, the return value is true, else, it is false. False is returned when the cursor is at invalid position.</p>
<p>After insertion, the cursor is moved to the inserted record.</p> <p>The function `tcbdbcurout' is used in order to remove the record where a cursor object is.</p>

<p><br/>
<b>bool tcbdbcurout(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object of writer connection.</p>
<p>If successful, the return value is true, else, it is false. False is returned when the cursor is at invalid position.</p>
<p>After deletion, the cursor is moved to the next record if possible.</p> <p>The function `tcbdbcurkey' is used in order to get the key of the record where the cursor object is.</p>

<p><br/>
<b>char *tcbdbcurkey(BDBCUR *</b><i>cur</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the key, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbcurkey2' is used in order to get the key string of the record where the cursor object is.</p>

<p><br/>
<b>char *tcbdbcurkey2(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is the string of the key, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbcurkey3' is used in order to get the key of the record where the cursor object is, as a volatile buffer.</p>

<p><br/>
<b>const char *tcbdbcurkey3(BDBCUR *</b><i>cur</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the key, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is volatile and it may be spoiled by another operation of the database, the data should be copied into another involatile buffer immediately.</p> <p>The function `tcbdbcurval' is used in order to get the value of the record where the cursor object is.</p>

<p><br/>
<b>char *tcbdbcurval(BDBCUR *</b><i>cur</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbcurval2' is used in order to get the value string of the record where the cursor object is.</p>

<p><br/>
<b>char *tcbdbcurval2(BDBCUR *</b><i>cur</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>If successful, the return value is the string of the value, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcbdbcurval3' is used in order to get the value of the record where the cursor object is, as a volatile buffer.</p>

<p><br/>
<b>const char *tcbdbcurval3(BDBCUR *</b><i>cur</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value, else, it is `NULL'. `NULL' is returned when the cursor is at invalid position.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is volatile and it may be spoiled by another operation of the database, the data should be copied into another involatile buffer immediately.</p> <p>The function `tcbdbcurrec' is used in order to get the key and the value of the record where the cursor object is.</p>

<p><br/>
<b>bool tcbdbcurrec(BDBCUR *</b><i>cur</i><b>, TCXSTR *</b><i>kxstr</i><b>, TCXSTR *</b><i>vxstr</i><b>);</b></p><p>`<i>cur</i>' specifies the cursor object.</p>
<p>`<i>kxstr</i>' specifies the object into which the key is wrote down.</p>
<p>`<i>vxstr</i>' specifies the object into which the value is wrote down.</p>
<p>If successful, the return value is true, else, it is false. False is returned when the cursor is at invalid position.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcbtest/">tcbtest</a></b>(1), <b><a href="/docs/linux/man/1-tcbmttest/">tcbmttest</a></b>(1), <b><a href="/docs/linux/man/1-tcbmgr/">tcbmgr</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
