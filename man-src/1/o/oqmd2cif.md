---
title: "oqmd2cif(1)"
name: "oqmd2cif"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oqmd2cif/"
description: "oqmd2cif – retrieve structures from the Open Quantum Materials Database and write them out in CIF format."
---

<p>oqmd2cif – retrieve structures from the Open Quantum Materials Database and write them out in CIF format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>oqmd2cif --options structure1_id structure*_id</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve structures from the Open Quantum Materials Database and write them out in CIF format.</p>
 <h2>OPTIONS</h2>
<p>-L, --limit 10, --limit 1000,10 <br/> Add the limit clause to the structure query statement <br/> (default: all structures are output from the database).</p>

<p>-L-, --no-limit <br/> Remove any previously set query limits.</p>

<p>-F, --float-format &quot;%15.12f&quot; <br/> Specify format to print out floating point numbers.</p>

<p>-A, --atom-format &quot;%15.12f&quot; <br/> Specify format to print out floating point numbers <br/> for unit cell parameters.</p>

<p>-C, --cell-format &quot;%15.12f&quot; <br/> Specify format to print out floating point numbers <br/> for atomic coordinates.</p>

<p>--platform 'SQLite' <br/> Use the SQL database platform 'SQLite' to query <br/> structures (default: 'mysql').</p>

<p>-d, --database cod <br/> Use database &quot;cod&quot; to query for structures.</p>

<p>-h, --host www.crystallography.net</p>
<p>-s, --server www.crystallography.net <br/> Query COD database on the host 'www.crystallography.net'.</p>

<p>-l, --localhost <br/> Use database server on the localhost to query the COD <br/> database.</p>

<p>-p, --port 3306 <br/> Use the specified port to query structures <br/> (default: 3306).</p>

<p>-t, --table data <br/> Use SQL table &quot;data&quot; to query for structures.</p>

<p>-u, --user reader <br/> Use user name &quot;reader&quot; to access the COD database. <br/> This user should have at least the SELECT privilege, <br/> i.e. should be able to read the COD database, without <br/> supplying a password.</p>

<p>--password <br/> Use the specified password to connect (default: '').</p>

<p>--debug, --no-debug <br/> Switch on or off debug printouts.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report oqmd2cif bugs using e-mail: cod-bugs@ibt.lt</p>
