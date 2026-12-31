---
title: "tcadb(3)"
name: "tcadb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcadb/"
description: "tcadb – the abstract database API"
---

<p>tcadb – the abstract database API</p>
 <h2>DESCRIPTION</h2>
<p>Abstract database is a set of interfaces to use on-memory hash database, on-memory tree database, hash database, B+ tree database, fixed-length database, and table database with the same API.</p>
<p>To use the abstract database API, include `<b>tcutil.h</b>', `<b>tcadb.h</b>', and related standard header files. Usually, write the following description near the front of a source file.</p>

<p><br/>
<b>#include &lt;tcutil.h&gt;</b>
<br/>
<b>#include &lt;tcadb.h&gt;</b>
<br/>
<b>#include &lt;stdlib.h&gt;</b>
<br/>
<b>#include &lt;stdbool.h&gt;</b>
<br/>
<b>#include &lt;stdint.h&gt;</b></p>
<p>Objects whose type is pointer to `<b>TCADB</b>' are used to handle abstract databases. An abstract database object is created with the function `<b>tcadbnew</b>' and is deleted with the function `<b>tcadbdel</b>'. To avoid memory leak, it is important to delete every object when it is no longer in use.</p>
<p>Before operations to store or retrieve records, it is necessary to connect the abstract database object to the concrete one. The function `<b>tcadbopen</b>' is used to open a concrete database and the function `<b>tcadbclose</b>' is used to close the database. To avoid data missing or corruption, it is important to close every database instance when it is no longer in use. It is forbidden for multiple database objects in a process to open the same database at the same time.</p>
 <h2>API</h2>
<p>The function `tcadbnew' is used in order to create an abstract database object.</p>

<p><br/>
<b>TCADB *tcadbnew(void);</b></p><p>The return value is the new abstract database object.</p> <p>The function `tcadbdel' is used in order to delete an abstract database object.</p>

