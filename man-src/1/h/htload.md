---

title: "htload(1)"
name: "htload"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htload/"
description: "htload – reads in an ASCII-text version of the document database"
---

<p>htload – reads in an ASCII-text version of the document database</p> <h2>SYNOPSIS</h2>
<pre><code>htload [options]</code></pre><h2>DESCRIPTION</h2>
<p>Htload reads in an ASCII-text version of the document database in the same form as the -t option of htdig and htdump. Note that this will overwrite data in your databases, so this should be used with great care.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Use alternate work files. Tells htload to append <i>.work</i> to database files, allowing it to operate on a second set of databases.</dd> 
<dt><b>-c <i>configfile</i></b></dt> 
<dd>Use the specified <i>configfile</i> instead of the default.</dd> 
<dt><b>-i</b></dt> 
<dd>Initial. Do not use any old databases. This is accomplished by first erasing the databases.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. This doesn't have much effect.</dd>
</dl> <h2>File Formats</h2>
<dl> 
<dt><b>Document Database</b></dt> 
<dd>Each line in the file starts with the document id followed by a list of <i>fieldname</i> : <i>value</i> separated by tabs. The fields always appear in the order listed below:</dd> 
<dt><b>u</b></dt> 
<dd>URL</dd> 
<dt><b>t</b></dt> 
<dd>Title</dd> 
<dt><b>a</b></dt> 
<dd>State (0 = normal, 1 = not found, 2 = not indexed, 3 = obsolete)</dd> 
<dt><b>m</b></dt> 
<dd>Last modification time as reported by the server</dd> 
<dt><b>s</b></dt> 
<dd>Size in bytes</dd> 
<dt><b>H</b></dt> 
<dd>Excerpt</dd> 
<dt><b>h</b></dt> 
<dd>Meta description</dd> 
<dt><b>l</b></dt> 
<dd>Time of last retrieval</dd> 
<dt><b>L</b></dt> 
<dd>Count of the links in the document (outgoing links)</dd> 
<dt><b>b</b></dt> 
<dd>Count of the links to the document (incoming links or backlinks)</dd> 
<dt><b>c</b></dt> 
<dd>HopCount of this document</dd> 
<dt><b>g</b></dt> 
<dd>Signature of the document used for duplicate-detection</dd> 
<dt><b>e</b></dt> 
<dd>E-mail address to use for a notification message from htnotify</dd> 
<dt><b>n</b></dt> 
<dd>Date to send out a notification e-mail message</dd> 
<dt><b>S</b></dt> 
<dd>Subject for a notification e-mail message</dd> 
<dt><b>d</b></dt> 
<dd>The text of links pointing to this document. (e.g. &lt;a href=&quot;docURL&quot;&gt;description&lt;/a&gt;)</dd> 
<dt><b>A</b></dt> 
<dd>Anchors in the document (i.e. &lt;A NAME=...)</dd> 
<dt><b>Word Database</b></dt> 
<dd>While htdump and htload don't deal with the word database directly, it's worth mentioning it here because you need to deal with it when copying the ASCII databases from one system to another. The initial word database produced by htdig is already in ASCII format, and a binary version of it is produced by htmerge, for use by htsearch. So, when you copy over the ASCII version of the document database produced by htdump, you need to copy over the wordlist as well, then run htload to make the binary document database on the target system, followed by running htmerge to make the word index.</dd> 
<dt>Each line in the word list file starts with the word</dt> 
<dd>followed by a list of <i>fieldname</i> : <i>value</i> separated by tabs. The fields always appear in the order listed below, with the last two being optional:</dd> 
<dt><b>i</b></dt> 
<dd>Document ID</dd> 
<dt><b>l</b></dt> 
<dd>Location of word in document (1 to 1000)</dd> 
<dt><b>w</b></dt> 
<dd>Weight of word based on scoring factors</dd> 
<dt><b>c</b></dt> 
<dd>Count of word's appearances in document, if more than 1</dd> 
<dt><b>a</b></dt> 
<dd>Anchor number if word occurred after a named anchor</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/htdig/htdig.conf</b></dt> 
<dd>The default configuration file.</dd> 
<dt><b>/var/lib/htdig/db.docs</b></dt> 
<dd>The default ASCII document database file.</dd> 
<dt><b>/var/lib/htdig/db.wordlist</b></dt> 
<dd>The default ASCII word database file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please refer to the HTML pages (in the htdig-doc package) <b>/usr/share/doc/htdig-doc/html/index.html</b> and the manual pages <i><a href="/docs/linux/man/1-htdig/">htdig</a>(1)</i> , <i><a href="/docs/linux/man/1-htmerge/">htmerge</a>(1)</i> and <i><a href="/docs/linux/man/1-htdump/">htdump</a>(1)</i> for a detailed description of ht://Dig and its commands.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stijn de Bekker, based on the HTML documentation of ht://Dig.</p>
