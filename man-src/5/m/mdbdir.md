---
title: "mdbDir(5)"
name: "mdbdir"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbdir/"
description: "mdbDir – List of data in a database directory."
---

<p>mdbDir – List of data in a database directory.</p>
 <h2>DESCRIPTION</h2>
<p>The m17n library loads a list of definitions of data of the m17n database from files of name 'mdb.dir' in each database directory at initialization time. The plist format of this file is as follows:</p>

<pre>MDB-DIR ::= DEFINITION *
DEFINITION ::= '(' TAG0 [ TAG1 [ TAG2 [ TAG3 ] ] ] FILE [ VERSION ]')'
TAGn ::= SYMBOL
FILE ::= MTEXT
VERSION ::= MTEXT</pre>
<p>If TAG0 is neither `charset' nor `char-table', and TAGn (n &gt; 0) is a symbol `*', FILE can contain a wildcard charater, and all files matching FILE accoding to the rules used by the shell are the target of database files. In that case, each file must contain SELF-DEFINITION which is a plist element providing the actual TAGn values by the form:</p>

<pre>SELF-DEFINITION ::= '(' TAG0 TAG1 TAG2 TAG3 [ VERSION ] ')'</pre>
<p>For instance, if a database directory contains these files:</p>

<pre>zh-py.mim:
(input-method zh py)
ko-han2.mim:
(input-method ko han2)</pre>
<p>these lines in 'mdb.dir':</p>

<pre>(input-method zh py &quot;zh-py.mim&quot;)
(input-method ko han2 &quot;ko-han2.mim&quot;)</pre>
<p>can be shortened to this single line:</p>

<pre>(input-method * &quot;*.mim&quot;)</pre>
<p>VERSION is a required version number of the m17n library. The format is 'XX.YY.ZZ' where XX is a major version number, YY is a minor version number, and ZZ is a patch level.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
