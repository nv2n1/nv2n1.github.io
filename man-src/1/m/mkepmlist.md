---
title: "mkepmlist(1)"
name: "mkepmlist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkepmlist/"
description: "mkepmlist – make an epm list file from a directory."
---

<p>mkepmlist – make an epm list file from a directory.</p> <h2>SYNOPSIS</h2>
<pre><code>mkepmlist [ -g group ] [ -u user ] [ --prefix directory ] directory [ ... directory ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkepmlist (1)</b> recursively generates file list entries for files, links, and directories. The file list is send to the standard output.</p> <h2>OPTIONS</h2>
<p><b>mkepmlist</b> supports the following options:</p>
<dl> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Overrides the group ownership of the files in the specified directories with the specified group name.</dd> 
<dt><b>-u </b><i>user</i></dt> 
<dd>Overrides the user ownership of the files in the specified directories with the specified user name.</dd> 
<dt><b>--prefix </b><i>directory</i></dt> 
<dd>Adds the specified directory to the destination path. For example, if you installed files to &quot;/opt/foo&quot; and wanted to build a distribution that installed the files in &quot;/usr/local&quot;, the following command would generate a file list that is installed in &quot;/usr/local&quot;: <pre>     mkepmlist --prefix=/usr/local /opt/foo &gt;foo.list</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>epm</b>(1), <b>epminstall</b>(1), <b>epm.list</b>(5).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
