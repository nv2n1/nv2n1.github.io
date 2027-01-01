---
title: "nfsdclddb(8)"
name: "nfsdclddb"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsdclddb/"
description: "nfsdclddb – Tool for manipulating the nfsdcld sqlite database"
---

<p>nfsdclddb – Tool for manipulating the nfsdcld sqlite database</p> <h2>SYNOPSIS</h2>
<p>nfsdclddb [-h|--help]</p><p>nfsdclddb [-p|--path dbpath] fix-table-names [-h|--help]</p><p>nfsdclddb [-p|--path dbpath] downgrade-schema [-h|--help] [-v|--version to-version]</p><p>nfsdclddb [-p|--path dbpath] print [-h|--help] [-s|--summary]</p><h2>DESCRIPTION</h2>
<p>The <b>nfsdclddb</b> command is provided to perform some manipulation of the nfsdcld sqlite database schema and to print the contents of the database.</p> <h3>Sub-commands</h3>
<p>Valid <b>nfsdclddb</b> subcommands are:</p>
<dl> 
<dt><b>fix-table-names</b></dt> 
<dd>A previous version of <b>nfsdcld</b>(8) contained a bug that corrupted the reboot epoch table names. This sub-command will fix those table names.</dd> 
<dt><b>downgrade-schema</b></dt> 
<dd>Downgrade the database schema. Currently the schema can only to downgraded from version 4 to version 3.</dd> 
<dt><b>print</b></dt> 
<dd>Display the contents of the database. Prints the schema version and the values of the current and recovery epochs. If the <b>-s</b>|<b>--summary</b> option is not given, also prints the clients in the reboot epoch tables.</dd>
</dl> <h2>OPTIONS</h2> <h3>Options valid for all sub-commands</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit</dd> 
<dt><b>-p </b><i>dbpath</i>, <b>--path </b><i>dbpath</i></dt> 
<dd>Open the sqlite database located at <i>dbpath</i> instead of <i>/var/lib/nfs/nfsdcld/main.sqlite</i>. This is mainly for testing purposes.</dd>
</dl> <h3>Options specific to the downgrade-schema sub-command</h3>
<dl> 
<dt><b>-v </b><i>to-version</i>, <b>--version </b><i>to-version</i></dt> 
<dd>The schema version to downgrade to. Currently the schema can only be downgraded to version 3.</dd>
</dl> <h3>Options specific to the print sub-command</h3>
<dl> 
<dt><b>-s, --summary</b></dt> 
<dd>Do not list the clients in the reboot epoch tables in the output.</dd>
</dl> <h2>NOTES</h2>
<p>The <b>nfsdclddb</b> command will not allow the <b>fix-table-names</b> or <b>downgrade-schema</b> subcommands to be used if <b>nfsdcld</b>(8) is running.</p> <h2>FILES</h2>
<dl> 
<dt><b>/var/lib/nfs/nfsdcld/main.sqlite</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>nfsdcld</b>(8)</p> <h2>AUTHOR</h2>
<p>Scott Mayhew &lt;smayhew@redhat.com&gt;</p>
