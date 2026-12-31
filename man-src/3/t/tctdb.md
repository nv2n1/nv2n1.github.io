---
title: "tctdb(3)"
name: "tctdb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tctdb/"
description: "tctdb – the table database API"
---

<p>tctdb – the table database API</p>
 <h2>DESCRIPTION</h2>
<p>Table database is a file containing records composed of the primary keys and arbitrary columns and is handled with the table database API.</p>
<p>To use the table database API, include `<b>tcutil.h</b>', `<b>tctdb.h</b>', and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;tctdb.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCTDB</b>' are used to handle table databases. A table database object is created with the function `<b>tctdbnew</b>' and is deleted with the function `<b>tctdbdel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
<p>Before operations to store or retrieve records, it is necessary to open a database file and connect the table database object to it. The function `<b>tctdbopen</b>' is used to open a database file and the function `<b>tctdbclose</b>' is used to close the database file. To avoid data missing or corruption, it is important to close every database file when it is no longer in use. It is forbidden for multiple database objects in a process to open the same database at the same time.</p>
 <h2>API</h2>
<p>The function `tctdberrmsg' is used in order to get the message string corresponding to an error code.</p>

<p><br/>
<b>const char *tctdberrmsg(int </b><i>ecode</i><b>);</b></p><p>`<i>ecode</i>' specifies the error code.</p>
<p>The return value is the message string of the error code.</p> <p>The function `tctdbnew' is used in order to create a table database object.</p>

<p><br/>
<b>TCTDB *tctdbnew(void);</b></p><p>The return value is the new table database object.</p> <p>The function `tctdbdel' is used in order to delete a table database object.</p>

