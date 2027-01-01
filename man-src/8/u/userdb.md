---
title: "userdb(8)"
name: "userdb"
section: "8"
letter: "u"
url: "/docs/linux/man/8-userdb/"
description: "userdb – manipulate /etc/courier/userdb"
---

<p>userdb – manipulate /etc/courier/userdb</p> <h2>SYNOPSIS</h2>
<p>userdb {addr} set {field=value...}</p><p>userdb {addr} unset {field...}</p><p>userdb {addr} del</p><p>userdb {path/addr} [set | unset | del] ...</p><p>userdb -f {file} {adr} [set | unset | del] ...</p><p>userdb -show {path}</p><p>userdb -show {path} {addr}</p><p>userdb -show -f {file}</p><p>userdb -show -f {file} {addr}</p><h2>DESCRIPTION</h2>
<p><b>userdb</b> is a convenient script to individually manipulate entries in /etc/courier/userdb. See <b></b><b>makeuserdb</b>(8)[1] for a description of its contents. /etc/courier/userdb can always be edited using any text editor, but <b>userdb</b> is a convenient way to modify this file from another script.</p>
<p>/etc/courier/userdb can also be a subdirectory, instead of a file. Specify <b></b><i>foo/bar/addr</i> to manipulate <b></b><i>addr</i> in the file /etc/courier/userdb<i>/foo/bar</i>. You can also use the <b>-f</b> flag: <b>-f </b><b></b><i>/etc/courier/userdb/foo/bar</i> is equivalent. Use whatever form makes the most sense to you.</p>
<p>/etc/courier/userdb must not have any group or world permissions. That's because its contents may include system passwords (depending upon the application which uses this virtual user account database).</p>
<p>Each line in /etc/courier/userdb takes following form:</p>
<p><i>addr</i>&lt;TAB&gt;<i>field</i>=<i>value</i>|<i>field</i>=<i>value</i>...</p>
<p><i>addr</i> specifies a unique virtual address. It is followed by a single tab character, then a list of <i>field</i>=<i>value</i> pairs, separated by vertical slash characters. See <b></b><b>makeuserdb</b>(8)[1] for field definitions.</p>
<p>A text editor can be used to add blank lines or comments in /etc/courier/userdb. Any blank lines or comments are ignored by the <b>userdb</b> script.</p>
<p>The names of the actual fields, and their contents, are defined entirely by applications that use the /etc/courier/userdb database, the <b>userdb</b> command just adds or removes arbitrary fields.</p>
<p>For example:</p>
 <pre><b>userdb default/info set mail=/home/mail/info</b></pre> <p>This command accesses the address &quot;info&quot; in /etc/courier/userdb/default.</p>
<p>If the second argument to <b>userdb</b> is &quot;<i>set</i>&quot;, the remaining arguments are taken as <i></i><i>field</i><i>=</i><i></i><i>value</i> pairs, which are added to the record for <i>addr</i>. If there is no record for <i>addr</i>, a new record will be appended to the file. If <i>addr</i> exists, any existing values of any specified fields are removed. If <i>=</i><i></i><i>value</i> is missing, <b>userdb</b> stops and prompts for it. This is useful if you're setting a password field, where you do not want to specify the password on the command line, which can be seen by the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command. If <b>userdb</b> is being executed by a script, the value can be provided on standard input.</p>
<p>Use &quot;<i>unset</i>&quot; to delete fields from an existing record. Use &quot;<i>del</i>&quot; to delete all fields in the existing record, plus the record itself.</p> <h3>DISPLAYING /etc/courier/userdb</h3>
<p>If the first argument to userdb is <i>-show</i>, <b>userdb</b> displays the contents of /etc/courier/userdb. If /etc/courier/userdb is a subdirectory, <i></i><i>path</i> must refer to a specific file in /etc/courier/userdb. The <i>-f</i> option can be used instead of <i></i><i>path</i> in order to specify an arbitrary file.</p>
<p>If <i></i><i>addr</i> is not specified, <b>userdb</b> produces a list, on standard output, containing all addresses found in the file, on per line. If <i></i><i>addr</i> is specified, <b>userdb</b> produces a list, on standard output, of all the fields in /etc/courier/userdb for this <i></i><i>addr</i>.</p> <h3>International domains</h3>
<p><i></i><i>addr</i>s with international domains should use UTF-8 to specify an international domain name:</p>
 <pre><b></b>
<b>userdb postmaster@test.испытание set \</b>
<b>        home=/home/postmaster.test.com uid=999 gid=999</b></pre> <h3>REBUILDING /etc/courier/userdb.dat</h3>
<p>The actual virtual account/address database is /etc/courier/userdb.dat. This is a binary database file. <b>/etc/courier/userdb</b> is the plain text version. After running <b>userdb</b>, execute the <b></b><b>makeuserdb</b>(8)[1] command to rebuild /etc/courier/userdb.dat for the changes to take effect.</p> <h2>BUGS</h2>
<p><i></i><i>addr</i> must be unique. If /etc/courier/userdb is a subdirectory, it's possible to create the same <i></i><i>addr</i> in different files in the subdirectory. This is an error that is not currently detected by <b>userdb</b>, however the subsequent <b></b><b>makeuserdb</b>(8)[1] command will fail with an error message.</p> <h2>FILES</h2>
<p>/etc/courier/userdb - plain text file, or directory of plain text files</p>
<p>.lock.filename - lock file for filename</p>
<p>.tmp.filename - temporary file used to create new contents of filename</p> <h2>SEE ALSO</h2>
<p><b></b><b>makeuserdb</b>(8)[1], <b></b><b>userdbpw</b>(8)[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>makeuserdb</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/makeuserdb.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>userdbpw</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/userdbpw.html</p>
