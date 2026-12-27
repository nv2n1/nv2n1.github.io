---
title: "mariadb-innochecksum(1)"
name: "mariadb-innochecksum"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-innochecksum/"
description: "innochecksum – offline InnoDB file checksum utility"
---

<p>innochecksum – offline InnoDB file checksum utility</p> <h2>SYNOPSIS</h2>
<pre><code>innochecksum [options] file_name</code></pre><h2>DESCRIPTION</h2>
<p><b>innochecksum</b> prints checksums for InnoDB files. This tool reads an InnoDB tablespace file, calculates the checksum for each page, compares the calculated checksum to the stored checksum, and reports mismatches, which indicate damaged pages. It was originally developed to speed up verifying the integrity of tablespace files after power outages but can also be used after file copies. Because checksum mismatches will cause InnoDB to deliberately shut down a running server, it can be preferable to use this tool rather than waiting for a server in production usage to encounter the damaged pages.</p>
<p><b>innochecksum</b> cannot be used on tablespace files that the server already has open. For such files, you should use CHECK TABLE to check tables within the tablespace.</p>
<p>If checksum mismatches are found, you would normally restore the tablespace from backup or start the server and attempt to use <b>mariadb-dump</b> to make a backup of the tables within the tablespace.</p>
<p>Invoke <b>innochecksum</b> like this:</p>
 <pre>shell&gt; <b>innochecksum [</b><b></b><i>options</i><b>] </b><b></b><i>file_name</i></pre> <p><b>innochecksum</b> supports the following options. For options that refer to page numbers, the numbers are zero-based.</p>

<p>•<b>-?, --help</b></p><p>Displays help and exits.</p> 
<p>•<b>-a </b><b></b><i>num</i><b>, --allow-mismatches=#</b></p><p>Maximum checksum mismatch allowed before innochecksum terminates. Defaults to 0, which terminates on the first mismatch.</p> 
<p>•<b>-c, --count</b></p><p>Print a count of the number of pages in the file.</p> 
<p>•<b>-e </b><b></b><i>num</i><b>, --end-page=#</b></p><p>End at this page number.</p> 
<p>•<b>-i, --per-page-details</b></p><p>Print out per-page detail information.</p> 
<p>•<b>-I, --info</b></p><p>Synonym for <b>--help</b>.</p> 
<p>•<b>-f, --leaf</b></p><p>Examine leaf index pages.</p> 
<p>•<b>-l </b><b></b><i>fn</i><b>, --log=fn</b></p><p>Log output to the specified filename, fn.</p> 
<p>•<b>-m </b><b></b><i>num</i><b>, --merge=#</b></p><p>Leaf page count if merge given number of consecutive pages.</p> 
<p>•<b>-n, --no-check</b></p><p>Ignore the checksum verification. Until MariaDB 10.6, must be used with the --write option.</p> 
<p>•<b>-p </b><b></b><i>num</i><b>, --page-num=#</b></p><p>Check only this page number.</p> 
<p>•<b>-D </b><b></b><i>name</i><b>, --page-type-dump=name</b></p><p>Dump the page type info for each page in a tablespace.</p> 
<p>•<b>-S, --page-type-summary</b></p><p>Display a count of each page type in a tablespace.</p> 
<p>•<b>-s </b><b></b><i>num</i><b>, --start-page</b></p><p>Start at this page number.</p> 
<p>•<b>-u, --skip-corrupt</b></p><p>Skip corrupt pages.</p> 
<p>•<b>-C </b><b></b><i>name</i><b>, --strict-check=name</b></p><p>Specify the strict checksum algorithm. One of: crc32, innodb, none. If not specified, validates against innodb, crc32 and none. Removed in MariaDB 10.6.</p> 
<p>•<b>-w </b><b></b><i>name</i><b>, --write=name</b></p><p>Rewrite the checksum algorithm. One of crc32, innodb, none. An exclusive lock is obtained during use. Use in conjunction with the -no-check option to rewrite an invalid checksum. Removed in MariaDB 10.6.</p> 
<p>•<b>-v, --verbose</b></p><p>Verbose mode; print a progress indicator every five seconds.</p> 
<p>•<b>-V, --version</b></p><p>Displays version information and exits.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
