---
title: "mariadb-fix-extensions(1)"
name: "mariadb-fix-extensions"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-fix-extensions/"
description: "mariadb-fix-extensions – normalize table file name extensions (mariadb-fix-extensions is now a symlink to mariadb-fix-extensions)"
---

<p>mariadb-fix-extensions – normalize table file name extensions (mariadb-fix-extensions is now a symlink to mariadb-fix-extensions)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-fix-extensions data_dir</code></pre><h2>DESCRIPTION</h2>
<p>This script is deprecated and will be removed in a later release.</p>
<p><b>mariadb-fix-extensions</b> converts the extensions for MyISAM (or ISAM) table files to their canonical forms. It looks for files with extensions matching any lettercase variant of .frm, .myd, .myi, .isd, and .ism and renames them to have extensions of .frm, .MYD, .MYI, .ISD, and .ISM, respectively. This can be useful after transferring the files from a system with case-insensitive file names (such as Windows) to a system with case-sensitive file names.</p>
<p>Invoke <b>mariadb-fix-extensions</b> like this, where <i>data_dir</i> is the path name to the MariaDB data directory.</p>
 <pre>shell&gt; <b>mariadb-fix-extensions </b><b></b><i>data_dir</i></pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
