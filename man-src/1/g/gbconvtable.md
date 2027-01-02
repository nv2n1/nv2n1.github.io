---
title: "gbconvtable(1)"
name: "gbconvtable"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbconvtable/"
description: "gbconvtable – Replace keys with values"
---

<p>gbconvtable – Replace keys with values</p> <h2>SYNOPSIS</h2>
<pre><code>gbconvtable [options]</code></pre><h2>DESCRIPTION</h2>
<p>Replace keys with values at a given position of the input file. The name of the dictionary file is provided on the command line with the option 'dictfile'. It is a simple text file organized in two columns. The first column contains the keys and the second column the respective values. Obviously the values can be equal, but the keys should be all different. Data are read from standard input and all fields at position 'pos' are considered keys of the provided dictionary and replaced with the associated keys. If 'pos' is not specified it is assumed equal to 1. If 'pos' is larger than the number of fields, no replacement takes place. If the option 'force' is not set, only those fields which appears as keys in the dictionary file are replaced.</p> <h2>OPTIONS</h2>
<p><b>-d</b> name of the dictionary file</p>
<p><b>-c</b> position of the column of keys to be replaced</p>
<p><b>-f</b> forced look-up: substitute provided string for non defined keys</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>gbconvtable -d dict_file -c 3 -f 'none' &lt; input_file</dd>
</dl>
<p>This program requires awk or gawk.</p> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2015 Giulio Bottazzi</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