<p><br/>
<b>void tctdbdel(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>If the database is not closed, it is closed implicitly. Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tctdbecode' is used in order to get the last happened error code of a table database object.</p>

<p><br/>
<b>int tctdbecode(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>The return value is the last happened error code.</p>
<p>The following error codes are defined: `TCESUCCESS' for success, `TCETHREAD' for threading error, `TCEINVALID' for invalid operation, `TCENOFILE' for file not found, `TCENOPERM' for no permission, `TCEMETA' for invalid meta data, `TCERHEAD' for invalid record header, `TCEOPEN' for open error, `TCECLOSE' for close error, `TCETRUNC' for trunc error, `TCESYNC' for sync error, `TCESTAT' for stat error, `TCESEEK' for seek error, `TCEREAD' for read error, `TCEWRITE' for write error, `TCEMMAP' for mmap error, `TCELOCK' for lock error, `TCEUNLINK' for unlink error, `TCERENAME' for rename error, `TCEMKDIR' for mkdir error, `TCERMDIR' for rmdir error, `TCEKEEP' for existing record, `TCENOREC' for no record found, and `TCEMISC' for miscellaneous error.</p> <p>The function `tctdbsetmutex' is used in order to set mutual exclusion control of a table database object for threading.</p>

<p><br/>
<b>bool tctdbsetmutex(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mutual exclusion control is needed if the object is shared by plural threads and this function should be called before the database is opened.</p> <p>The function `tctdbtune' is used in order to set the tuning parameters of a table database object.</p>

<p><br/>
<b>bool tctdbtune(TCTDB *</b><i>tdb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is 131071. Suggested size of the bucket array is about from 0.5 to 4 times of the number of all records to be stored.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the default value is specified. The default value is 4 standing for 2^4=16.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the default value is specified. The default value is 10 standing for 2^10=1024.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `TDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `TDBTDEFLATE' specifies that each record is compressed with Deflate encoding, `TDBTBZIP' specifies that each record is compressed with BZIP2 encoding, `TDBTTCBS' specifies that each record is compressed with TCBS encoding.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the tuning parameters should be set before the database is opened.</p> <p>The function `tctdbsetcache' is set the caching parameters of a table database object.</p>

<p><br/>
<b>bool tctdbsetcache(TCTDB *</b><i>tdb</i><b>, int32_t </b><i>rcnum</i><b>, int32_t </b><i>lcnum</i><b>, int32_t </b><i>ncnum</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>`<i>rcnum</i>' specifies the maximum number of records to be cached. If it is not more than 0, the record cache is disabled. It is disabled by default.</p>
<p>`<i>lcnum</i>' specifies the maximum number of leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 4096.</p>
<p>`<i>ncnum</i>' specifies the maximum number of non-leaf nodes to be cached. If it is not more than 0, the default value is specified. The default value is 512.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the caching parameters should be set before the database is opened. Leaf nodes and non-leaf nodes are used in column indices.</p> <p>The function `tctdbsetxmsiz' is used in order to set the size of the extra mapped memory of a table database object.</p>

<p><br/>
<b>bool tctdbsetxmsiz(TCTDB *</b><i>tdb</i><b>, int64_t </b><i>xmsiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>`<i>xmsiz</i>' specifies the size of the extra mapped memory. If it is not more than 0, the extra mapped memory is disabled. The default size is 67108864.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mapping parameters should be set before the database is opened.</p> <p>The function `tctdbsetdfunit' is used in order to set the unit step number of auto defragmentation of a table database object.</p>

<p><br/>
<b>bool tctdbsetdfunit(TCTDB *</b><i>tdb</i><b>, int32_t </b><i>dfunit</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>`<i>dfunit</i>' specifie the unit step number. If it is not more than 0, the auto defragmentation is disabled. It is disabled by default.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the defragmentation parameters should be set before the database is opened.</p> <p>The function `tctdbopen' is used in order to open a database file and connect a table database object.</p>

<p><br/>
<b>bool tctdbopen(TCTDB *</b><i>tdb</i><b>, const char *</b><i>path</i><b>, int </b><i>omode</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object which is not opened.</p>
<p>`<i>path</i>' specifies the path of the database file.</p>
<p>`<i>omode</i>' specifies the connection mode: `TDBOWRITER' as a writer, `TDBOREADER' as a reader. If the mode is `TDBOWRITER', the following may be added by bitwise-or: `TDBOCREAT', which means it creates a new database if not exist, `TDBOTRUNC', which means it creates a new database regardless if one exists, `TDBOTSYNC', which means every transaction synchronizes updated contents with the device. Both of `TDBOREADER' and `TDBOWRITER' can be added to by bitwise-or: `TDBONOLCK', which means it opens the database file without file locking, or `TDBOLCKNB', which means locking is performed without blocking.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbclose' is used in order to close a table database object.</p>

<p><br/>
<b>bool tctdbclose(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update of a database is assured to be written when the database is closed. If a writer opens a database but does not close it appropriately, the database will be broken.</p> <p>The function `tctdbput' is used in order to store a record into a table database object.</p>

<p><br/>
<b>bool tctdbput(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, TCMAP *</b><i>cols</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cols</i>' specifies a map object containing columns.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tctdbput2' is used in order to store a string record into a table database object with a zero separated column string.</p>

<p><br/>
<b>bool tctdbput2(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, const void *</b><i>cbuf</i><b>, int </b><i>csiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cbuf</i>' specifies the pointer to the region of the zero separated column string where the name and the value of each column are situated one after the other.</p>
<p>`<i>csiz</i>' specifies the size of the region of the column string.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tctdbput3' is used in order to store a string record into a table database object with a tab separated column string.</p>

<p><br/>
<b>bool tctdbput3(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>, const char *</b><i>cstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkstr</i>' specifies the string of the primary key.</p>
<p>`<i>cstr</i>' specifies the string of the the tab separated column string where the name and the value of each column are situated one after the other.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tctdbputkeep' is used in order to store a new record into a table database object.</p>

<p><br/>
<b>bool tctdbputkeep(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, TCMAP *</b><i>cols</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cols</i>' specifies a map object containing columns.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tctdbputkeep2' is used in order to store a new string record into a table database object with a zero separated column string.</p>

<p><br/>
<b>bool tctdbputkeep2(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, const void *</b><i>cbuf</i><b>, int </b><i>csiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cbuf</i>' specifies the pointer to the region of the zero separated column string where the name and the value of each column are situated one after the other.</p>
<p>`<i>csiz</i>' specifies the size of the region of the column string.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tctdbputkeep3' is used in order to store a new string record into a table database object with a tab separated column string.</p>

<p><br/>
<b>bool tctdbputkeep3(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>, const char *</b><i>cstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkstr</i>' specifies the string of the primary key.</p>
<p>`<i>cstr</i>' specifies the string of the the tab separated column string where the name and the value of each column are situated one after the other.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tctdbputcat' is used in order to concatenate columns of the existing record in a table database object.</p>

<p><br/>
<b>bool tctdbputcat(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, TCMAP *</b><i>cols</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cols</i>' specifies a map object containing columns.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tctdbputcat2' is used in order to concatenate columns in a table database object with a zero separated column string.</p>

<p><br/>
<b>bool tctdbputcat2(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, const void *</b><i>cbuf</i><b>, int </b><i>csiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>cbuf</i>' specifies the pointer to the region of the zero separated column string where the name and the value of each column are situated one after the other.</p>
<p>`<i>csiz</i>' specifies the size of the region of the column string.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tctdbputcat3' is used in order to concatenate columns in a table database object with with a tab separated column string.</p>

<p><br/>
<b>bool tctdbputcat3(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>, const char *</b><i>cstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkstr</i>' specifies the string of the primary key.</p>
<p>`<i>cstr</i>' specifies the string of the the tab separated column string where the name and the value of each column are situated one after the other.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tctdbout' is used in order to remove a record of a table database object.</p>

<p><br/>
<b>bool tctdbout(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbout2' is used in order to remove a string record of a table database object.</p>

<p><br/>
<b>bool tctdbout2(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>pkstr</i>' specifies the string of the primary key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbget' is used in order to retrieve a record in a table database object.</p>

<p><br/>
<b>TCMAP *tctdbget(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>If successful, the return value is a map object of the columns of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because the object of the return value is created with the function `tcmapnew', it should be deleted with the function `tcmapdel' when it is no longer in use.</p> <p>The function `tctdbget2' is used in order to retrieve a record in a table database object as a zero separated column string.</p>

<p><br/>
<b>char *tctdbget2(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>pkbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>pksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the column string of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tctdbget3' is used in order to retrieve a string record in a table database object as a tab separated column string.</p>

<p><br/>
<b>char *tctdbget3(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>pkstr</i>' specifies the string of the primary key.</p>
<p>If successful, the return value is the tab separated column string of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tctdbvsiz' is used in order to get the size of the value of a record in a table database object.</p>

<p><br/>
<b>int tctdbvsiz(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the primary key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tctdbvsiz2' is used in order to get the size of the value of a string record in a table database object.</p>

<p><br/>
<b>int tctdbvsiz2(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pkstr</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>kstr</i>' specifies the string of the primary key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tctdbiterinit' is used in order to initialize the iterator of a table database object.</p>

<p><br/>
<b>bool tctdbiterinit(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The iterator is used in order to access the primary key of every record stored in a database.</p> <p>The function `tctdbiternext' is used in order to get the next primary key of the iterator of a table database object.</p>

<p><br/>
<b>void *tctdbiternext(TCTDB *</b><i>tdb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next primary key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tctdbiternext2' is used in order to get the next primary key string of the iterator of a table database object.</p>

<p><br/>
<b>char *tctdbiternext2(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>If successful, the return value is the string of the next primary key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tctdbiternext3' is used in order to get the columns of the next record of the iterator of a table database object.</p>

<p><br/>
<b>TCMAP *tctdbiternext3(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>If successful, the return value is a map object of the columns of the next record, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator. The primary key is added into the map as a column of an empty string key.</p>
<p>Because the object of the return value is created with the function `tcmapnew', it should be deleted with the function `tcmapdel' when it is no longer in use. It is possible to access every record by iteration of calling this function. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tctdbfwmkeys' is used in order to get forward matching primary keys in a table database object.</p>

<p><br/>
<b>TCLIST *tctdbfwmkeys(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tctdbfwmkeys2' is used in order to get forward matching string primary keys in a table database object.</p>

<p><br/>
<b>TCLIST *tctdbfwmkeys2(TCTDB *</b><i>tdb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tctdbaddint' is used in order to add an integer to a column of a record in a table database object.</p>

<p><br/>
<b>int tctdbaddint(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is `INT_MIN'.</p>
<p>The additional value is stored as a decimal string value of a column whose name is &quot;_num&quot;. If no record corresponds, a new record with the additional value is stored.</p> <p>The function `tctdbadddouble' is used in order to add a real number to a column of a record in a table database object.</p>

<p><br/>
<b>double tctdbadddouble(TCTDB *</b><i>tdb</i><b>, const void *</b><i>pkbuf</i><b>, int </b><i>pksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the primary key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the primary key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is Not-a-Number.</p>
<p>The additional value is stored as a decimal string value of a column whose name is &quot;_num&quot;. If no record corresponds, a new record with the additional value is stored.</p> <p>The function `tctdbsync' is used in order to synchronize updated contents of a table database object with the file and the device.</p>

<p><br/>
<b>bool tctdbsync(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful when another process connects to the same database file.</p> <p>The function `tctdboptimize' is used in order to optimize the file of a table database object.</p>

<p><br/>
<b>bool tctdboptimize(TCTDB *</b><i>tdb</i><b>, int64_t </b><i>bnum</i><b>, int8_t </b><i>apow</i><b>, int8_t </b><i>fpow</i><b>, uint8_t </b><i>opts</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>bnum</i>' specifies the number of elements of the bucket array. If it is not more than 0, the default value is specified. The default value is two times of the number of records.</p>
<p>`<i>apow</i>' specifies the size of record alignment by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>fpow</i>' specifies the maximum number of elements of the free block pool by power of 2. If it is negative, the current setting is not changed.</p>
<p>`<i>opts</i>' specifies options by bitwise-or: `TDBTLARGE' specifies that the size of the database can be larger than 2GB by using 64-bit bucket array, `TDBTDEFLATE' specifies that each record is compressed with Deflate encoding, `TDBTBZIP' specifies that each record is compressed with BZIP2 encoding, `TDBTTCBS' specifies that each record is compressed with TCBS encoding. If it is `UINT8_MAX', the current setting is not changed.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful to reduce the size of the database file with data fragmentation by successive updating.</p> <p>The function `tctdbvanish' is used in order to remove all records of a table database object.</p>

<p><br/>
<b>bool tctdbvanish(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbcopy' is used in order to copy the database file of a table database object.</p>

<p><br/>
<b>bool tctdbcopy(TCTDB *</b><i>tdb</i><b>, const char *</b><i>path</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>`<i>path</i>' specifies the path of the destination file. If it begins with `@', the trailing substring is executed as a command line.</p>
<p>If successful, the return value is true, else, it is false. False is returned if the executed command returns non-zero code.</p>
<p>The database file is assured to be kept synchronized and not modified while the copying or executing operation is in progress. So, this function is useful to create a backup file of the database file.</p> <p>The function `tctdbtranbegin' is used in order to begin the transaction of a table database object.</p>

<p><br/>
<b>bool tctdbtranbegin(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The database is locked by the thread while the transaction so that only one transaction can be activated with a database object at the same time. Thus, the serializable isolation level is assumed if every database operation is performed in the transaction. Because all pages are cached on memory while the transaction, the amount of referred records is limited by the memory capacity. If the database is closed during transaction, the transaction is aborted implicitly.</p> <p>The function `tctdbtrancommit' is used in order to commit the transaction of a table database object.</p>

<p><br/>
<b>bool tctdbtrancommit(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is fixed when it is committed successfully.</p> <p>The function `tctdbtranabort' is used in order to abort the transaction of a table database object.</p>

<p><br/>
<b>bool tctdbtranabort(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is discarded when it is aborted. The state of the database is rollbacked to before transaction.</p> <p>The function `tctdbpath' is used in order to get the file path of a table database object.</p>

<p><br/>
<b>const char *tctdbpath(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>The return value is the path of the database file or `NULL' if the object does not connect to any database file.</p> <p>The function `tctdbrnum' is used in order to get the number of records ccccof a table database object.</p>

<p><br/>
<b>uint64_t tctdbrnum(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>The return value is the number of records or 0 if the object does not connect to any database file.</p> <p>The function `tctdbfsiz' is used in order to get the size of the database file of a table database object.</p>

<p><br/>
<b>uint64_t tctdbfsiz(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>The return value is the size of the database file or 0 if the object does not connect to any database file.</p> <p>The function `tctdbsetindex' is used in order to set a column index to a table database object.</p>

<p><br/>
<b>bool tctdbsetindex(TCTDB *</b><i>tdb</i><b>, const char *</b><i>name</i><b>, int </b><i>type</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>`<i>name</i>' specifies the name of a column. If the name of an existing index is specified, the index is rebuilt. An empty string means the primary key.</p>
<p>`<i>type</i>' specifies the index type: `TDBITLEXICAL' for lexical string, `TDBITDECIMAL' for decimal string, `TDBITTOKEN' for token inverted index, `TDBITQGRAM' for q-gram inverted index. If it is `TDBITOPT', the index is optimized. If it is `TDBITVOID', the index is removed. If `TDBITKEEP' is added by bitwise-or and the index exists, this function merely returns failure.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the setting indices should be set after the database is opened.</p> <p>The function `tctdbgenuid' is used in order to generate a unique ID number of a table database object.</p>

<p><br/>
<b>int64_t tctdbgenuid(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object connected as a writer.</p>
<p>The return value is the new unique ID number or -1 on failure.</p> <p>The function `tctdbqrynew' is used in order to create a query object.</p>

<p><br/>
<b>TDBQRY *tctdbqrynew(TCTDB *</b><i>tdb</i><b>);</b></p><p>`<i>tdb</i>' specifies the table database object.</p>
<p>The return value is the new query object.</p> <p>The function `tctdbqrydel' is used in order to delete a query object.</p>

<p><br/>
<b>void tctdbqrydel(TDBQRY *</b><i>qry</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p> <p>The function `tctdbqryaddcond' is used in order to add a narrowing condition to a query object.</p>

<p><br/>
<b>void tctdbqryaddcond(TDBQRY *</b><i>qry</i><b>, const char *</b><i>name</i><b>, int </b><i>op</i><b>, const char *</b><i>expr</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p>
<p>`<i>name</i>' specifies the name of a column. An empty string means the primary key.</p>
<p>`<i>op</i>' specifies an operation type: `TDBQCSTREQ' for string which is equal to the expression, `TDBQCSTRINC' for string which is included in the expression, `TDBQCSTRBW' for string which begins with the expression, `TDBQCSTREW' for string which ends with the expression, `TDBQCSTRAND' for string which includes all tokens in the expression, `TDBQCSTROR' for string which includes at least one token in the expression, `TDBQCSTROREQ' for string which is equal to at least one token in the expression, `TDBQCSTRRX' for string which matches regular expressions of the expression, `TDBQCNUMEQ' for number which is equal to the expression, `TDBQCNUMGT' for number which is greater than the expression, `TDBQCNUMGE' for number which is greater than or equal to the expression, `TDBQCNUMLT' for number which is less than the expression, `TDBQCNUMLE' for number which is less than or equal to the expression, `TDBQCNUMBT' for number which is between two tokens of the expression, `TDBQCNUMOREQ' for number which is equal to at least one token in the expression, `TDBQCFTSPH' for full-text search with the phrase of the expression, `TDBQCFTSAND' for full-text search with all tokens in the expression, `TDBQCFTSOR' for full-text search with at least one token in the expression, `TDBQCFTSEX' for full-text search with the compound expression. All operations can be flagged by bitwise-or: `TDBQCNEGATE' for negation, `TDBQCNOIDX' for using no index.</p>
<p>`<i>expr</i>' specifies an operand exression.</p> <p>The function `tctdbqrysetorder' is used in order to set the order of a query object.</p>

<p><br/>
<b>void tctdbqrysetorder(TDBQRY *</b><i>qry</i><b>, const char *</b><i>name</i><b>, int </b><i>type</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p>
<p>`<i>name</i>' specifies the name of a column. An empty string means the primary key.</p>
<p>`<i>type</i>' specifies the order type: `TDBQOSTRASC' for string ascending, `TDBQOSTRDESC' for string descending, `TDBQONUMASC' for number ascending, `TDBQONUMDESC' for number descending.</p> <p>The function `tctdbqrysetlimit' is used in order to set the limit number of records of the result of a query object.</p>

<p><br/>
<b>void tctdbqrysetlimit(TDBQRY *</b><i>qry</i><b>, int </b><i>max</i><b>, int </b><i>skip</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p>
<p>`<i>max</i>' specifies the maximum number of records of the result. If it is negative, no limit is specified.</p>
<p>`<i>skip</i>' specifies the number of skipped records of the result. If it is not more than 0, no record is skipped.</p> <p>The function `tctdbqrysearch' is used in order to execute the search of a query object.</p>

<p><br/>
<b>TCLIST *tctdbqrysearch(TDBQRY *</b><i>qry</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p>
<p>The return value is a list object of the primary keys of the corresponding records. This function does never fail. It returns an empty list even if no record corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p> <p>The function `tctdbqrysearchout' is used in order to remove each record corresponding to a query object.</p>

<p><br/>
<b>bool tctdbqrysearchout(TDBQRY *</b><i>qry</i><b>);</b></p><p>`<i>qry</i>' specifies the query object of the database connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbqryproc' is used in order to process each record corresponding to a query object.</p>

<p><br/>
<b>bool tctdbqryproc(TDBQRY *</b><i>qry</i><b>, TDBQRYPROC </b><i>proc</i><b>, void *</b><i>op</i><b>);</b></p><p>`<i>qry</i>' specifies the query object of the database connected as a writer.</p>
<p>`<i>proc</i>' specifies the pointer to the iterator function called for each record. It receives four parameters. The first parameter is the pointer to the region of the primary key. The second parameter is the size of the region of the primary key. The third parameter is a map object containing columns. The fourth parameter is the pointer to the optional opaque object. It returns flags of the post treatment by bitwise-or: `TDBQPPUT' to modify the record, `TDBQPOUT' to remove the record, `TDBQPSTOP' to stop the iteration.</p>
<p>`<i>op</i>' specifies an arbitrary pointer to be given as a parameter of the iterator function. If it is not needed, `NULL' can be specified.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tctdbqryhint' is used in order to get the hint string of a query object.</p>

<p><br/>
<b>const char *tctdbqryhint(TDBQRY *</b><i>qry</i><b>);</b></p><p>`<i>qry</i>' specifies the query object.</p>
<p>The return value is the hint string.</p> <p>The function `tctdbmetasearch' is used in order to retrieve records with multiple query objects and get the set of the result.</p>

<p><br/>
<b>TCLIST *tctdbmetasearch(TDBQRY **</b><i>qrys</i><b>, int </b><i>num</i><b>, int </b><i>type</i><b>);</b></p><p>`<i>qrys</i>' specifies an array of the query objects.</p>
<p>`<i>num</i>' specifies the number of elements of the array.</p>
<p>`<i>type</i>' specifies a set operation type: `TDBMSUNION' for the union set, `TDBMSISECT' for the intersection set, `TDBMSDIFF' for the difference set.</p>
<p>The return value is a list object of the primary keys of the corresponding records. This function does never fail. It returns an empty list even if no record corresponds.</p>
<p>If the first query object has the order setting, the result array is sorted by the order. Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcttest/">tcttest</a></b>(1), <b><a href="/docs/linux/man/1-tctmttest/">tctmttest</a></b>(1), <b><a href="/docs/linux/man/1-tctmgr/">tctmgr</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
