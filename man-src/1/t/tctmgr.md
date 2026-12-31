---

title: "tctmgr(1)"
name: "tctmgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tctmgr/"
description: "tctmgr – the command line utility of the table database API"
---

<p>tctmgr – the command line utility of the table database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tctmgr</b>' is a utility for test and debugging of the table database API and its applications. `<i>path</i>' specifies the path of a database file. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool. `<i>pkey</i>' specifies the primary key of a record. `<i>cols</i>' specifies the names and the values of a record alternately. `<i>name</i>' specifies the name of a column. `<i>op</i>' specifies an operator. `<i>expr</i>' specifies the condition expression. `<i>file</i>' specifies the input file.</p>

<p><br/>
<b>tctmgr create </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b><i>path</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Create a database file.</p><p><br/>
<b>tctmgr inform </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b></b></p><p>Print miscellaneous information to the standard output.</p><p><br/>
<b>tctmgr put </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>]<b> </b><i>path</i><b> </b><i>pkey</i><b> </b>[<b></b><i>cols</i><b> ...</b>]<b></b></p><p>Store a record.</p><p><br/>
<b>tctmgr out </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>pkey</i><b></b></p><p>Remove a record.</p><p><br/>
<b>tctmgr get </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>path</i><b> </b><i>pkey</i><b></b></p><p>Print the value of a record.</p><p><br/>
<b>tctmgr list </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-fm </b><i>str</i><b></b>]<b> </b><i>path</i><b></b></p><p>Print the primary keys of all records, separated by line feeds.</p><p><br/>
<b>tctmgr search </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-ord </b><i>name</i><b> </b><i>type</i><b></b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-sk </b><i>num</i><b></b>]<b> </b>[<b>-kw</b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-ph</b>]<b> </b>[<b>-bt </b><i>num</i><b></b>]<b> </b>[<b>-rm</b>]<b> </b>[<b>-ms </b><i>type</i><b></b>]<b> </b><i>path</i><b> </b>[<b></b><i>name</i><b> </b><i>op</i><b> </b><i>expr</i><b> ...</b>]<b></b></p><p>Print records matching conditions, separated by line feeds.</p><p><br/>
<b>tctmgr optimize </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-tz</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-df</b>]<b> </b><i>path</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Optimize a database file.</p><p><br/>
<b>tctmgr setindex </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-it </b><i>type</i><b></b>]<b> </b><i>path</i><b> </b><i>name</i><b></b></p><p>Set the index of a column.</p><p><br/>
<b>tctmgr importtsv </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sc</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Store records of TSV in each line of a file.</p><p><br/>
<b>tctmgr version</b></p><p>Print the version information of Tokyo Cabinet.</p> <p>Options feature the following.</p>

<p><b>-tl</b> : enable the option `TDBTLARGE'.
<br/>
<b>-td</b> : enable the option `TDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `TDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `TDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `TDBTEXCODEC'.
<br/>
<b>-nl</b> : enable the option `TDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `TDBLCKNB'.
<br/>
<b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-dk</b> : use the function `tctdbputkeep' instead of `tctdbput'.
<br/>
<b>-dc</b> : use the function `tctdbputcat' instead of `tctdbput'.
<br/>
<b>-dai</b> : use the function `tctdbaddint' instead of `tctdbput'.
<br/>
<b>-dad</b> : use the function `tctdbadddouble' instead of `tctdbput'.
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
<b>-ord </b><i>name</i> <i>type</i> : specify the order of the result.
<br/>
<b>-sk </b><i>num</i> : specify the number of skipped records.
<br/>
<b>-kw</b> : print KWIC string.
<br/>
<b>-ph</b> : print hint information also.
<br/>
<b>-bt</b> : specify the number of benchmark tests.
<br/>
<b>-rm</b> : remove every record in the result.
<br/>
<b>-ms </b><i>type</i> : specify the set operation of meta search.
<br/>
<b>-tz</b> : enable the option `UINT8_MAX'.
<br/>
<b>-df</b> : perform defragmentation only.
<br/>
<b>-it </b><i>type</i> : specify the index type among &quot;lexical&quot;, &quot;decimal&quot;, &quot;token&quot;, &quot;qgram&quot;, and &quot;void&quot;.
<br/>
<b>-cd</b> : create the number index instead of the string index.
<br/>
<b>-cv</b> : remove the existing index.
<br/>
<b>-sc</b> : normalize keys as lower cases.
</p>
<p>The operator of the `search' subcommand is one of &quot;STREQ&quot;, &quot;STRINC&quot;, &quot;STRBW&quot;, &quot;STREW&quot;, &quot;STRAND&quot;, &quot;STROR&quot;, &quot;STROREQ&quot;, &quot;STRRX&quot;, &quot;NUMEQ&quot;, &quot;NUMGT&quot;, &quot;NUMGE&quot;, &quot;NUMLT&quot;, &quot;NUMLE&quot;, &quot;NUMBT&quot;, &quot;NUMOREQ&quot;, &quot;FTSPH&quot;, &quot;FTSAND&quot;, &quot;FTSOR&quot;, and &quot;FTSEX&quot;. If &quot;~&quot; preposes each operator, the logical meaning is reversed. If &quot;+&quot; preposes each operator, no index is used for the operator. The type of the `-ord' option is one of &quot;STRASC&quot;, &quot;STRDESC&quot;, &quot;NUMASC&quot;, and &quot;NUMDESC&quot;. The type of the `-ms' option is one of &quot;UNION&quot;, &quot;ISECT&quot;, and &quot;DIFF&quot;. This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcttest/">tcttest</a></b>(1), <b><a href="/docs/linux/man/1-tctmttest/">tctmttest</a></b>(1), <b><a href="/docs/linux/man/3-tctdb/">tctdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
