---
title: "DBD::XBase(3)"
name: "dbd-xbase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-xbase/"
description: "DBD::XBase – DBI driver for XBase compatible database files"
---

<p>DBD::XBase – DBI driver for XBase compatible database files</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBI;
    my $dbh = DBI-&gt;connect("DBI:XBase:/directory/subdir")
                                or die $DBI::errstr;
    my $sth = $dbh-&gt;prepare("select MSG from test where ID != 1")
                                or die $dbh-&gt;errstr();
    $sth-&gt;execute() or die $sth-&gt;errstr();
    my @data;
    while (@data = $sth-&gt;fetchrow_array())
                { ## further processing }
    $dbh-&gt;do('update table set name = ? where id = 45', {}, 'krtek');</code></pre><h2>DESCRIPTION</h2>
<p>DBI compliant driver for module XBase. Please refer to <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3) documentation for how to actually use the module. In the <b>connect</b> call, specify the directory containing the dbf files (and other, memo, etc.) as the third part of the connect string. It defaults to the current directory.</p>
<p>Note that with dbf, there is no database server that the driver would talk to. This DBD::XBase calls methods from XBase.pm module to read and write the files on the disk directly, so any limitations and features of XBase.pm apply to DBD::XBase as well. DBD::XBase basically adds SQL, DBI compliant interface to XBase.pm.</p>
<p>The DBD::XBase doesn't make use of index files at the moment. If you really need indexed access, check <b>XBase</b>(3) for notes about support for variour index types.</p> <h2>SUPPORTED SQL COMMANDS</h2>
<p>The SQL commands currently supported by DBD::XBase's prepare are:</p> <h3>select</h3>
<pre>    select fields_or_expressions from table [ where condition ]
                                        [ order by field ]
</pre>
<p>Fields_or_expressions is a comma separated list of fields or arithmetic expressions, or a &quot;*&quot; for all fields from the table. The &quot;where&quot; condition specifies which rows will be returned, you can have arbitrary arithmetic and boolean expression here, compare fields and constants and use &quot;and&quot; and &quot;or&quot;. Match using &quot;like&quot; is also supported. Examples:</p>

<pre>    select * from salaries where name = &quot;Smith&quot; 
    select first,last from people where login = &quot;ftp&quot;
                                                or uid = 1324
    select id,first_name,last_name from employ
                where last_name like 'Ki%' order by last_name
    select id + 1, substr(name, 1, 10) from employ where age &gt; 65
    select id, name from employ where id = ?
</pre>
<p>You can use bind parameters in the where clause, as the last example shows. The actual value has to be supplied via bind_param or in the call to execute or do, see <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3) for details. To check for NULL values in the &quot;where&quot; expression, use &quot;id is null&quot; and &quot;id is not null&quot;, not &quot;id == null&quot;.</p>
<p>Please note that you can only select from one table, joins are not supported and are not planned to be supported. If you need them, get a real RDBMS (or send me a patch).</p>
<p>In the arithmetic expressions you can use a couple of SQL functions -- currently supported are concat, substr (and substring), trim, ltrim and rtrim, length. I do not have an exact idea of which and how many functions I want to support. It's easy to write them in a couple of minutes now the interface is there (check the XBase::SQL module if you want to send a patch containing support for more), it's just that I do not really need them and sometimes it's hard to tell what is useful and what is SQL92 compatible. Comment welcome.</p>
<p>The select command may contain and order by clause. Only one column is supported for sorting at the moment, patches are welcome.</p>
<p>The group by clause is not supported (and I do not plan them), nor are the aggregate functions.</p> <h3>delete</h3>
<pre>    delete from table [ where condition ]
</pre>
<p>The &quot;where&quot; condition is the same as for <b>select</b>. Examples:</p>

<pre>    delete from jobs            ## empties the table
    delete from jobs where companyid = &quot;ISW&quot;
    delete from jobs where id &lt; ?
</pre> <h3>insert</h3>
<pre>    insert into table [ ( fields ) ] values ( list of values )
</pre>
<p>Here fields is a (optional) comma separated list of fields to set, list of values is a list of constants to assign. If the fields are not specified, sets the fields in the natural order of the table. You can use bind parameters in the list of values. Examples:</p>

<pre>    insert into accounts (login, uid) values (&quot;guest&quot;, 65534)
    insert into accounts (login, uid) values (?, ?)
    insert into passwd values (&quot;user&quot;,&quot;*&quot;,4523,100,&quot;Nice user&quot;,
                                &quot;/home/user&quot;,&quot;/bin/bash&quot;)
</pre> <h3>update</h3>
<pre>    update table set field = new value [ , set more fields ]
                                        [ where condition ]
</pre>
<p>Example:</p>

<pre>    update passwd set uid = 65534 where login = &quot;guest&quot;
    update zvirata set name = &quot;Jezek&quot;, age = 4 where id = 17
</pre>
<p>Again, the value can also be specified as bind parameter.</p>

<pre>    update zvirata set name = ?, age = ? where id = ?
</pre> <h3>create table</h3>
<pre>    create table table name ( columns specification )
</pre>
<p>Columns specification is a comma separated list of column names and types. Example:</p>

<pre>    create table rooms ( roomid int, cat char(10), balcony boolean )
</pre>
<p>The allowed types are</p>

<pre>    char num numeric int integer float boolean blob memo date time
    datetime
</pre>
<p>Some of them are synonyms. They are of course converted to appropriate XBase types.</p> <h3>drop table</h3>
<pre>    drop table table name
</pre>
<p>Example:</p>

<pre>    drop table passwd
</pre> <h2>ATTRIBUTES</h2>
<p>Besides standard DBI attribudes, DBD::XBase supports database handle attribute xbase_ignorememo:</p>

<pre>        $dbh-&gt;{'xbase_ignorememo'} = 1;
</pre>
<p>Setting it to 1 will cause subsequent tables to be opened while ignoring the memo files (dbt, fpt). So you can read dbf files for which you don't have (you have lost them, for example) the memo files. The memo fields will come out as nulls.</p> <h2>VERSION</h2>
<p>1.08</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1997--2017 Jan Pazdziora.</p>
<p>Contact the author at jpx dash perl at adelton dot com.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1); <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3), <b>XBase</b>(3); <b>dbish</b>(1)</p>
<p>Translation into Japanese (older version) at http://member.nifty.ne.jp/hippo2000/perltips/DBD/XBase.htm by Kawai Takanori.</p>