<p><br/>
<b>void tcadbdel(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p> <p>The function `tcadbopen' is used in order to open an abstract database.</p>

<p><br/>
<b>bool tcadbopen(TCADB *</b><i>adb</i><b>, const char *</b><i>name</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>name</i>' specifies the name of the database. If it is &quot;*&quot;, the database will be an on-memory hash database. If it is &quot;+&quot;, the database will be an on-memory tree database. If its suffix is &quot;.tch&quot;, the database will be a hash database. If its suffix is &quot;.tcb&quot;, the database will be a B+ tree database. If its suffix is &quot;.tcf&quot;, the database will be a fixed-length database. If its suffix is &quot;.tct&quot;, the database will be a table database. Otherwise, this function fails. Tuning parameters can trail the name, separated by &quot;#&quot;. Each parameter is composed of the name and the value, separated by &quot;=&quot;. On-memory hash database supports &quot;bnum&quot;, &quot;capnum&quot;, and &quot;capsiz&quot;. On-memory tree database supports &quot;capnum&quot; and &quot;capsiz&quot;. Hash database supports &quot;mode&quot;, &quot;bnum&quot;, &quot;apow&quot;, &quot;fpow&quot;, &quot;opts&quot;, &quot;rcnum&quot;, &quot;xmsiz&quot;, and &quot;dfunit&quot;. B+ tree database supports &quot;mode&quot;, &quot;lmemb&quot;, &quot;nmemb&quot;, &quot;bnum&quot;, &quot;apow&quot;, &quot;fpow&quot;, &quot;opts&quot;, &quot;lcnum&quot;, &quot;ncnum&quot;, &quot;xmsiz&quot;, and &quot;dfunit&quot;. Fixed-length database supports &quot;mode&quot;, &quot;width&quot;, and &quot;limsiz&quot;. Table database supports &quot;mode&quot;, &quot;bnum&quot;, &quot;apow&quot;, &quot;fpow&quot;, &quot;opts&quot;, &quot;rcnum&quot;, &quot;lcnum&quot;, &quot;ncnum&quot;, &quot;xmsiz&quot;, &quot;dfunit&quot;, and &quot;idx&quot;.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The tuning parameter &quot;capnum&quot; specifies the capacity number of records. &quot;capsiz&quot; specifies the capacity size of using memory. Records spilled the capacity are removed by the storing order. &quot;mode&quot; can contain &quot;w&quot; of writer, &quot;r&quot; of reader, &quot;c&quot; of creating, &quot;t&quot; of truncating, &quot;e&quot; of no locking, and &quot;f&quot; of non-blocking lock. The default mode is relevant to &quot;wc&quot;. &quot;opts&quot; can contains &quot;l&quot; of large option, &quot;d&quot; of Deflate option, &quot;b&quot; of BZIP2 option, and &quot;t&quot; of TCBS option. &quot;idx&quot; specifies the column name of an index and its type separated by &quot;:&quot;. For example, &quot;casket.tch#bnum=1000000#opts=ld&quot; means that the name of the database file is &quot;casket.tch&quot;, and the bucket number is 1000000, and the options are large and Deflate.</p> <p>The function `tcadbclose' is used in order to close an abstract database object.</p>

<p><br/>
<b>bool tcadbclose(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update of a database is assured to be written when the database is closed. If a writer opens a database but does not close it appropriately, the database will be broken.</p> <p>The function `tcadbput' is used in order to store a record into an abstract database object.</p>

<p><br/>
<b>bool tcadbput(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcadbput2' is used in order to store a string record into an abstract object.</p>

<p><br/>
<b>bool tcadbput2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, it is overwritten.</p> <p>The function `tcadbputkeep' is used in order to store a new record into an abstract database object.</p>

<p><br/>
<b>bool tcadbputkeep(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcadbputkeep2' is used in order to store a new string record into an abstract database object.</p>

<p><br/>
<b>bool tcadbputkeep2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If a record with the same key exists in the database, this function has no effect.</p> <p>The function `tcadbputcat' is used in order to concatenate a value at the end of the existing record in an abstract database object.</p>

<p><br/>
<b>bool tcadbputcat(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, const void *</b><i>vbuf</i><b>, int </b><i>vsiz</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>vbuf</i>' specifies the pointer to the region of the value.</p>
<p>`<i>vsiz</i>' specifies the size of the region of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcadbputcat2' is used in order to concatenate a string value at the end of the existing record in an abstract database object.</p>

<p><br/>
<b>bool tcadbputcat2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>, const char *</b><i>vstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>`<i>vstr</i>' specifies the string of the value.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>If there is no corresponding record, a new record is created.</p> <p>The function `tcadbout' is used in order to remove a record of an abstract database object.</p>

<p><br/>
<b>bool tcadbout(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcadbout2' is used in order to remove a string record of an abstract database object.</p>

<p><br/>
<b>bool tcadbout2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcadbget' is used in order to retrieve a record in an abstract database object.</p>

<p><br/>
<b>void *tcadbget(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcadbget2' is used in order to retrieve a string record in an abstract database object.</p>

<p><br/>
<b>char *tcadbget2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the string of the value of the corresponding record. `NULL' is returned if no record corresponds.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use.</p> <p>The function `tcadbvsiz' is used in order to get the size of the value of a record in an abstract database object.</p>

<p><br/>
<b>int tcadbvsiz(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcadbvsiz2' is used in order to get the size of the value of a string record in an abstract database object.</p>

<p><br/>
<b>int tcadbvsiz2(TCADB *</b><i>adb</i><b>, const char *</b><i>kstr</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kstr</i>' specifies the string of the key.</p>
<p>If successful, the return value is the size of the value of the corresponding record, else, it is -1.</p> <p>The function `tcadbiterinit' is used in order to initialize the iterator of an abstract database object.</p>

<p><br/>
<b>bool tcadbiterinit(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The iterator is used in order to access the key of every record stored in a database.</p> <p>The function `tcadbiternext' is used in order to get the next key of the iterator of an abstract database object.</p>

<p><br/>
<b>void *tcadbiternext(TCADB *</b><i>adb</i><b>, int *</b><i>sp</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>sp</i>' specifies the pointer to the variable into which the size of the region of the return value is assigned.</p>
<p>If successful, the return value is the pointer to the region of the next key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because an additional zero code is appended at the end of the region of the return value, the return value can be treated as a character string. Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. It is allowed to update or remove records whose keys are fetched while the iteration. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tcadbiternext2' is used in order to get the next key string of the iterator of an abstract database object.</p>

<p><br/>
<b>char *tcadbiternext2(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is the string of the next key, else, it is `NULL'. `NULL' is returned when no record is to be get out of the iterator.</p>
<p>Because the region of the return value is allocated with the `malloc' call, it should be released with the `free' call when it is no longer in use. It is possible to access every record by iteration of calling this function. However, it is not assured if updating the database is occurred while the iteration. Besides, the order of this traversal access method is arbitrary, so it is not assured that the order of storing matches the one of the traversal access.</p> <p>The function `tcadbfwmkeys' is used in order to get forward matching keys in an abstract database object.</p>

<p><br/>
<b>TCLIST *tcadbfwmkeys(TCADB *</b><i>adb</i><b>, const void *</b><i>pbuf</i><b>, int </b><i>psiz</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>pbuf</i>' specifies the pointer to the region of the prefix.</p>
<p>`<i>psiz</i>' specifies the size of the region of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcadbfwmkeys2' is used in order to get forward matching string keys in an abstract database object.</p>

<p><br/>
<b>TCLIST *tcadbfwmkeys2(TCADB *</b><i>adb</i><b>, const char *</b><i>pstr</i><b>, int </b><i>max</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>pstr</i>' specifies the string of the prefix.</p>
<p>`<i>max</i>' specifies the maximum number of keys to be fetched. If it is negative, no limit is specified.</p>
<p>The return value is a list object of the corresponding keys. This function does never fail. It returns an empty list even if no key corresponds.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use. Note that this function may be very slow because every key in the database is scanned.</p> <p>The function `tcadbaddint' is used in order to add an integer to a record in an abstract database object.</p>

<p><br/>
<b>int tcadbaddint(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, int </b><i>num</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is `INT_MIN'.</p>
<p>If the corresponding record exists, the value is treated as an integer and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcadbadddouble' is used in order to add a real number to a record in an abstract database object.</p>

<p><br/>
<b>double tcadbadddouble(TCADB *</b><i>adb</i><b>, const void *</b><i>kbuf</i><b>, int </b><i>ksiz</i><b>, double </b><i>num</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>kbuf</i>' specifies the pointer to the region of the key.</p>
<p>`<i>ksiz</i>' specifies the size of the region of the key.</p>
<p>`<i>num</i>' specifies the additional value.</p>
<p>If successful, the return value is the summation value, else, it is Not-a-Number.</p>
<p>If the corresponding record exists, the value is treated as a real number and is added to. If no record corresponds, a new record of the additional value is stored.</p> <p>The function `tcadbsync' is used in order to synchronize updated contents of an abstract database object with the file and the device.</p>

<p><br/>
<b>bool tcadbsync(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcadboptimize' is used in order to optimize the storage of an abstract database object.</p>

<p><br/>
<b>bool tcadboptimize(TCADB *</b><i>adb</i><b>, const char *</b><i>params</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>params</i>' specifies the string of the tuning parameters, which works as with the tuning of parameters the function `tcadbopen'. If it is `NULL', it is not used.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>This function is useful to reduce the size of the database storage with data fragmentation by successive updating.</p> <p>The function `tcadbvanish' is used in order to remove all records of an abstract database object.</p>

<p><br/>
<b>bool tcadbvanish(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p> <p>The function `tcadbcopy' is used in order to copy the database file of an abstract database object.</p>

<p><br/>
<b>bool tcadbcopy(TCADB *</b><i>adb</i><b>, const char *</b><i>path</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>path</i>' specifies the path of the destination file. If it begins with `@', the trailing substring is executed as a command line.</p>
<p>If successful, the return value is true, else, it is false. False is returned if the executed command returns non-zero code.</p>
<p>The database file is assured to be kept synchronized and not modified while the copying or executing operation is in progress. So, this function is useful to create a backup file of the database file.</p> <p>The function `tcadbtranbegin' is used in order to begin the transaction of an abstract database object.</p>

<p><br/>
<b>bool tcadbtranbegin(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>The database is locked by the thread while the transaction so that only one transaction can be activated with a database object at the same time. Thus, the serializable isolation level is assumed if every database operation is performed in the transaction. All updated regions are kept track of by write ahead logging while the transaction. If the database is closed during transaction, the transaction is aborted implicitly.</p> <p>The function `tcadbtrancommit' is used in order to commit the transaction of an abstract database object.</p>

<p><br/>
<b>bool tcadbtrancommit(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is fixed when it is committed successfully.</p> <p>The function `tcadbtranabort' is used in order to abort the transaction of an abstract database object.</p>

<p><br/>
<b>bool tcadbtranabort(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>If successful, the return value is true, else, it is false.</p>
<p>Update in the transaction is discarded when it is aborted. The state of the database is rollbacked to before transaction.</p> <p>The function `tcadbpath' is used in order to get the file path of an abstract database object.</p>

<p><br/>
<b>const char *tcadbpath(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>The return value is the path of the database file or `NULL' if the object does not connect to any database. &quot;*&quot; stands for on-memory hash database. &quot;+&quot; stands for on-memory tree database.</p> <p>The function `tcadbrnum' is used in order to get the number of records of an abstract database object.</p>

<p><br/>
<b>uint64_t tcadbrnum(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>The return value is the number of records or 0 if the object does not connect to any database instance.</p> <p>The function `tcadbsize' is used in order to get the size of the database of an abstract database object.</p>

<p><br/>
<b>uint64_t tcadbsize(TCADB *</b><i>adb</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>The return value is the size of the database or 0 if the object does not connect to any database instance.</p> <p>The function `tcadbmisc' is used in order to call a versatile function for miscellaneous operations of an abstract database object.</p>

<p><br/>
<b>TCLIST *tcadbmisc(TCADB *</b><i>adb</i><b>, const char *</b><i>name</i><b>, const TCLIST *</b><i>args</i><b>);</b></p><p>`<i>adb</i>' specifies the abstract database object.</p>
<p>`<i>name</i>' specifies the name of the function. All databases support &quot;put&quot;, &quot;out&quot;, &quot;get&quot;, &quot;putlist&quot;, &quot;outlist&quot;, &quot;getlist&quot;, and &quot;getpart&quot;. &quot;put&quot; is to store a record. It receives a key and a value, and returns an empty list. &quot;out&quot; is to remove a record. It receives a key, and returns an empty list. &quot;get&quot; is to retrieve a record. It receives a key, and returns a list of the values. &quot;putlist&quot; is to store records. It receives keys and values one after the other, and returns an empty list. &quot;outlist&quot; is to remove records. It receives keys, and returns an empty list. &quot;getlist&quot; is to retrieve records. It receives keys, and returns keys and values of corresponding records one after the other. &quot;getpart&quot; is to retrieve the partial value of a record. It receives a key, the offset of the region, and the length of the region.</p>
<p>`<i>args</i>' specifies a list object containing arguments.</p>
<p>If successful, the return value is a list object of the result. `NULL' is returned on failure.</p>
<p>Because the object of the return value is created with the function `tclistnew', it should be deleted with the function `tclistdel' when it is no longer in use.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcatest/">tcatest</a></b>(1), <b><a href="/docs/linux/man/1-tcamttest/">tcamttest</a></b>(1), <b><a href="/docs/linux/man/1-tcamgr/">tcamgr</a></b>(1), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
