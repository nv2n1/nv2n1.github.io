---

title: "smew(1)"
name: "smew"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smew/"
description: "smew – search related messages from Mew's database file"
---

<p>smew – search related messages from Mew's database file</p> <h2>SYNOPSIS</h2>
<pre><code>smew myid [mydb [mydir]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>smew</b> utility searches related messages from a Message-ID database file with SQLite 3 for Mew.</p>
<p><i>myid</i> is a Message-ID of the message to search.</p>
<p><i>mydb</i> is a database file name. (default: &quot;~/Mail/id.db&quot;)</p>
<p><i>mydir</i> is a directory part of the message in the database. Note that messages are contained as a relative path from &quot;~/Mail&quot;. If multiple messages are found by <i>myid</i> , the first found one is preferred. However, the message whose directory is <i>mydir</i> is preferred to the first one.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Search a parent message only.</dd> 
<dt><b>-p</b></dt> 
<dd>Search a child message only.  </dd>
</dl>
