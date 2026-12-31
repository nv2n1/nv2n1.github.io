---

title: "tcfmgr(1)"
name: "tcfmgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcfmgr/"
description: "tcfmgr – the command line utility of the fixed-length database API"
---

<p>tcfmgr – the command line utility of the fixed-length database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcfmgr</b>' is a utility for test and debugging of the fixed-length database API and its applications. `<i>path</i>' specifies the path of a database file. `<i>width</i>' specifies the width of the value of each record. `<i>limsiz</i>' specifies the limit size of the database file. `<i>key</i>' specifies the key of a record. `<i>value</i>' specifies the value of a record. `<i>file</i>' specifies the input file.</p>

<p><br/>
<b>tcfmgr create </b><i>path</i><b> </b>[<b></b><i>width</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Create a database file.</p><p><br/>
<b>tcfmgr inform </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b></b></p><p>Print miscellaneous information to the standard output.</p><p><br/>
<b>tcfmgr put </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>]<b> </b><i>path</i><b> </b><i>key</i><b> </b><i>value</i><b></b></p><p>Store a record.</p><p><br/>
<b>tcfmgr out </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Remove a record.</p><p><br/>
<b>tcfmgr get </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sx</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>path</i><b> </b><i>key</i><b></b></p><p>Print the value of a record.</p><p><br/>
<b>tcfmgr list </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-rb </b><i>lkey</i><b> </b><i>ukey</i><b></b>]<b> </b>[<b>-ri </b><i>str</i><b></b>]<b> </b><i>path</i><b></b></p><p>Print keys of all records, separated by line feeds.</p><p><br/>
<b>tcfmgr optimize </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b>[<b></b><i>width</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Optimize a database file.</p><p><br/>
<b>tcfmgr importtsv </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-sc</b>]<b> </b><i>path</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Store records of TSV in each line of a file.</p><p><br/>
<b>tcfmgr version</b></p><p>Print the version information of Tokyo Cabinet.</p> <p>Options feature the following.</p>

<p><b>-nl</b> : enable the option `FDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `FDBLCKNB'.
<br/>
<b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-dk</b> : use the function `tcfdbputkeep' instead of `tcfdbput'.
<br/>
<b>-dc</b> : use the function `tcfdbputcat' instead of `tcfdbput'.
<br/>
<b>-dai</b> : use the function `tcfdbaddint' instead of `tcfdbput'.
<br/>
<b>-dad</b> : use the function `tcfdbadddouble' instead of `tcfdbput'.
<br/>
<b>-px</b> : the output data is converted into a hexadecimal data string.
<br/>
<b>-pz</b> : do not append line feed at the end of the output.
<br/>
<b>-m </b><i>num</i> : specify the maximum number of the output.
<br/>
<b>-pv</b> : print values of records also.
<br/>
<b>-rb </b><i>lkey</i> <i>ukey</i> : specify the range of keys.
<br/>
<b>-ri </b><i>str</i> : specify the interval notation of keys.
<br/>
<b>-sc</b> : normalize keys as lower cases.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcftest/">tcftest</a></b>(1), <b><a href="/docs/linux/man/1-tcfmttest/">tcfmttest</a></b>(1), <b><a href="/docs/linux/man/3-tcfdb/">tcfdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
