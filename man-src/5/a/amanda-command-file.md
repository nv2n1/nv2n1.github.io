---
title: "amanda-command-file(5)"
name: "amanda-command-file"
section: "5"
letter: "a"
url: "/docs/linux/man/5-amanda-command-file/"
description: "amanda-command-file – Keep status of outgoing dle commands"
---

<p>amanda-command-file – Keep status of outgoing dle commands</p> <h2>DESCRIPTION</h2>
<p>The <i>command-file</i> file keep information of outgoing dumps commands, dumps to flush from holding disk to storage, dumps to copy (vault) from one storage to another, dumps with outgoing restore request.</p>
<p>The file is in text. The first line is the version of the file, the second line is an id that increment on each new insertion in the file.</p>
<p>Each following line start with an id followed by one the keywords:</p>
<p><b>FLUSH</b></p>
<p>Entry that list a holding file and a storage where it must be flushed.</p>
<p><b>COPY</b></p>
<p>Entry that list a dump from a storage and a storage where to copy it (vault).</p>
<p><b>RESTORE</b></p>
<p>Entry that list a dump from a storage that have a restore request. An entry is automatically removed 24 hours after it is created.</p>
<p>Amanda never overwrite a volume if one its dump have a command in the <i>command-file</i>.</p> <h2>FLUSH LINE</h2>
<pre>id <b>FLUSH</b> config holding-file hostname diskname dump-timestamp dump-level storage WORKING:pid STATUS.fi</pre>
<pre>id</pre> <pre>The id of the command.</pre> <pre>FLUSH</pre> <pre>The FLUSH keyword.</pre> <pre>config</pre> <pre>The config to which that command apply.</pre> <pre>holding-file</pre> <pre>The holding-file to flush.</pre> <pre>hostname</pre> <pre>The hostname of the dump.</pre> <pre>diskname</pre> <pre>The diskname of the dump.</pre> <pre>dump-timestamp</pre> <pre>The timestamp of the dump.</pre> <pre>dump-level</pre> <pre>The level of the dump.</pre> <pre>storage</pre> <pre>The storage where to flush the dump.</pre> <pre>WORKING:pid</pre> <pre>The pid of the process doing the flush, or 0.</pre> <pre>STATUS</pre> <pre>TODO or DONE.</pre> <h2>COPY LINE</h2>
<pre>id <b>COPY</b> config src-storage src-pool src-label src-fileno src-labels-str start-time hostname diskname dump-timestamp dump-level dest-storage WORKING:pid STATUS.fi</pre>
<pre>id</pre> <pre>The id of the command.</pre> <pre>COPY</pre> <pre>The COPY keyword.</pre> <pre>config</pre> <pre>The config to which that command apply.</pre> <pre>src-srorage</pre> <pre>The storage where to find the dump.</pre> <pre>src-pool</pre> <pre>The pool where to find the dump.</pre> <pre>src-label</pre> <pre>The label of the first part of the dump</pre> <pre>src-fileno</pre> <pre>The fileno of the first part of the dump</pre> <pre>src-labels-str</pre> <pre>The list of all source labels required</pre> <pre>start-time</pre> <pre>When to start the copy</pre> <pre>hostname</pre> <pre>The hostname of the dump.</pre> <pre>diskname</pre> <pre>The diskname of the dump.</pre> <pre>dump-timestamp</pre> <pre>The timestamp of the dump.</pre> <pre>dump-level</pre> <pre>The level of the dump.</pre> <pre>dest-storage</pre> <pre>The storage where to copy the dump.</pre> <pre>WORKING:pid</pre> <pre>The pid of the process doing the copy, or 0.</pre> <pre>STATUS</pre> <pre>TODO or DONE.</pre> <h2>RESTORE LINE</h2>
<p>To restore from a storage:</p>

<pre>id <b>RESTORE</b> config src-storage src-pool src-label    src-fileno expire hostname diskname dump-timestamp dump-level WORKING:pid STATUS.fi</pre>
<pre>or to restore from a holding file:

id <b>RESTORE</b> config HOLDING     HOLDING  holding-file 0          expire hostname diskname dump-timestamp dump-level WORKING:pid STATUS.fi
</pre>
<pre>id</pre> <pre>The id of the command.</pre> <pre>RESTORE</pre> <pre>The RESTORE keyword.</pre> <pre>config</pre> <pre>The config to which that command apply.</pre> <pre>src-srorage</pre> <pre>The storage where to find the dump.</pre> <pre>src-pool</pre> <pre>The pool where to find the dump.</pre> <pre>src-label</pre> <pre>The label of the first part of the dump.</pre> <pre>HOLDING</pre> <pre>The HOLDING keyword.</pre> <pre>holding-file</pre> <pre>The full path of the holding file.</pre> <pre>src-fileno</pre> <pre>The fileno of the first part of the dump</pre> <pre>expire</pre> <pre>When this command expire and can be automatically removed from the file.</pre> <pre>src-labels-str</pre> <pre>The list of all source labels required</pre> <pre>start-time</pre> <pre>When to start the copy</pre> <pre>hostname</pre> <pre>The hostname of the dump.</pre> <pre>diskname</pre> <pre>The diskname of the dump.</pre> <pre>dump-timestamp</pre> <pre>The timestamp of the dump.</pre> <pre>dump-level</pre> <pre>The level of the dump.</pre> <pre>WORKING:pid</pre> <pre>The pid of the process doing the copy, or 0.</pre> <pre>STATUS</pre> <pre>TODO or DONE.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
