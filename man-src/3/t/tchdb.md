---
title: "tchdb(3)"
name: "tchdb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tchdb/"
description: "tchdb – the hash database API"
---

<p>tchdb – the hash database API</p>
 <h2>DESCRIPTION</h2>
<p>Hash database is a file containing a hash table and is handled with the hash database API.</p>
<p>To use the hash database API, include `<b>tcutil.h</b>', `<b>tchdb.h</b>', and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;tchdb.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;time.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCHDB</b>' are used to handle hash databases. A hash database object is created with the function `<b>tchdbnew</b>' and is deleted with the function `<b>tchdbdel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
<p>Before operations to store or retrieve records, it is necessary to open a database file and connect the hash database object to it. The function `<b>tchdbopen</b>' is used to open a database file and the function `<b>tchdbclose</b>' is used to close the database file. To avoid data missing or corruption, it is important to close every database file when it is no longer in use. It is forbidden for multiple database objects in a process to open the same database at the same time.</p>
 <h2>API</h2>
<p>The function `tchdberrmsg' is used in order to get the message string corresponding to an error code.</p>

<p><br/>
<b>const char *tchdberrmsg(int </b><i>ecode</i><b>);</b></p><p>`<i>ecode</i>' specifies the error code.</p>
<p>The return value is the message string of the error code.</p> <p>The function `tchdbnew' is used in order to create a hash database object.</p>

<p><br/>
<b>TCHDB *tchdbnew(void);</b></p><p>The return value is the new hash database object.</p> <p>The function `tchdbdel' is used in order to delete a hash database object.</p>

