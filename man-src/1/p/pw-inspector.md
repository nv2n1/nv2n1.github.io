---

title: "pw-inspector(1)"
name: "pw-inspector"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-inspector/"
description: "pw-inspector – A tool to reduce the password list"
---

<p>pw-inspector – A tool to reduce the password list</p> <h2>SYNOPSIS</h2>
<pre><code>pw-inspector [-i FILE] [-o FILE] [-m MINLEN] [-M MAXLEN] [-c MINSETS] -l -u -n -p -s</code></pre><h2>DESCRIPTION</h2>
<p>PW-Inspector reads passwords in and prints those which meet the requirements. The return code is the number of valid passwords found, 0 if none was found. Use for security: check passwords, if 0 is returned, reject password choice. Use for hacking: trim your dictionary file to the pw requirements of the target. Usage only allowed for legal purposes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i FILE</b></dt> 
<dd>file to read passwords from (default: stdin)</dd> 
<dt><b>-o FILE</b></dt> 
<dd>file to write valid passwords to (default: stdout)</dd> 
<dt><b>-m MINLEN</b></dt> 
<dd>minimum length of a valid password</dd> 
<dt><b>-M MAXLEN</b></dt> 
<dd>maximum length of a valid password</dd> 
<dt><b>-c MINSETS</b></dt> 
<dd>the minimum number of sets required (default: all given)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SETS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>lowcase characters (a,b,c,d, etc.)</dd> 
<dt><b>-u</b></dt> 
<dd>upcase characters (A,B,C,D, etc.)</dd> 
<dt><b>-n</b></dt> 
<dd>numbers (1,2,3,4, etc.)</dd> 
<dt><b>-p</b></dt> 
<dd>printable characters (which are not -l/-n/-n, e.g. $,!,/,(,*, etc.)</dd> 
<dt><b> -s</b></dt> 
<dd>special characters - all others not withint the sets above</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hydra/">hydra</a></b>(1), <b><a href="/docs/linux/man/1-xhydra/">xhydra</a></b>(1).</p> <h2>AUTHOR</h2>
<p>hydra was written by van Hauser / THC &lt;vh@thc.org&gt; and co-maintained by David Maciejak &lt;david.maciejak@gmail.com&gt;.</p>
<p>This manual page was written by Daniel Echeverry &lt;epsilon77@gmail.com&gt;, for the Debian project (and may be used by others).</p>
