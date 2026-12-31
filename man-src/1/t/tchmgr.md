---

title: "tchmgr(1)"
name: "tchmgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tchmgr/"
description: "tchmgr – the command line utility of the hash database API"
---

<p>tchmgr – the command line utility of the hash database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tchmgr</b>' is a utility for test and debugging of the hash database API and its applications. `<i>path</i>' specifies the path of a database file. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool. `<i>key</i>' specifies the key of a record. `<i>value</i>' specifies the value of a record. `<i>file</i>' specifies the input file.</p>

<p><br/>
<b>tchmgr create </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b><i>path</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Create a database file.</p><p><br/>
<b>tchmgr inform </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b></b></p><p>Print miscellaneous information to the standard output.</p><p><br/>
<b>tchmgr put </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>]<b> </b><i>path</i><b> </b><i>key</i><b> </b><i>value</i><b></b></p><p>Store a record.</p><p><br/>
<b>tchmgr out </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Remove a record.</p><p><br/>
<b>tchmgr get </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Print the value of a record.</p><p><br/>
<b>tchmgr list </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-fm </b><i>str</i><b></b>]<b> </b><i>path</i><b></b></p><p>Print keys of all records, separated by line feeds.</p><p><br/>
<b>tchmgr optimize </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-tz</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-df</b>]<b> </b><i>path</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Optimize a database file.</p><p><br/>
<b>tchmgr importtsv </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sc</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Store records of TSV in each line of a file.</p><p><br/>
<b>tchmgr version</b></p><p>Print the version information of Tokyo Cabinet.</p> <p>Options feature the following.</p>

<p><b>-tl</b> : enable the option `HDBTLARGE'.
<br/>
<b>-td</b> : enable the option `HDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `HDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `HDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `HDBTEXCODEC'.
<br/>
<b>-nl</b> : enable the option `HDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `HDBLCKNB'.
<br/>
<b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-dk</b> : use the function `tchdbputkeep' instead of `tchdbput'.
<br/>
<b>-dc</b> : use the function `tchdbputcat' instead of `tchdbput'.
<br/>
<b>-dai</b> : use the function `tchdbaddint' instead of `tchdbput'.
<br/>
<b>-dad</b> : use the function `tchdbadddouble' instead of `tchdbput'.
<br/>
<b>-px</b> : the output data is converted into a hexadecimal data string.
<br/>
<b>-pz</b> : do not append line feed at the end of the output.
<br/>
<b>-m </b><i>num</i> : specify the maximum number of the output.
<br/>
<b>-pv</b> : print values of records also.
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
<p><b><a href="/docs/linux/man/1-tchtest/">tchtest</a></b>(1), <b><a href="/docs/linux/man/1-tchmttest/">tchmttest</a></b>(1), <b><a href="/docs/linux/man/3-tchdb/">tchdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
