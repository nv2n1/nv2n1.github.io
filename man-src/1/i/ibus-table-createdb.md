---

title: "ibus-table-createdb(1)"
name: "ibus-table-createdb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibus-table-createdb/"
description: "ibus-table-createdb – create ibus-table database from table source"
---

<p>ibus-table-createdb – create ibus-table database from table source</p> <h2>SYNOPSIS</h2>
<pre><code>ibus-table-createdb [ -n name | --name name ] [ -s source | --source source ] [ -e extra | --extra extra ] [ -p pinyin | --pinyin pinyin ] [ -o ] [ --no-create-index ] [ -i ] [ --create-index-only ] [ -d ] [ --debug ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ibus-table-createdb</b> creates a database for ibus-table from a source table.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-n --name </b><i>database-file</i><b> </b></dt> 
<dd><i>database-file</i> specifies the file name for the binary database for the IME. The default is ''. If the file name of the database is not specified, the file name of the source file before the first '.' will be appended with '.db' and that will be used as the file name of the database.</dd> 
<dt><b>-s --source </b><i>source-file</i><b> </b></dt> 
<dd><i>source-file</i> specifies the file which contains the source of the IME. The default is ''.</dd> 
<dt><b>-e --extra </b><i>extra-words-file</i><b> </b></dt> 
<dd><i>extra-words-file</i> specifies the file name for the extra words for the IME. The default is ''.</dd> 
<dt><b>-p --pinyin </b><i>pinyin-file</i><b> </b></dt> 
<dd><i>pinyin-file</i> specifies the source file for the pinyin. The default is '/usr/share/ibus-table/data/pinyin_table.txt.bz2'.</dd> 
<dt><b>-o --no-create-index </b></dt> 
<dd>Do not create an index for a database (Only for distribution purposes, a normal user should not use this flag!)</dd> 
<dt><b>-i --create-index-only </b></dt> 
<dd>Only create an index for an existing database. Specifying the file name of the binary database with the -n or --name option is required when this option is used.</dd> 
<dt><b>-d --debug </b></dt> 
<dd>Print extra debug messages.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>ibus-table-createdb -n ipa-x-sampa.db -s ipa-x-sampa.txt</b></dt> 
<dd>Create the binary database ``ipa-x-sampa.db'' from the source file ``ipa-x-sampa.txt''.</dd> 
<dt><b>ibus-table-createdb -i -n ipa-x-sampa.db</b></dt> 
<dd>Create an index for the database ``ipa-x-sampa.db''.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Mike FABIAN &lt;mfabian@redhat.com&gt;.</p>