<p><br/>
<b>void tchdbdel(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>If the database is not closed, it is closed implicitly. Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tchdbecode' is used in order to get the last happened error code of a hash database object.</p>

<p><br/>
<b>int tchdbecode(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>The return value is the last happened error code.</p>
<p>The following error codes are defined: `TCESUCCESS' for success, `TCETHREAD' for threading error, `TCEINVALID' for invalid operation, `TCENOFILE' for file not found, `TCENOPERM' for no permission, `TCEMETA' for invalid meta data, `TCERHEAD' for invalid record header, `TCEOPEN' for open error, `TCECLOSE' for close error, `TCETRUNC' for trunc error, `TCESYNC' for sync error, `TCESTAT' for stat error, `TCESEEK' for seek error, `TCEREAD' for read error, `TCEWRITE' for write error, `TCEMMAP' for mmap error, `TCELOCK' for lock error, `TCEUNLINK' for unlink error, `TCERENAME' for rename error, `TCEMKDIR' for mkdir error, `TCERMDIR' for rmdir error, `TCEKEEP' for existing record, `TCENOREC' for no record found, and `TCEMISC' for miscellaneous error.</p> <p>The function `tchdbsetmutex' is used in order to set mutual exclusion control of a hash database object for threading.</p>

<p><br/>
<b>bool tchdbsetmutex(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mutual exclusion control of the database should be set before the database is opened.</p> <p>The function `tchdbtune' is used in order to set the tuning parameters of a hash database object.</p>

<p><br/>
<b>bool tchdbtune(TCHDB *</b><i>hdb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is 16381. Suggested size of the bucket array is about from 0.5 to 4 times of the number of all records to be stored.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the default value is specified. The default value is 4 standing for 2^4=16.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the default value is specified. The default value is 10 standing for 2^10=1024.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `HDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `HDBTDEFLATE' specifies that each record is compressed with Deflate encoding, `HDBTBZIP' specifies that each record is compressed with BZIP2 encoding, `HDBTTCBS' specifies that each record is compressed with TCBS encoding.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the tuning parameters should be set before the database is opened.</p> <p>The function `tchdbsetcache' is used in order to set the caching parameters of a hash database object.</p>

<p><br/>
<b>bool tchdbsetcache(TCHDB *</b><i>hdb</i><b>, int32_t </b><i>rcnum</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>`<i>rcnum</i>' specifies the maximum number of records to be cached. If it is not more than 0, the record cache is disabled. It is disabled by default.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the caching parameters should be set before the database is opened.</p> <p>The function `tchdbsetxmsiz' is used in order to set the size of the extra mapped memory of a hash database object.</p>

<p><br/>
<b>bool tchdbsetxmsiz(TCHDB *</b><i>hdb</i><b>, int64_t </b><i>xmsiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>`<i>xmsiz</i>' specifies the size of the extra mapped memory. If it is not more than 0, the extra mapped memory is disabled. The default size is 67108864.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mapping parameters should be set before the database is opened.</p> <p>The function `tchdbsetdfunit' is used in order to set the unit step number of auto defragmentation of a hash database object.</p>

<p><br/>
<b>bool tchdbsetdfunit(TCHDB *</b><i>hdb</i><b>, int32_t </b><i>dfunit</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>`<i>dfunit</i>' specifie the unit step number. If it is not more than 0, the auto defragmentation is disabled. It is disabled by default.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the defragmentation parameters should be set before the database is opened.</p> <p>The function `tchdbopen' is used in order to open a database file and connect a hash database object.</p>

<p><br/>
<b>bool tchdbopen(TCHDB *</b><i>hdb</i><b>, const char *</b><i>path</i><b>, int </b><i>omode</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object which is not opened.</p>
<p>`<i>path</i>' specifies the path of the database file.</p>
<p>`<i>omode</i>' specifies the connection mode: `HDBOWRITER' as a writer, `HDBOREADER' as a reader. If the mode is `HDBOWRITER', the following may be added by bitwise-or: `HDBOCREAT', which means it creates a new database if not exist, `HDBOTRUNC', which means it creates a new database regardless if one exists, `HDBOTSYNC', which means every transaction synchronizes updated contents with the device. Both of `HDBOREADER' and `HDBOWRITER' can be added to by bitwise-or: `HDBONOLCK', which means it opens the database file without file locking, or `HDBOLCKNB', which means locking is performed without blocking.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tchdbclose' is used in order to close a hash database object.</p>

<p><br/>
<b>bool tchdbclose(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update of a database is assured to be written when the database is closed. If a writer opens a database but does not close it appropriately, the database will be broken.</p> <p>The function `tchdbput' is used in order to store a record into a hash database object.</p>

<p><br/>
<b>bool tchdbput(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tchdbput2' is used in order to store a string record into a hash database object.</p>

<p><br/>
<b>bool tchdbput2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tchdbputkeep' is used in order to store a new record into a hash database object.</p>

<p><br/>
<b>bool tchdbputkeep(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tchdbputkeep2' is used in order to store a new string record into a hash database object.</p>

<p><br/>
<b>bool tchdbputkeep2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tchdbputcat' is used in order to concatenate a value at the end of the existing record in a hash database object.</p>

<p><br/>
<b>bool tchdbputcat(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tchdbputcat2' is used in order to concatenate a string value at the end of the existing record in a hash database object.</p>

<p><br/>
<b>bool tchdbputcat2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tchdbputasync' is used in order to store a record into a hash database object in asynchronous fashion.</p>

<p><br/>
<b>bool tchdbputasync(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten. Records passed to this function are accumulated into the inner buffer and wrote into the file at a blast.</p> <p>The function `tchdbputasync2' is used in order to store a string record into a hash database object in asynchronous fashion.</p>

<p><br/>
<b>bool tchdbputasync2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten. Records passed to this function are accumulated into the inner buffer and wrote into the file at a blast.</p> <p>The function `tchdbout' is used in order to remove a record of a hash database object.</p>

<p><br/>
<b>bool tchdbout(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tchdbout2' is used in order to remove a string record of a hash database object.</p>

<p><br/>
<b>bool tchdbout2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tchdbget' is used in order to retrieve a record in a hash database object.</p>

<p><br/>
<b>void *tchdbget(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tchdbget2' is used in order to retrieve a string record in a hash database object.</p>

<p><br/>
<b>char *tchdbget2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tchdbget3' is used in order to retrieve a record in a hash database object and write the value into a buffer.</p>

<p><br/>
<b>int tchdbget3(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, void *</b><i>vbuf</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the buffer into which the value of the corresponding record is written.</p>
<p>`<i>max</i>' specifies the size of the buffer.</p>
<p>If successful, the return value is the size of the written data, else, it is -1. -1 is returned if no record corresponds to the specified key.</p>
<p>Note that an additional zero code is not appended at the end of the region of the writing buffer.</p> <p>The function `tchdbvsiz' is used in order to get the size of the value of a record in a hash database object.</p>

<p><br/>
<b>int tchdbvsiz(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tchdbvsiz2' is used in order to get the size of the value of a string record in a hash database object.</p>

<p><br/>
<b>int tchdbvsiz2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tchdbiterinit' is used in order to initialize the iterator of a hash database object.</p>

<p><br/>
<b>bool tchdbiterinit(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The iterator is used in order to access the key of every record stored in a database.</p> <p>The function `tchdbiternext' is used in order to get the next key of the iterator of a hash database object.</p>

<p><br/>
<b>void *tchdbiternext(TCHDB *</b><i>hdb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tchdbiternext2' is used in order to get the next key string of the iterator of a hash database object.</p>

<p><br/>
<b>char *tchdbiternext2(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>If successful, the return value is the string of the next key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tchdbiternext3' is used in order to get the next extensible objects of the iterator of a hash database object.</p>

<p><br/>
<b>bool tchdbiternext3(TCHDB *</b><i>hdb</i><b>, TCXSTR *</b><i>kxstr</i><b>, TCXSTR *</b><i>vxstr</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>kxstr</i>' specifies the object into which the next key is wrote down.</p>
<p>`<i>vxstr</i>' specifies the object into which the next value is wrote down.</p>
<p>If successful, the return value is true, else, it is false. False is returned when no record is to be get out of the iterator.</p> <p>The function `tchdbfwmkeys' is used in order to get forward matching keys in a hash database object.</p>

<p><br/>
<b>TCLIST *tchdbfwmkeys(TCHDB *</b><i>hdb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tchdbfwmkeys2' is used in order to get forward matching string keys in a hash database object.</p>

<p><br/>
<b>TCLIST *tchdbfwmkeys2(TCHDB *</b><i>hdb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tchdbaddint' is used in order to add an integer to a record in a hash database object.</p>

<p><br/>
<b>int tchdbaddint(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is `INT_MIN'.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tchdbdbadddouble' is used in order to add a real number to a record in a hash database object.</p>

<p><br/>
<b>double tchdbadddouble(TCHDB *</b><i>hdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is Not-a-Number.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tchdbsync' is used in order to synchronize updated contents of a hash database object with the file and the device.</p>

<p><br/>
<b>bool tchdbsync(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful when another process connects to the same database file.</p> <p>The function `tchdboptimize' is used in order to optimize the file of a hash database object.</p>

<p><br/>
<b>bool tchdboptimize(TCHDB *</b><i>hdb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is two times of the number of records.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `HDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `HDBTDEFLATE' specifies that each record is compressed with Deflate encoding, `HDBTBZIP' specifies that each record is compressed with BZIP2 encoding, `HDBTTCBS' specifies that each record is compressed with TCBS encoding. If it is `UINT8_MAX', the current setting is not changed.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful to reduce the size of the database file with data fragmentation by successive updating.</p> <p>The function `tchdbvanish' is used in order to remove all records of a hash database object.</p>

<p><br/>
<b>bool tchdbvanish(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tchdbcopy' is used in order to copy the database file of a hash database object.</p>

<p><br/>
<b>bool tchdbcopy(TCHDB *</b><i>hdb</i><b>, const char *</b><i>path</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>`<i>path</i>' specifies the path of the destination file. If it begins with `@', the trailing substring is executed as a command line.</p>
<p>If successful, the return value is true, else, it is false. False is returned if the executed command returns non-zero code.</p>
<p>The database file is assured to be kept synchronized and not modified while the copying or executing operation is in progress. So, this function is useful to create a backup file of the database file.</p> <p>The function `tchdbtranbegin' is used in order to begin the transaction of a hash database object.</p>

<p><br/>
<b>bool tchdbtranbegin(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The database is locked by the thread while the transaction so that only one transaction can be activated with a database object at the same time. Thus, the serializable isolation level is assumed if every database operation is performed in the transaction. All updated regions are kept track of by write ahead logging while the transaction. If the database is closed during transaction, the transaction is aborted implicitly.</p> <p>The function `tchdbtrancommit' is used in order to commit the transaction of a hash database object.</p>

<p><br/>
<b>bool tchdbtrancommit(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is fixed when it is committed successfully.</p> <p>The function `tchdbtranabort' is used in order to abort the transaction of a hash database object.</p>

<p><br/>
<b>bool tchdbtranabort(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is discarded when it is aborted. The state of the database is rollbacked to before transaction.</p> <p>The function `tchdbpath' is used in order to get the file path of a hash database object.</p>

<p><br/>
<b>const char *tchdbpath(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>The return value is the path of the database file or `NULL' if the object does not connect to any database file.</p> <p>The function `tchdbrnum' is used in order to get the number of records of a hash database object.</p>

<p><br/>
<b>uint64_t tchdbrnum(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>The return value is the number of records or 0 if the object does not connect to any database file.</p> <p>The function `tchdbfsiz' is used in order to get the size of the database file of a hash database object.</p>

<p><br/>
<b>uint64_t tchdbfsiz(TCHDB *</b><i>hdb</i><b>);</b></p><p>`<i>hdb</i>' specifies the hash database object.</p>
<p>The return value is the size of the database file or 0 if the object does not connect to any database file.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tchtest/">tchtest</a></b>(1), <b><a href="/docs/linux/man/1-tchmttest/">tchmttest</a></b>(1), <b><a href="/docs/linux/man/1-tchmgr/">tchmgr</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
