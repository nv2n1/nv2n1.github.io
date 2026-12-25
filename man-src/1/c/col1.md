---
title: "col1(1)"
name: "col1"
section: "1"
letter: "c"
url: "/docs/linux/man/1-col1/"
description: "col1 .. col9, NF – awk and print a column (based on the name of the program, 1-9)"
---

<p>col1 .. col9, NF – awk and print a column (based on the name of the program, 1-9)</p>
 <h2>SYNOPSIS</h2>
<pre><code>col1 [SEPARATOR]</code></pre><h2>DESCRIPTION</h2>
<p><b>col1</b> is a simple script that conveniently splits and prints a given column, where the column to print is the name of the script program you're running (col1-col9). col2-col9 are symlinks to col1; their behavior simply changes based on the name called.</p>
<p><b>NF</b> can be used to print the last field.</p>
<p>The program takes one optional argument, the input field separator (whitespace, by default).</p>
 <h2>EXAMPLES</h2>
<p>Rather than: <br/> mount | awk '{print $3}'</p>
<p>Try: <br/> mount | col3</p>
<p>Instead of: <br/> cat /etc/passwd | awk -F&quot;:&quot; '{print $7}'</p>
<p>You can just do: <br/> cat /etc/passwd | col7 :</p>
<p>Or <br/> cat /etc/passwd | NF :</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-awk/">awk</a></b>(1)<b></b></p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
