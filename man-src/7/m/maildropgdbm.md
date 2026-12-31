---
title: "maildropgdbm(7)"
name: "maildropgdbm"
section: "7"
letter: "m"
url: "/docs/linux/man/7-maildropgdbm/"
description: "maildropgdbm – GDBM/DB support in maildrop"
---

<p>maildropgdbm – GDBM/DB support in maildrop</p> <h2>SYNOPSIS</h2>
<pre><code>gdbmopen(filename, mode)
gdbmclose
gdbmfetch(key [,default])
gdbmstore(key,value)</code></pre><h2>DESCRIPTION</h2>
<p>The gdbm family of functions provides access to the GDBM library - a library of routines that manage simple database files. The library provides a way of quickly storing and looking up key/data pairs.</p>
<p>GDBM support in <b>maildrop</b> is optional, and may not be available to you.</p>
<p>GDBM support in <b>maildrop</b> can optionally be implemented using the DB library. This option is selected by the system administrator. If this is the case, these functions still work exactly as described below, except that they will operate on DB hash files, instead of GDBM files.</p>
<p>To see whether GDBM or DB support is used, run the command &quot;<b>maildrop -v&quot;</b>.</p>
<p>GDBM support is minimal, and simplistic. A filter file may have only one gdbm file open at the same time. However, the filter file can close the current gdbm file, and open another one. If another filter file is included using the include statement, the included filter file may open its own, separate, gdbm file.</p>
<p>A GDBM file contains a list of key/value pairs. All keys in the GDBM file are unique. After storing an arbitrary key/value pair in the GDBM file, the value associated with the given key can be quickly located and retrieved.</p> <h3>gdbmclose - close gdbm file</h3> <pre>gdbmclose</pre> <p>This function closes the current GDBM file.</p> <h3>gdbmfetch - retrieve data</h3> <pre>gdbmfetch (<i>key</i> [, <i>options</i>] [, <i>default</i>])</pre> <p>This function retrieves the data for the given key. <i>key</i> is the key to retrieve. The <b>gdbmfetch</b> function returns the data associated with this key. If the key does not exist in the GDBM file, <b>gdbmfetch</b> returns the <b>default</b> argument. If the <b>default</b> argument is not specified, <b>gdbmfetch</b> returns empty text. Please note that the <b>default</b> argument is not actually evaluated unless the key does not exist in the GDBM file.</p>
<p>The <i>options</i> argument specifies additional <b>maildrop</b> value-added features. The following functionality is not available in the GDBM library, but is rather provided by <b>maildrop</b>.</p>
<p>If the <i>options</i> argument is set to &quot;D&quot;, and the key could not be found in the GDBM database, and the key is of the form &quot;user@domain&quot;, <b>maildrop</b> will then attempt to look up the key &quot;user@&quot;. If that key is also not found, <b>maildrop</b> finally looks up the key &quot;domain&quot;.</p>
<p>If &quot;domain&quot; is also not found, and domain is of the form &quot;a.b.c.d.tld&quot; (with variable number of period-separated sections), <b>maildrop</b> then attempts to look up the key &quot;b.c.d.tld&quot;. If that key is not found, <b>maildrop</b> tries &quot;c.d.tld&quot;, and so on, until a key is found, or there are no more subdomains to remove, at which point <b>gdbmfetch</b> will return either the <b>default</b> argument, or empty text.</p>
<p>If the <i>options</i> argument is set to &quot;D&quot;, and the key could not be found in the GDBM database, and the key is of the form &quot;a.b.c.d.tld&quot; (with variable number of period-separated sections), <b>maildrop</b> will also attempt to look up keys for successive higher-level domains in the GDBM database.</p>

<p><br/>
<b>Note</b>
</p><p>GDBM databases are case sensitive. Make sure that the GDBM database is created using lowercase letters only, and use the <b></b><b>tolower</b>[1] function to convert the key to lowercase.</p>
 <p>If the <i>options</i> argument is &quot;I&quot;, and the key is not in the GDBM database, and the key is of the form &quot;w.x.y.z&quot; (with variable number of period-separated sections), <b>maildrop</b> then tries to look up the key &quot;w.x.y&quot;, then &quot;w.x&quot;, until a key is found, or there are no more sections to remove. Use this feature to look up IP-address based GDBM lists.</p>

<p><br/>
<b>Note</b>
</p><p>These features are implemented by brute force: if the query doesn't succeed, try again. Take note of potential denial-of-service attacks where key is set to a long text string consisting mostly of periods, which will result in numerous GDBM queries that will take an excessive amount of time to complete.</p>
 <h3>gdbmopen - open gdbm file</h3> <pre>gdbmopen (<i>file</i> [, <i>mode</i>])</pre> <p><b>gdbmopen</b> opens the indicated GDBM file. The optional second argument specifies the following:</p>
<p>&quot;R&quot;</p>
<p>Open this GDBM file for reading.</p>
<p>&quot;W&quot;</p>
<p>Open this GDBM file for reading and writing.</p>
<p>&quot;C&quot;</p>
<p>Open this GDBM file for reading and writing. If the GBDM file doesn't exist, create it.</p>
<p>&quot;N&quot;</p>
<p>Create a new GDBM file. If the file exists, the existing file is deleted. The file is opened for reading and writing.</p>
<p>The <i>mode</i> argument defaults to &quot;R&quot; is used. In embedded mode, only &quot;R&quot; is allowed.</p>
<p>The GDBM library allows multiple processes to read the same GDBM file at the same time, but it does not allow multiple access when the GDBM file is open for writing. Using <b></b><b>flock</b>[2] or <b></b><b>dotlock</b>[3] is highly recommended.</p>
<p>In delivery mode, <b>maildrop</b> runs from the recipient's home directory. Keep that in mind while specifying the filename.</p>
<p>The gdbmopen function returns 0 if the GDBM file was successfully opened, non-zero otherwise.</p> <h3>gdbmstore - store data</h3> <pre>gdbmstore(<i>key</i>, <i>value</i>)</pre> <p><i>key</i> is the key value to store in the GDBM file. <i>value</i> is the value to store. If <i>key</i> already exists in the GDBM file, <i>value</i> replacest the old value. The <b>gdbmstore</b> function is only permitted if the GDBM file is opened for writing. If <i>gdbmopen</i> opened the GDBM file for reading only, <b>gdbmstore</b> will return -1. Otherwise, <b>gdbmstore</b> returns 0.</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>tolower</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#tolower</p>
<dl> 
<dt> 2.</dt> 
<dd><b>flock</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#flock</p>
<dl> 
<dt> 3.</dt> 
<dd><b>dotlock</b></dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html#dotlock</p>
