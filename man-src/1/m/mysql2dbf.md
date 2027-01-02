---
title: "mysql2dbf(1)"
name: "mysql2dbf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysql2dbf/"
description: "dbf2mysql, mysql2dbf – convert between xBase and MySQL databases"
---

<p>dbf2mysql, mysql2dbf – convert between xBase and MySQL databases</p>
 <h2>SYNOPSIS</h2>
<p>dbf2mysql [-v[v]] [-f] [-u|-l|-L] [-n] [-o field[,field]] [-e conversion-file] [-s old-name=new-name[,old-name=new-name]] [-i field[,field]] [-d database] [-t table] [-c[c]] [-p primary] [-h host] [-F] [-q] [-r] [-x] [-C charset] [-P password] [-U user] dbf-file</p><p>mysql2dbf [-v[v]] [-u|-l] -d database -t table [-h host] [-q query] [-P password] [-U user] dbf-file</p><h2>DESCRIPTION</h2>
<p><b>dbf2mysql</b> takes an xBase file and sends queries to an MySQL server to insert it into an MySQL table.</p>
<p><b>mysql2dbf</b> dumps a MySQL table to a dbf file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Produce some status output.</dd> 
<dt><b>-vv</b></dt> 
<dd>More verbose.</dd> 
<dt><b>-vvv</b></dt> 
<dd>Even more verbose: produce a progress report.</dd> 
<dt><b>-f</b></dt> 
<dd>Translate all field names in the xBase file to lowercase.</dd> 
<dt><b>-u</b></dt> 
<dd>Translate all text in the xBase file to uppercase.</dd> 
<dt><b>-l</b></dt> 
<dd>Translate all text in the xBase file to lowercase.</dd> 
<dt><b>-L</b></dt> 
<dd>Use LOCAL INFILE for table loading in MySQL.</dd> 
<dt><b>-n</b></dt> 
<dd>Allow NULL fields: 'NOT NULL' will be not added in table creation statement.</dd> 
<dt><b>-o</b><i> field[,field[,...]]</i></dt> 
<dd>List fields to insert into MySQL database. Primary use is to ease import of complex dbf files where we want only few fields. NOTE: <b>-o</b> is processed before substitution (<b>-s</b>), so you have to use dbf field names here.</dd> 
<dt><b>-e</b><i> conversion-file</i></dt> 
<dd>Specify file for CHAR fields conversion. File format is: 1st line: number of characters to convert (number of lines). Further lines: &lt;char_to_convert&gt; &lt;char_after_conversion&gt;.</dd> 
<dt><b>-s</b><i> old-name=new-name[,old-name=new-name[,...]]</i></dt> 
<dd>Takes a list of field name/new field name pairs. Primary use is to avoid conflicts between field names and MySQL reserved keywords. When the new field name is empty, the field is skipped in both the CREATE clause and the INSERT clauses, i.e. it will not be present in the MySQL table. For example:</dd>
<dd> <pre>-s ORDER=HORDER,REMARKS=,STAT1=STATUS1</pre> </dd></dl>
<dl> 
<dt><b>-i</b><i> field[,field[,...]]</i></dt> 
<dd>List fields to be indexed. MySQL field names should be used here.</dd> 
<dt><b>-d</b><i> database</i></dt> 
<dd>Select the database to insert into. Default is 'test'.</dd> 
<dt><b>-t</b><i> table</i></dt> 
<dd>Select the table to insert into. Default is 'test'.</dd> 
<dt><b>-c</b>[<b>c</b>]</dt> 
<dd>Create table if one doesn't exist already. If the table already exists, drop it and build a new one. The default is to insert all data into the named table. If <b>-cc</b> is specified, no records will be inserted.</dd> 
<dt><b>-p primary</b></dt> 
<dd>Select the primary key. You have to give the exact field name.</dd> 
<dt><b>-h</b><i> host</i></dt> 
<dd>Select the host to insert into. Untested.</dd> 
<dt><b>-F</b></dt> 
<dd>Fixed length records. (By default CHAR is saved as VARCHAR.)</dd> 
<dt><b>-q</b></dt> 
<dd><b>dbf2mysql</b>: &quot;Quick&quot; mode. Inserts data via temporary file using 'LOAD DATA INFILE' MySQL statement. This increased insertion speed on my PC 2-2.5 times. Also note that during whole 'LOAD DATA' affected table is locked.</dd>
<dd><b>mysql2dbf</b>: Specify custom query to use.</dd></dl>
<dl> 
<dt><b>-r</b></dt> 
<dd>Trim trailing and leading whitespace from CHAR type fields data.</dd> 
<dt><b>-x</b></dt> 
<dd>Start each table with _rec and _timestamp fields.</dd> 
<dt><b>-C</b><i> charset</i></dt> 
<dd>Specify the charset to use in table.</dd> 
<dt><b>-P</b><i> password</i></dt> 
<dd>Specify password on the MySQL server.</dd> 
<dt><b>-U</b><i> user</i></dt> 
<dd>Specify user on the MySQL server.</dd>
</dl> <h2>BUGS</h2>
<p><b>mysql2dbf</b> can't write MEMO files at this time.</p>
<p>Possibly incorrect field lengths for REAL numbers.</p>
 <h2>AUTHORS</h2>
<p>Originally written by Maarten Boekhold &lt;boekhold@cindy.et.tudelft.nl&gt;, Oct 1995.</p>
<p>Patched for MySQL by Michael Widenius &lt;monty@analytikerna.se&gt;, 3 Nov 1996.</p>
<p>Manual page written for Debian GNU/Linux from README by Heiko Schlittermann &lt;heiko@lotte.sax.de&gt;, Aug 1997; updated by Matej Vela &lt;vela@debian.org&gt;, Nov 2001. New options available added by Francesco P Lovergine &lt;frankie@debian.org&gt;, Dec 2020.</p>
 <h2>COPYRIGHT</h2>
<p>Use this piece of software as you want, modify it to suit your needs, but please leave my name in place ok? :)</p>
 <h2>DISCLAIMER</h2>
<p>The authors do not accept any responsibility for possible damage you get as result of using this program.</p>
