---

title: "ltdbtool(1)"
name: "ltdbtool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltdbtool/"
description: "ltdbtool – manipulate CTDB's local TDB files"
---

<p>ltdbtool – manipulate CTDB's local TDB files</p> <h2>SYNOPSIS</h2>
<pre><code>ltdbtool [OPTION...] {COMMAND} [COMMAND-ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>ltdbtool is a utility to manipulate CTDB's local TDB databases (LTDBs) without connecting to a CTDB daemon.</p>
<p>It can be used to:</p>

<p>•dump the contents of a LTDB, optionally printing the CTDB record header information,</p>

<p>•convert between an LTDB and a non-clustered tdb by adding or removing CTDB headers and</p>

<p>•convert between 64 and 32 bit LTDBs where the CTDB record headers differ by 4 bytes of padding.</p> <h2>OPTIONS</h2>
<p>-e</p>
<p>Dump empty records. These are normally excluded.</p>
<p>-p</p>
<p>Dump with header information, similar to &quot;ctdb catdb&quot;.</p>
<p>-s {0 | 32 | 64}</p>
<p>Specify how to determine the CTDB record header size for the input database:</p><p>0</p>
<p>no CTDB header</p>
<p>32</p>
<p>CTDB header size of a 32 bit system (20 bytes)</p>
<p>64</p>
<p>CTDB header size of a 64 bit system (24 bytes)</p>
<p>The default is 32 or 64 depending on the system architecture.</p> <p>-o {0 | 32 | 64}</p>
<p>Specify how to determine the CTDB record header size for the output database, see -s.</p>
<p>-S <i>SIZE</i></p>
<p>Explicitly specify the CTDB record header SIZE of the input database in bytes.</p>
<p>-O <i>SIZE</i></p>
<p>Explicitly specify the CTDB record header SIZE for the output database in bytes.</p>
<p>-h</p>
<p>Print help text.</p> <h2>COMMANDS</h2>
<p>help</p>
<p>Print help text.</p>
<p>dump <i>IDB</i></p>
<p>Dump the contents of an LTDB input file IDB to standard output in a human-readable format.</p>
<p>convert <i>IDB</i> <i>ODB</i></p>
<p>Copy an LTDB input file IDB to output file ODB, optionally adding or removing CTDB headers.</p> <h2>EXAMPLES</h2>
<p>Print a local tdb in &quot;tdbdump&quot; style:</p>
 <pre>      ltdbtool dump idmap2.tdb.0
    </pre> <p>Print a local tdb with header information similar to &quot;ctdb catdb&quot;:</p>
 <pre>      ltdbtool dump -p idmap2.tdb.0
    </pre> <p>Strip the CTDB headers from records:</p>
 <pre>      ltdbtool convert -o0 idmap2.tdb.0 idmap.tdb
    </pre> <p>Strip 64 bit CTDB headers from records, running on i386:</p>
 <pre>      ltdbtool convert -s64 -o0 idmap2.tdb.0 idmap.tdb
    </pre> <p>Strip the CTDB headers from records by piping through tdbrestore:</p>
 <pre>      ltdbtool dump idmap2.tdb.0 | tdbrestore idmap.tdb
    </pre> <p>Convert a local tdb from a 64 bit system for usage on a 32 bit system:</p>
 <pre>      ltdbtool convert -s64 -o32 idmap2.tdb.0 idmap2.tdb.1
    </pre> <p>Add a default header:</p>
 <pre>      ltdbtool convert -s0 idmap.tdb idmap2.tdb.0
    </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdb/">ctdb</a></b>(1), <b>tdbdump</b>(1), <b>tdbrestore</b>(1), <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Gregor Beck</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Gregor Beck, Michael Adam <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
