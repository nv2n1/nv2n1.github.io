---
title: "mariadb-myisam_ftdump(1)"
name: "mariadb-myisam_ftdump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-myisam_ftdump/"
description: "myisam_ftdump – display full-text index information"
---

<p>myisam_ftdump – display full-text index information</p> <h2>SYNOPSIS</h2>
<pre><code>myisam_ftdump [options] tbl_name index_num</code></pre><h2>DESCRIPTION</h2>
<p><b>myisam_ftdump</b> displays information about FULLTEXT indexes in MyISAM tables. It reads the MyISAM index file directly, so it must be run on the server host where the table is located. Before using <b>myisam_ftdump</b>, be sure to issue a FLUSH TABLES statement first if the server is running.</p>
<p><b>myisam_ftdump</b> scans and dumps the entire index, which is not particularly fast. On the other hand, the distribution of words changes infrequently, so it need not be run often.</p>
<p>Invoke <b>myisam_ftdump</b> like this:</p>
 <pre>shell&gt; <b>myisam_ftdump [</b><b></b><i>options</i><b>] </b><b></b><i>tbl_name</i><b> </b><b></b><i>index_num</i></pre> <p>The <i>tbl_name</i> argument should be the name of a MyISAM table. You can also specify a table by naming its index file (the file with the .MYI suffix). If you do not invoke <b>myisam_ftdump</b> in the directory where the table files are located, the table or index file name must be preceded by the path name to the table's database directory. Index numbers begin with 0.</p>
<p>Example: Suppose that the test database contains a table named mytexttablel that has the following definition:</p>
 <pre>CREATE TABLE mytexttable
(
  id   INT NOT NULL,
  txt  TEXT NOT NULL,
  PRIMARY KEY (id),
  FULLTEXT (txt)
);</pre> <p>The index on id is index 0 and the FULLTEXT index on txt is index 1. If your working directory is the test database directory, invoke <b>myisam_ftdump</b> as follows:</p>
 <pre>shell&gt; <b>myisam_ftdump mytexttable 1</b></pre> <p>If the path name to the test database directory is /usr/local/mysql/data/test, you can also specify the table name argument using that path name. This is useful if you do not invoke <b>myisam_ftdump</b> in the database directory:</p>
 <pre>shell&gt; <b>myisam_ftdump /usr/local/mysql/data/test/mytexttable 1</b></pre> <p>You can use <b>myisam_ftdump</b> to generate a list of index entries in order of frequency of occurrence like this:</p>
 <pre>shell&gt; <b>myisam_ftdump -c mytexttable 1 | sort -r</b></pre> <p><b>myisam_ftdump</b> supports the following options:</p>

<p>•<b>--help</b>, <b>-h</b> <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--count</b>, <b>-c</b></p><p>Calculate per-word statistics (counts and global weights).</p> 
<p>•<b>--dump</b>, <b>-d</b></p><p>Dump the index, including data offsets and word weights.</p> 
<p>•<b>--length</b>, <b>-l</b></p><p>Report the length distribution.</p> 
<p>•<b>--stats</b>, <b>-s</b></p><p>Report global index statistics. This is the default operation if no other operation is specified.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more output about what the program does.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
