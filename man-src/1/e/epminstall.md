---
title: "epminstall(1)"
name: "epminstall"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epminstall/"
description: "epminstall – add a directory, file, or symlink to a list file."
---

<p>epminstall – add a directory, file, or symlink to a list file.</p> <h2>SYNOPSIS</h2>
<pre><code>epminstall [ options ] file1 file2 ... fileN directory
epminstall [ options ] file1 file2
epminstall [ options ] -d directory1 directory2 ... directoryN</code></pre><h2>DESCRIPTION</h2>
<p><b>epminstall</b> adds or replaces a directory, file, or symlink in a list file. The default list file is &quot;epm.list&quot; and can be overridden using the <i>EPMLIST</i> environment variable or the <i>--list-file</i> option.</p>
<p>Entries are either added to the end of the list file or replaced in-line. Comments, directives, and variable declarations in the list file are preserved.</p> <h2>OPTIONS</h2>
<p><b>epminstall</b> recognizes the standard Berkeley <b>install</b>(8) command options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Make a backup of existing files (ignored, default for <b>epm</b>.)</dd> 
<dt><b>-c</b></dt> 
<dd>BSD old compatibility mode (ignored.)</dd> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Set the group owner of the file or directory to <i>group</i>. The default group is &quot;sys&quot;.</dd> 
<dt><b>-m </b><i>mode</i></dt> 
<dd>Set the permissions of the file or directory to <i>mode</i>. The default permissions are 0755 for directories and executable files and 0644 for non-executable files.</dd> 
<dt><b>-o </b><i>owner</i></dt> 
<dd>Set the owner of the file or directory to <i>owner</i>. The default owner is &quot;root&quot;.</dd> 
<dt><b>-s</b></dt> 
<dd>Strip the files (ignored, default for <b>epm</b>.)</dd> 
<dt><b>--list-file </b><i>filename.list</i></dt> 
<dd>Specify the list file to update.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>epm(1),</b> <b>mkepmlist(1),</b> <b>epm.list</b>(5).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
