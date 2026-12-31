---
title: "tcfdb(3)"
name: "tcfdb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcfdb/"
description: "tcfdb – the fixed-length database API"
---

<p>tcfdb – the fixed-length database API</p>
 <h2>DESCRIPTION</h2>
<p>Fixed-length database is a file containing an array of fixed-length elements and is handled with the fixed-length database API.</p>
<p>To use the fixed-length database API, include `<b>tcutil.h</b>', `<b>tcfdb.h</b>', and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;tcfdb.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCFDB</b>' are used to handle fixed-length databases. A fixed-length database object is created with the function `<b>tcfdbnew</b>' and is deleted with the function `<b>tcfdbdel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
<p>Before operations to store or retrieve records, it is necessary to open a database file and connect the fixed-length database object to it. The function `<b>tcfdbopen</b>' is used to open a database file and the function `<b>tcfdbclose</b>' is used to close the database file. To avoid data missing or corruption, it is important to close every database file when it is no longer in use. It is forbidden for multiple database objects in a process to open the same database at the same time.</p>
 <h2>API</h2>
<p>The function `tcfdberrmsg' is used in order to get the message string corresponding to an error code.</p>

<p><br/>
<b>const char *tcfdberrmsg(int </b><i>ecode</i><b>);</b></p><p>`<i>ecode</i>' specifies the error code.</p>
<p>The return value is the message string of the error code.</p> <p>The function `tcfdbnew' is used in order to create a fixed-length database object.</p>

<p><br/>
<b>TCFDB *tcfdbnew(void);</b></p><p>The return value is the new fixed-length database object.</p> <p>The function `tcfdbdel' is used in order to delete a fixed-length database object.</p>

