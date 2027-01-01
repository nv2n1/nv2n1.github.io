---

title: "write-mime-multipart(1)"
name: "write-mime-multipart"
section: "1"
letter: "w"
url: "/docs/linux/man/1-write-mime-multipart/"
description: "write-mime-multipart – utility for creating mime-multipart files, likely for use via user data and cloud-init."
---

<p><b>write-mime-multipart</b> - utility for creating mime-multipart files, likely for use via user data and cloud-init.</p>
 <h2>SYNOPSIS</h2>
<pre><code>write-mime-multipart [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program is intended to help write data that can be consumed by cloud-init. cloud-init reads mime multipart as user-data.</p>

<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Show usage message  </dd> 
<dt><b>-o | --output FILE</b></dt> 
<dd>write output to FILE [default is stdout]  </dd> 
<dt><b>-z | --gzip</b></dt> 
<dd>compress output with gzip  </dd> 
<dt><b>-d | --default DEFTYPE</b></dt> 
<dd>if not provided assume mime-type of DEFTYPE [default is 'text/plain']  </dd> 
<dt><b>--delim DELIM</b></dt> 
<dd>use delimiter DELIM [default is ':']  </dd>
</dl> <h2>EXAMPLES</h2><p> write-mime-multipart --gzip --output=combined-userdata.txt boothook.txt:text/cloud-boothook include-file.txt:text/x-include-url</p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Scott Moser &lt;scott.moser@canonical.com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
