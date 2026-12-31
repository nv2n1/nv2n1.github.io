---

title: "tcbmgr(1)"
name: "tcbmgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcbmgr/"
description: "tcbmgr – the command line utility of the B+ tree database API"
---

<p>tcbmgr – the command line utility of the B+ tree database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcbmgr</b>' is a utility for test and debugging of the B+ tree database API and its applications. `<i>path</i>' specifies the path of a database file. `<i>lmemb</i>' specifies the number of members in each leaf page. `<i>nmemb</i>' specifies the number of members in each non-leaf page. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool. `<i>key</i>' specifies the key of a record. `<i>value</i>' specifies the value of a record. `<i>file</i>' specifies the input file.</p>

<p><br/>
<b>tcbmgr create </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b><i>path</i><b> </b>[<b></b><i>lmemb</i><b> </b>[<b></b><i>nmemb</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b>]<b></b>]<b></b></p><p>Create a database file.</p><p><br/>
<b>tcbmgr inform </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b></b></p><p>Print miscellaneous information to the standard output.</p><p><br/>
<b>tcbmgr put </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dd</b>|<b>-db</b>|<b>-dai</b>|<b>-dad</b>]<b> </b><i>path</i><b> </b><i>key</i><b> </b><i>value</i><b></b></p><p>Store a record.</p><p><br/>
<b>tcbmgr out </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Remove a record.</p><p><br/>
<b>tcbmgr get </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Print the value of a record.</p><p><br/>
<b>tcbmgr list </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-bk</b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-j </b><i>str</i><b></b>]<b> </b>[<b>-rb </b><i>bkey</i><b> </b><i>ekey</i><b></b>]<b> </b>[<b>-fm </b><i>str</i><b></b>]<b> </b><i>path</i><b></b></p><p>Print keys of all records, separated by line feeds.</p><p><br/>
<b>tcbmgr optimize </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-tz</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-df</b>]<b> </b><i>path</i><b> </b>[<b></b><i>lmemb</i><b> </b>[<b></b><i>nmemb</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b>]<b></b>]<b></b></p><p>Optimize a database file.</p><p><br/>
<b>tcbmgr importtsv </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sc</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Store records of TSV in each line of a file.</p><p><br/>
<b>tcbmgr version</b></p><p>Print the version information of Tokyo Cabinet.</p> <p>Options feature the following.</p>

<p><b>-cd</b> : use the comparison function `tccmpdecimal'.
<br/>
<b>-ci</b> : use the comparison function `tccmpint32'.
<br/>
<b>-cj</b> : use the comparison function `tccmpint64'.
<br/>
<b>-tl</b> : enable the option `BDBTLARGE'.
<br/>
<b>-td</b> : enable the option `BDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `BDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `BDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `BDBTEXCODEC'.
<br/>
<b>-nl</b> : enable the option `BDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `BDBLCKNB'.
<br/>
<b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-dk</b> : use the function `tcbdbputkeep' instead of `tcbdbput'.
<br/>
<b>-dc</b> : use the function `tcbdbputcat' instead of `tcbdbput'.
<br/>
<b>-dd</b> : use the function `tcbdbputdup' instead of `tcbdbput'.
<br/>
<b>-db</b> : use the function `tcbdbputdupback' instead of `tcbdbput'.
<br/>
<b>-dai</b> : use the function `tcbdbaddint' instead of `tcbdbput'.
<br/>
<b>-dad</b> : use the function `tcbdbadddouble' instead of `tcbdbput'.
<br/>
<b>-px</b> : the output data is converted into a hexadecimal data string.
<br/>
<b>-pz</b> : do not append line feed at the end of the output.
<br/>
<b>-m </b><i>num</i> : specify the maximum number of the output.
<br/>
<b>-bk</b> : perform backword scanning.
<br/>
<b>-pv</b> : print values of records also.
<br/>
<b>-j </b><i>str</i> : specify the key where the cursor jump to.
<br/>
<b>-rb </b><i>bkey</i> <i>ekey</i> : specify the range of keys.
<br/>
<b>-fm </b><i>str</i> : specify the prefix of keys.
<br/>
<b>-tz</b> : enable the option `UINT8_MAX'.
<br/>
<b>-df</b> : perform defragmentation only.
<br/>
<b>-sc</b> : normalize keys as lower cases.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcbtest/">tcbtest</a></b>(1), <b><a href="/docs/linux/man/1-tcbmttest/">tcbmttest</a></b>(1), <b><a href="/docs/linux/man/3-tcbdb/">tcbdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
