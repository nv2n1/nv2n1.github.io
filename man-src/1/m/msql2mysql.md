---

title: "msql2mysql(1)"
name: "msql2mysql"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msql2mysql/"
description: "msql2mysql – convert mSQL programs for use with MariaDB"
---

<p>msql2mysql – convert mSQL programs for use with MariaDB</p> <h2>SYNOPSIS</h2>
<pre><code>msql2mysqlC-source-file ...</code></pre><h2>DESCRIPTION</h2>
<p>Initially, the MySQL C API was developed to be very similar to that for the mSQL database system. Because of this, mSQL programs often can be converted relatively easily for use with MariaDB by changing the names of the C API functions.</p>
<p>The <b>msql2mysql</b> utility performs the conversion of mSQL C API function calls to their MariaDB equivalents. <b>msql2mysql</b> converts the input file in place, so make a copy of the original before converting it. For example, use <b>msql2mysql</b> like this:</p>
 <pre>shell&gt; <b>cp client-prog.c client-prog.c.orig</b>
shell&gt; <b>msql2mysql client-prog.c</b>
client-prog.c converted</pre> <p>Then examine client-prog.c and make any post-conversion revisions that may be necessary.</p>
<p><b>msql2mysql</b> uses the <b>replace</b> utility to make the function name substitutions. See <b><a href="/docs/linux/man/1-replace/">replace</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
