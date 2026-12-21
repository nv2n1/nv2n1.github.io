---
title: "mandb(8)"
name: "mandb"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandb/"
description: "mandb – create or update the manual page index caches"
---

<p>mandb – create or update the manual page index caches</p> <h2>SYNOPSIS</h2>
<pre><code>mandb [-dqsucpt?V] [-C file]
    [manpath]
  
  mandb [-dqsut] [-C file] -f
    filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mandb</b> is used to initialise or manually update <b>index</b> database caches. The caches contain information relevant to the current state of the manual page system and the information stored within them is used by the man-db utilities to enhance their speed and functionality.</p>
<p>When creating or updating an <b>index</b>, <b>mandb</b> will warn of bad ROFF .so requests, bogus manual page filenames and manual pages from which the <b>whatis</b> cannot be parsed.</p>
<p>Supplying <b>mandb</b> with an optional colon-delimited path will override the internal system manual page hierarchy search path, determined from information found within the man-db configuration file.</p> <h2>DATABASE CACHES</h2>
<p><b>mandb</b> can be compiled with support for any one of the following database types.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Name</td> <td>Async</td> <td>Filename</td> </tr> <tr> <td>Berkeley db</td> <td>Yes</td> <td><i>index.bt</i></td> </tr> <tr> <td>GNU gdbm</td> <td>Yes</td> <td><i>index.db</i></td> </tr> <tr> <td>UNIX ndbm</td> <td>No</td> <td><i>index.(dir|pag)</i></td> </tr>
</table>
<p>Those database types that support asynchronous updates provide enhanced speed at the cost of possible corruption in the event of unusual termination. In an unusual case where this has occurred, it may be necessary to rerun <b>mandb</b> with the <b>-c</b> option to re-create the databases from scratch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Produce no warnings.</dd> 
<dt><b>-s</b>, <b>--no-straycats</b></dt> 
<dd>Do not spend time looking for or adding information to the databases regarding stray cats.</dd> 
<dt><b>-p</b>, <b>--no-purge</b></dt> 
<dd>Do not spend time checking for deleted manual pages and purging them from the databases.</dd> 
<dt><b>-c</b>, <b>--create</b></dt> 
<dd>By default, <b>mandb</b> will try to update any previously created databases. If a database does not exist, it will create it. This option forces <b>mandb</b> to delete previous databases and re-create them from scratch, and implies <b>--no-purge.</b> This may be necessary if a database becomes corrupt or if a new database storage scheme is introduced in the future.</dd> 
<dt><b>-u</b>, <b>--user-db</b></dt> 
<dd>Create user databases only, even with write permissions necessary to create system databases.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Perform correctness checks on manual pages in the hierarchy search path. With this option, <b>mandb</b> will not alter existing databases.</dd> 
<dt><b>-f</b>, <b>--filename</b></dt> 
<dd>Update only the entries for the given filename. This option is not for general use; it is used internally by <b>man</b> when it has been compiled with the <b>MAN_DB_UPDATES</b> option and finds that a page is out of date. It implies <b>-p</b> and disables <b>-c</b> and <b>-s</b>.</dd> 
<dt><b>-C </b><i>file</i><b>, <b>--config-file=</b></b><i><b>file</b></i></dt> 
<dd>Use this user configuration file rather than the default of <i>~/.manpath</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message, then exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version, then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Usage, syntax, or configuration file error.</dd> 
<dt><b>2</b></dt> 
<dd>Operational error.</dd> 
<dt><b>3</b></dt> 
<dd>A child process failed.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following warning messages can be emitted during database building.</p>
<dl> 
<dt><b>&lt;filename&gt;: whatis parse for page(sec) failed</b></dt> 
<dd>An attempt to extract whatis line(s) from the given &lt;filename&gt; failed. This is usually due to a poorly written manual page, but if many such messages are emitted it is likely that the system contains non-standard manual pages which are incompatible with the man-db whatis parser. See the <b>WHATIS PARSING</b> section in <b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1) for more information.</dd> 
<dt><b>&lt;filename&gt;: is a dangling symlink</b></dt> 
<dd>&lt;filename&gt; does not exist but is referenced by a symbolic link. Further diagnostics are usually emitted to identify the &lt;filename&gt; of the offending link.</dd> 
<dt><b>&lt;filename&gt;: bad symlink or ROFF `.so' request</b></dt> 
<dd>&lt;filename&gt; is either a symbolic link to, or contains a ROFF include request to, a non existent file.</dd> 
<dt><b>&lt;filename&gt;: ignoring bogus filename</b></dt> 
<dd>The &lt;filename&gt; may or may not be a valid manual page but its name is invalid. This is usually due to a manual page with sectional extension &lt;x&gt; being put in manual page section &lt;y&gt;.</dd> 
<dt><b>&lt;filename_mask&gt;: competing extensions</b></dt> 
<dd>The wildcard &lt;filename_mask&gt; is not unique. This is usually caused by the existence of both a compressed and uncompressed version of the same manual page. All but the most recent are ignored.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/manpath.config</i></dt> 
<dd>man-db configuration file.</dd> 
<dt><i>/var/cache/man/index.(bt|db|dir|pag)</i></dt> 
<dd>An FHS compliant global <i>index</i> database cache.</dd>
</dl>
<p>Older locations for the database cache included:</p>
<dl> 
<dt><i>/usr/man/index.(bt|db|dir|pag)</i></dt> 
<dd>A traditional global <i>index</i> database cache.</dd> 
<dt><i>/var/catman/index.(bt|db|dir|pag)</i></dt> 
<dd>An alternate or FSSTND compliant global <i>index</i> database cache.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/5-manpath/">manpath</a></b>(5), <b><a href="/docs/linux/man/8-catman/">catman</a></b>(8)</p>
<p>The <b>WHATIS PARSING</b> section formerly in this manual page is now part of <b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1).</p> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
