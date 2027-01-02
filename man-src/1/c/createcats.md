---
title: "createcats(1)"
name: "createcats"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createcats/"
description: "createcats – create epgsearchcats.conf from the VDR's EPG data"
---

<p>createcats – create epgsearchcats.conf from the VDR's EPG data</p> <h2>SYNOPSIS</h2>
<pre><code>createcats [OPTIONS] /path_to/epg.data</code></pre><h2>DESCRIPTION</h2>
<p>This tool is delivered with the EPGSearch plugin and should exist in the plugin's source directory after compilation. It helps creating the file <i>epgsearchcats.conf</i> from the VDR's EPG data if the samples in the directory <i>conf</i> won't fit the needs.</p>
<p>When called with:</p>

<pre>    createcats /path_to/epg.data
</pre>
<p><i>createcats</i> takes the VDR's file <i>epg.data</i> as argument and scans it for suitable EPG information. Such information is a tuple of category name and a corresponding value, like 'Genre: Movie', located at the beginning of a line. Line breaks within <i>epg.data</i> are encoded by '|' characters.</p>
<p>The output is a file <i>epgsearchcats.conf</i> that should be copied to the plugin's configuration directory. Before productive use, some customizing may be necessary, because not all findings in the file will be suitable as extended EPG information.</p> <h2>OPTIONS</h2>
<p>The full set of arguments comprises:</p>
<dl> 
<dt><b>−h</b>, <b>−−help</b></dt> 
<dd>Print a concise help.</dd> 
<dt><b>−l</b> <i>N</i>, <b>−−maxlength</b>=<i>N</i></dt> 
<dd>The maximum length of a text to be accepted as a category value. <p>If the length of a value is greater than <i>N</i>, this value will not become part of the list of values.</p> </dd> 
<dt><b>−m</b> <i>N</i>, <b>−−minappearance</b>=<i>N</i></dt> 
<dd>The minimum number of occurrences for a category be accepted. <p>The tool counts how often a category is used in the current EPG data. If this is less than <i>N</i>, this category will not become part of the resulting <i>epgsearchcats.conf</i>.</p> </dd> 
<dt><b>−v</b> <i>N</i>, <b>−−maxvalues</b>=<i>N</i></dt> 
<dd>Values of a category are omitted if they exceed this number. <p>If the number of distinct values for a category is greater than <i>N</i>, no list of values will be created for this category. As a consequence, the category will be represented by a string item that can be filled with arbitrary text. Otherwise, the category will be represented by a menu item for selecting values from the category's list.</p> </dd>
</dl>
<p><b>Hint:</b> Results are best if the current EPG data is as large as possible. When downloading EPG data from an external EPG provider, the EPG should be updated before running <i>createcats</i>.</p> <h2>AUTHORS (man pages)</h2>
<p>Originally provided by Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;.</p>
<p>Revised and adapted to recent plugin features by the current maintainers.</p> <h2>PROJECT SITE</h2>
<p>The plugin is maintained as GitHub project:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/&gt;</p> <h2>REPORTING BUGS</h2>
<p>Issues can be reported, and features be suggested, through the project's bug tracker:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/issues/&gt;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2004-2010 Christian Wieninger</p>
<p>Copyright © 2011-2025 TomJoad (VDR-Portal), et al.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA Or, point your browser to &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;</p>
<p>The original author can be reached via cwieninger@gmx.de.</p>
<p>Current maintainers can be reached via the project's GitHub site (see above).</p>
<p>The MD5 code has been derived from the MD5 Message-Digest Algorithm of RSA Data Security, Inc.</p> <h2>SEE ALSO</h2>
<p><b>epgsearch</b>(1), <b>epgsearch</b>(4), <b>epgsearchcats.conf</b>(5)</p>
