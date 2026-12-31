---

title: "kchashmgr(1)"
name: "kchashmgr"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kchashmgr/"
description: "kchashmgr – command line interface to manage the file hash database"
---

<p>kchashmgr – command line interface to manage the file hash database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kchashmgr</b>' is a utility for test and debugging of the file hash database and its applications. `<i>path</i>' specifies the path of a database file. `<i>key</i>' specifies the key of a record. `<i>value</i>' specifies the value of a record. `<i>file</i>' specifies the input/output file.</p>

<p><br/>
<b>kchashmgr create </b>[<b>-otr</b>]<b> </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-apow </b><i>num</i><b></b>]<b> </b>[<b>-fpow </b><i>num</i><b></b>]<b> </b>[<b>-ts</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b><i>path</i><b></b></p><p>Creates a database file.</p><p><br/>
<b>kchashmgr inform </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-st</b>]<b> </b><i>path</i><b></b></p><p>Prints status information.</p><p><br/>
<b>kchashmgr set </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-add</b>|<b>-app</b>|<b>-rep</b>|<b>-inci</b>|<b>-incd</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b> </b><i>value</i><b></b></p><p>Stores a record.</p><p><br/>
<b>kchashmgr remove </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Removes a record.</p><p><br/>
<b>kchashmgr get </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-rm</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Prints the value of a record.</p><p><br/>
<b>kchashmgr list </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-max </b><i>num</i><b></b>]<b> </b>[<b>-rm</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b><i>path</i><b> </b>[<b></b><i>key</i><b></b>]<b></b></p><p>Prints keys of all records, separated by line feeds.</p><p><br/>
<b>kchashmgr clear </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b></b></p><p>Removes all records of a database.</p><p><br/>
<b>kchashmgr import </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Imports records from a TSV file.</p><p><br/>
<b>kchashmgr copy </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b><i>file</i><b></b></p><p>Copies the whole database.</p><p><br/>
<b>kchashmgr dump </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Dumps records into a snapshot file.</p><p><br/>
<b>kchashmgr load </b>[<b>-otr</b>]<b> </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Loads records from a snapshot file.</p><p><br/>
<b>kchashmgr defrag </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b></b></p><p>Performs defragmentation.</p><p><br/>
<b>kchashmgr setbulk </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b><i>key</i><b> </b><i>value</i><b> ...</b></p><p>Store records at once.</p><p><br/>
<b>kchashmgr removebulk </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b> ...</b></p><p>Remove records at once.</p><p><br/>
<b>kchashmgr getbulk </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b><i>path</i><b> </b><i>key</i><b> ...</b></p><p>Retrieve records at once.</p><p><br/>
<b>kchashmgr check </b>[<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b></b></p><p>Checks consistency.</p> <p>Options feature the following.</p>

<p><b>-otr</b> : opens the database with the truncation option.
<br/>
<b>-onl</b> : opens the database with the no locking option.
<br/>
<b>-otl</b> : opens the database with the try locking option.
<br/>
<b>-onr</b> : opens the database with the no auto repair option.
<br/>
<b>-apow </b><i>num</i> : specifies the power of the alignment of record size.
<br/>
<b>-fpow </b><i>num</i> : specifies the power of the capacity of the free block pool.
<br/>
<b>-ts</b> : tunes the database with the small option.
<br/>
<b>-tl</b> : tunes the database with the linear option.
<br/>
<b>-tc</b> : tunes the database with the compression option.
<br/>
<b>-bnum </b><i>num</i> : specifies the number of buckets of the hash table.
<br/>
<b>-st</b> : prints miscellaneous information.
<br/>
<b>-add</b> : performs adding operation.
<br/>
<b>-app</b> : performs appending operation.
<br/>
<b>-rep</b> : performs replacing operation.
<br/>
<b>-inci</b> : performs integer increment operation.
<br/>
<b>-incd</b> : performs real number increment operation.
<br/>
<b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-rm</b> : removes the record.
<br/>
<b>-px</b> : the output data is converted into a hexadecimal data string.
<br/>
<b>-pz</b> : does not append line feed at the end of the output.
<br/>
<b>-max </b><i>num</i> : specifies the maximum number of shown records.
<br/>
<b>-pv</b> : prints values of records also.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kchashtest/">kchashtest</a></b>(1)</p>
