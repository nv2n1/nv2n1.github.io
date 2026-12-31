---

title: "tcamgr(1)"
name: "tcamgr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcamgr/"
description: "tcamgr – the command line utility of the abstract database API"
---

<p>tcamgr – the command line utility of the abstract database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcamgr</b>' is a utility for test and debugging of the abstract database API and its applications. `<i>name</i>' specifies the name of a database. `<i>key</i>' specifies the key of a record. `<i>value</i>' specifies the value of a record. `<i>params</i>' specifies the tuning parameters. `<i>func</i>' specifies the name of a function. `<i>arg</i>' specifies the arguments of the function. `<i>dest</i>' specifies the path of the destination file.</p>

<p><br/>
<b>tcamgr create </b><i>name</i><b></b></p><p>Create a database file.</p><p><br/>
<b>tcamgr inform </b><i>name</i><b></b></p><p>Print miscellaneous information to the standard output.</p><p><br/>
<b>tcamgr put </b>[<b>-sx</b>]<b> </b>[<b>-sep </b><i>chr</i><b></b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>]<b> </b><i>name</i><b> </b><i>key</i><b> </b><i>value</i><b></b></p><p>Store a record.</p><p><br/>
<b>tcamgr out </b>[<b>-sx</b>]<b> </b>[<b>-sep </b><i>chr</i><b></b>]<b> </b><i>name</i><b> </b><i>key</i><b></b></p><p>Remove a record.</p><p><br/>
<b>tcamgr get </b>[<b>-sx</b>]<b> </b>[<b>-sep </b><i>chr</i><b></b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-pz</b>]<b> </b><i>name</i><b> </b><i>key</i><b></b></p><p>Print the value of a record.</p><p><br/>
<b>tcamgr list </b>[<b>-sep </b><i>chr</i><b></b>]<b> </b>[<b>-m </b><i>num</i><b></b>]<b> </b>[<b>-pv</b>]<b> </b>[<b>-px</b>]<b> </b>[<b>-fm </b><i>str</i><b></b>]<b> </b><i>name</i><b></b></p><p>Print keys of all records, separated by line feeds.</p><p><br/>
<b>tcamgr optimize </b><i>name</i><b> </b><i>params</i><b></b></p><p>Optimize a database file.</p><p><br/>
<b>tcamgr misc </b>[<b>-sx</b>]<b> </b>[<b>-sep </b><i>chr</i><b></b>]<b> </b>[<b>-px</b>]<b> </b><i>name</i><b> </b><i>func</i><b> </b>[<b></b><i>arg</i><b>...</b>]<b></b></p><p>Call a versatile function for miscellaneous operations.</p><p><br/>
<b>tcamgr map </b>[<b>-fm </b><i>str</i><b></b>]<b> </b><i>name</i><b> </b><i>dest</i><b></b></p><p>Map records into another B+ tree database.</p><p><br/>
<b>tcamgr version</b></p><p>Print the version information of Tokyo Cabinet.</p> <p>Options feature the following.</p>

<p><b>-sx</b> : the input data is evaluated as a hexadecimal data string.
<br/>
<b>-sep </b><i>chr</i> : specify the separator of the input data.
<br/>
<b>-dk</b> : use the function `tcadbputkeep' instead of `tcadbput'.
<br/>
<b>-dc</b> : use the function `tcadbputcat' instead of `tcadbput'.
<br/>
<b>-dai</b> : use the function `tcadbaddint' instead of `tcadbput'.
<br/>
<b>-dad</b> : use the function `tcadbadddouble' instead of `tcadbput'.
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
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcatest/">tcatest</a></b>(1), <b><a href="/docs/linux/man/1-tcamttest/">tcamttest</a></b>(1), <b><a href="/docs/linux/man/3-tcadb/">tcadb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