<p><br/>
<b>void tcfdbdel(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>If the database is not closed, it is closed implicitly. Note that the deleted object and its derivatives can not be used anymore.</p> <p>The function `tcfdbecode' is used in order to get the last happened error code of a fixed-length database object.</p>

<p><br/>
<b>int tcfdbecode(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>The return value is the last happened error code.</p>
<p>The following error codes are defined: `TCESUCCESS' for success, `TCETHREAD' for threading error, `TCEINVALID' for invalid operation, `TCENOFILE' for file not found, `TCENOPERM' for no permission, `TCEMETA' for invalid meta data, `TCERHEAD' for invalid record header, `TCEOPEN' for open error, `TCECLOSE' for close error, `TCETRUNC' for trunc error, `TCESYNC' for sync error, `TCESTAT' for stat error, `TCESEEK' for seek error, `TCEREAD' for read error, `TCEWRITE' for write error, `TCEMMAP' for mmap error, `TCELOCK' for lock error, `TCEUNLINK' for unlink error, `TCERENAME' for rename error, `TCEMKDIR' for mkdir error, `TCERMDIR' for rmdir error, `TCEKEEP' for existing record, `TCENOREC' for no record found, and `TCEMISC' for miscellaneous error.</p> <p>The function `tcfdbsetmutex' is used in order to set mutual exclusion control of a fixed-length database object for threading.</p>

<p><br/>
<b>bool tcfdbsetmutex(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object which is not opened.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the mutual exclusion control is needed if the object is shared by plural threads and this function should be called before the database is opened.</p> <p>The function `tcfdbtune' is used in order to set the tuning parameters of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbtune(TCFDB *</b><i>fdb</i><b>, int32_t </b><i>width</i><b>, int64_t </b><i>limsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object which is not opened.</p>
<p>`<i>width</i>' specifies the width of the value of each record. If it is not more than 0, the default value is specified. The default value is 255.</p>
<p>`<i>limsiz</i>' specifies the limit size of the database file. If it is not more than 0, the default value is specified. The default value is 268435456.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Note that the tuning parameters should be set before the database is opened.</p> <p>The function `tcfdbopen' is used in order to open a database file and connect a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbopen(TCFDB *</b><i>fdb</i><b>, const char *</b><i>path</i><b>, int </b><i>omode</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object which is not opened.</p>
<p>`<i>path</i>' specifies the path of the database file.</p>
<p>`<i>omode</i>' specifies the connection mode: `FDBOWRITER' as a writer, `FDBOREADER' as a reader. If the mode is `FDBOWRITER', the following may be added by bitwise-or: `FDBOCREAT', which means it creates a new database if not exist, `FDBOTRUNC', which means it creates a new database regardless if one exists, `FDBOTSYNC', which means every transaction synchronizes updated contents with the device. Both of `FDBOREADER' and `FDBOWRITER' can be added to by bitwise-or: `FDBONOLCK', which means it opens the database file without file locking, or `FDBOLCKNB', which means locking is performed without blocking.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbclose' is used in order to close a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbclose(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update of a database is assured to be written when the database is closed. If a writer opens a database but does not close it appropriately, the database will be broken.</p> <p>The function `tcfdbput' is used in order to store a record into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbput(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDPREV', the number less by one than the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified. If it is `FDBIDNEXT', the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcfdbput2' is used in order to store a record with a decimal key into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbput2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcfdbput3' is used in order to store a string record with a decimal key into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbput3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>, const void *</b><i>vstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcfdbputkeep' is used in order to store a new record into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputkeep(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDPREV', the number less by one than the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified. If it is `FDBIDNEXT', the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcfdbputkeep2' is used in order to store a new record with a decimal key into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputkeep2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcfdbputkeep3' is used in order to store a new string record with a decimal key into a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputkeep3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>, const void *</b><i>vstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcfdbputcat' is used in order to concatenate a value at the end of the existing record in a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputcat(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDPREV', the number less by one than the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified. If it is `FDBIDNEXT', the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcfdbputcat2' is used in order to concatenate a value with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputcat2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value. If the size of the value is greater than the width tuning parameter of the database, the size is cut down to the width.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcfdbputcat3' is used in order to concatenate a string value with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbputcat3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>, const void *</b><i>vstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;prev&quot;, the number less by one than the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified. If it is &quot;next&quot;, the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcfdbout' is used in order to remove a record of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbout(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbout2' is used in order to remove a record with a decimal key of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbout2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbout3' is used in order to remove a string record with a decimal key of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbout3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbget' is used in order to retrieve a record in a fixed-length database object.</p>

<p><br/>
<b>void *tcfdbget(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcfdbget2' is used in order to retrieve a record with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>void *tcfdbget2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcfdbget3' is used in order to retrieve a string record with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>char *tcfdbget3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcfdbget4' is used in order to retrieve a record in a fixed-length database object and write the value into a buffer.</p>

<p><br/>
<b>int tcfdbget4(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, void *</b><i>vbuf</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified.</p>
<p>`<i>vbuf</i>' specifies the pointer to the buffer into which the value of the corresponding record is written.</p>
<p>`<i>max</i>' specifies the size of the buffer.</p>
<p>If successful, the return value is the size of the written data, else, it is -1. -1 is returned if no record corresponds to the specified key.</p>
<p>Note that an additional zero code is not appended at the end of the region of the writing buffer.</p> <p>The function `tcfdbvsiz' is used in order to get the size of the value of a record in a fixed-length database object.</p>

<p><br/>
<b>int tcfdbvsiz(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcfdbvsiz2' is used in order to get the size of the value with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>int tcfdbvsiz2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcfdbvsiz3' is used in order to get the size of the string value with a decimal key in a fixed-length database object.</p>

<p><br/>
<b>int tcfdbvsiz3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>kstr</i>' specifies the string of the decimal key. It should be more than 0. If it is &quot;min&quot;, the minimum ID number of existing records is specified. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcfdbiterinit' is used in order to initialize the iterator of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbiterinit(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The iterator is used in order to access the key of every record stored in a database.</p> <p>The function `tcfdbiternext' is used in order to get the next ID number of the iterator of a fixed-length database object.</p>

<p><br/>
<b>uint64_t tcfdbiternext(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>If successful, the return value is the next ID number of the iterator, else, it is 0. 0 is returned when no record is to be get out of the iterator.</p>
<p>It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. The order of this traversal access method is ascending of the ID number.</p> <p>The function `tcfdbiternext2' is used in order to get the next decimay key of the iterator of a fixed-length database object.</p>

<p><br/>
<b>void *tcfdbiternext2(TCFDB *</b><i>fdb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next decimal key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. The order of this traversal access method is ascending of the ID number.</p> <p>The function `tcfdbiternext3' is used in order to get the next decimay key string of the iterator of a fixed-length database object.</p>

<p><br/>
<b>char *tcfdbiternext3(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>If successful, the return value is the string of the next decimal key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. The order of this traversal access method is ascending of the ID number.</p> <p>The function `tcfdbrange' is used in order to get range matching ID numbers in a fixed-length database object.</p>

<p><br/>
<b>uint64_t *tcfdbrange(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>lower</i><b>, int64_t </b><i>upper</i><b>, int </b><i>max</i><b>, int *</b><i>np</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>lower</i>' specifies the lower limit of the range. If it is `FDBIDMIN', the minimum ID is specified.</p>
<p>`<i>upper</i>' specifies the upper limit of the range. If it is `FDBIDMAX', the maximum ID is specified.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>`<i>np</i>' specifies the pointer to the variable into which the number of elements of the return value is assigned.</p>
<p>If successful, the return value is the pointer to an array of ID numbers of the corresponding records. `NULL' is returned on failure. This function does never fail. It returns an empty array even if no key corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcfdbrange2' is used in order to get range matching decimal keys in a fixed-length database object.</p>

<p><br/>
<b>TCLIST *tcfdbrange2(TCFDB *</b><i>fdb</i><b>, const void *</b><i>lbuf</i><b>, int </b><i>lsiz</i><b>, const void *</b><i>ubuf</i><b>, int </b><i>usiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>lbuf</i>' specifies the pointer to the region of the lower key. If it is &quot;min&quot;, the minimum ID number of existing records is specified.</p>
<p>`<i>lsiz</i>' specifies the size of the region of the lower key.</p>
<p>`<i>ubuf</i>' specifies the pointer to the region of the upper key. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>`<i>usiz</i>' specifies the size of the region of the upper key.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding decimal keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcfdbrange3' is used in order to get range matching decimal keys with strings in a fixed-length database object.</p>

<p><br/>
<b>TCLIST *tcfdbrange3(TCFDB *</b><i>fdb</i><b>, const char *</b><i>lstr</i><b>, const char *</b><i>ustr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>lstr</i>' specifies the string of the lower key. If it is &quot;min&quot;, the minimum ID number of existing records is specified.</p>
<p>`<i>ustr</i>' specifies the string of the upper key. If it is &quot;max&quot;, the maximum ID number of existing records is specified.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding decimal keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcfdbrange4' is used in order to get keys with an interval notation in a fixed-length database object.</p>

<p><br/>
<b>TCLIST *tcfdbrange4(TCFDB *</b><i>fdb</i><b>, const void *</b><i>ibuf</i><b>, int </b><i>isiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>ibuf</i>' specifies the pointer to the region of the interval notation.</p>
<p>`<i>isiz</i>' specifies the size of the region of the interval notation.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding decimal keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcfdbrange5' is used in order to get keys with an interval notation string in a fixed-length database object.</p>

<p><br/>
<b>TCLIST *tcfdbrange5(TCFDB *</b><i>fdb</i><b>, const void *</b><i>istr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>istr</i>' specifies the pointer to the region of the interval notation string.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding decimal keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcfdbaddint' is used in order to add an integer to a record in a fixed-length database object.</p>

<p><br/>
<b>int tcfdbaddint(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDPREV', the number less by one than the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified. If it is `FDBIDNEXT', the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is `INT_MIN'.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcfdbadddouble' is used in order to add a real number to a record in a fixed-length database object.</p>

<p><br/>
<b>double tcfdbadddouble(TCFDB *</b><i>fdb</i><b>, int64_t </b><i>id</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>id</i>' specifies the ID number. It should be more than 0. If it is `FDBIDMIN', the minimum ID number of existing records is specified. If it is `FDBIDPREV', the number less by one than the minimum ID number of existing records is specified. If it is `FDBIDMAX', the maximum ID number of existing records is specified. If it is `FDBIDNEXT', the number greater by one than the maximum ID number of existing records is specified.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is Not-a-Number.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcfdbsync' is used in order to synchronize updated contents of a fixed-length database object with the file and the device.</p>

<p><br/>
<b>bool tcfdbsync(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful when another process connects to the same database file.</p> <p>The function `tcfdboptimize' is used in order to optimize the file of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdboptimize(TCFDB *</b><i>fdb</i><b>, int32_t </b><i>width</i><b>, int64_t </b><i>limsiz</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>`<i>width</i>' specifies the width of the value of each record. If it is not more than 0, the current setting is not changed.</p>
<p>`<i>limsiz</i>' specifies the limit size of the database file. If it is not more than 0, the current setting is not changed.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbvanish' is used in order to remove all records of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbvanish(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcfdbcopy' is used in order to copy the database file of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbcopy(TCFDB *</b><i>fdb</i><b>, const char *</b><i>path</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>`<i>path</i>' specifies the path of the destination file. If it begins with `@', the trailing substring is executed as a command line.</p>
<p>If successful, the return value is true, else, it is false. False is returned if the executed command returns non-zero code.</p>
<p>The database file is assured to be kept synchronized and not modified while the copying or executing operation is in progress. So, this function is useful to create a backup file of the database file.</p> <p>The function `tcfdbtranbegin' is used in order to begin the transaction of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbtranbegin(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The database is locked by the thread while the transaction so that only one transaction can be activated with a database object at the same time. Thus, the serializable isolation level is assumed if every database operation is performed in the transaction. All updated regions are kept track of by write ahead logging while the transaction. If the database is closed during transaction, the transaction is aborted implicitly.</p> <p>The function `tcfdbtrancommit' is used in order to commit the transaction of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbtrancommit(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is fixed when it is committed successfully.</p> <p>The function `tcfdbtranabort' is used in order to abort the transaction of a fixed-length database object.</p>

<p><br/>
<b>bool tcfdbtranabort(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object connected as a writer.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is discarded when it is aborted. The state of the database is rollbacked to before transaction.</p> <p>The function `tcfdbpath' is used in order to get the file path of a fixed-length database object.</p>

<p><br/>
<b>const char *tcfdbpath(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>The return value is the path of the database file or `NULL' if the object does not connect to any database file.</p> <p>The function `tcfdbrnum' is used in order to get the number of records of a fixed-length database object.</p>

<p><br/>
<b>uint64_t tcfdbrnum(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>The return value is the number of records or 0 if the object does not connect to any database file.</p> <p>The function `tcfdbfsiz' is used in order to get the size of the database file of a fixed-length database object.</p>

<p><br/>
<b>uint64_t tcfdbfsiz(TCFDB *</b><i>fdb</i><b>);</b></p><p>`<i>fdb</i>' specifies the fixed-length database object.</p>
<p>The return value is the size of the database file or 0 if the object does not connect to any database file.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcftest/">tcftest</a></b>(1), <b><a href="/docs/linux/man/1-tcfmttest/">tcfmttest</a></b>(1), <b><a href="/docs/linux/man/1-tcfmgr/">tcfmgr</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
