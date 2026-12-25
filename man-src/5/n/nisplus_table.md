---
title: "nisplus_table(5)"
name: "nisplus_table"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nisplus_table/"
description: "nisplus_table – Postfix NIS+ client"
---

<p>nisplus_table – Postfix NIS+ client</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" "nisplus:[name=%s];name.name."
postmap -q - "nisplus:[name=%s];name.name." &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional lookup tables. rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as NIS+ databases. To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>To test Postfix NIS+ lookup tables, use the &quot;<b>postmap -q</b>&quot; command as described in the SYNOPSIS above.</p> <h2>QUERY SYNTAX</h2>
<pre></pre>
<p>Most of the NIS+ query is specified via the NIS+ map name. The general format of a Postfix NIS+ map name is as follows:</p>
<p> <br/> <br/> <b>nisplus:[</b><i>name</i><b>=%s];</b><i>name.name.name</i><b>.:</b><i>column</i> <br/>
</p>
<p>Postfix NIS+ map names differ from what one normally would use with commands such as <b>niscat</b>:</p>
<ul> <li>With each NIS+ table lookup, &quot;<b>%s</b>&quot; is replaced by a version of the lookup string. There can be only one &quot;<b>%s</b>&quot; instance in a Postfix NIS+ map name.</li> <li>Postfix NIS+ map names use &quot;<b>;</b>&quot; instead of &quot;<b>,</b>&quot;, because the latter character is special in the Postfix main.cf file. Postfix replaces &quot;<b>;</b>&quot; characters in the map name by &quot;<b>,</b>&quot; before making NIS+ queries.</li> <li>The &quot;:<i>column</i>&quot; part in the NIS+ map name is not part of the actual NIS+ query. Instead, it specifies the number of the table column that provides the lookup result. When no &quot;:<i>column</i>&quot; is specified the first column (1) is used.</li>
</ul> <h2>EXAMPLE</h2>
<pre></pre>
<p>A NIS+ aliases map might be queried as follows:</p>

<pre>    alias_maps = dbm:/etc/mail/aliases,
        nisplus:[alias=%s];mail_aliases.org_dir.$mydomain.:1</pre>
<p>This queries the local aliases file before the NIS+ file.</p> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Geoff Gibbs
UK-HGMP-RC
Hinxton
Cambridge
CB10 1SB, UK
Adopted and adapted by:
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
