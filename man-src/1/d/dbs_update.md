---
title: "dbs_update(1)"
name: "dbs_update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbs_update/"
description: "dbs_update – Update SQL Databases"
---

<p>dbs_update – Update SQL Databases</p> <h2>DESCRIPTION</h2>
<p>dbs_update is an utility to update SQL databases from text files.</p> <h3>FORMAT OF THE TEXT FILES</h3>
<p>dbs_update assumes that each line of the input contains a data record and that the field within the records are separated by tabulators. You can tell dbs_update about the input format with the <b>--format</b> option.</p>
<p>The first field of the data record is used as table specification. These consists of the table name and optionally the index of starting column, separated by a dot.</p>
<p>Alternatively dbs_update can read the column names from the first line of input (see the <b>-h</b>/<b>--headline</b> option). These can even be aliases for the real column names (see the <b>-m</b>/<b>--map</b> option).</p> <h2>COMMAND LINE PARAMETERS</h2>
<p>Required command line parameters are the DBI driver (&quot;Pg&quot; for Postgres or &quot;mysql&quot; for MySQL) and the database name. The third parameter is optionally and specifies the database user and/or the host where the database resides (&quot;racke&quot;, &quot;racke@linuxia.de&quot; or &quot;@linuxia.de&quot;).</p> <h2>OPTIONS</h2> <h3><b>--cleanse</b></h3>
<p><i>Removes</i> all records which remain unaffected from the update process. The same result as deleting all records from the table first and then running dbs_update, but the table is not empty in the meantime.</p> <h3><b>-c</b> <i>COLUMN,COLUMN,...</i>, <b>--columns</b>=<i>COLUMN,COLUMN,...</i></h3>
<p>Update only the table columns given by the <i>COLUMN</i> parameters. To exclude columns from the update prepend &quot;!&quot; or &quot;^&quot; to the parameters.</p> <h3><b>--rows</b>=<i>ROW,ROW,...</i></h3>
<p>Update only the input rows given by the <i>ROW</i> parameters. The first row is 1 where headlines doesn't count. To exclude rows from the update prepend &quot;!&quot; or &quot;^&quot; to the parameters.</p> <h3><b>-f</b> <i>FILE</i>, <b>--file</b>=<i>FILE</i></h3>
<p>Reads records from file <i>FILE</i> instead of from standard input.</p> <h3><b>--format</b>=<i>FORMAT[SEPCHAR]</i></h3>
<p>Assumes <i>FORMAT</i> as format for the input. Only <b>CSV</b> can be specified for now, default is <b>TAB</b>. The default field separator for <b>CSV</b> is a comma, you may change this by appending the separator to the format.</p> <h3><b>-h</b>, <b>--headline</b></h3>
<p>Reads the column names from the first line of the input instead of dedicting them from the database layout. Requires the <b>-t/--table</b> option.</p> <h3><b>-i</b>, <b>--insert-only</b></h3>
<p>Insert new database entries only, skip others.</p> <h3><b>-k</b> <i>COUNT</i>, <b>-k</b> <i>KEY,KEY,...</i>, <b>--keys</b>=<i>COUNT</i>, <b>--keys</b>=<i>KEY,KEY,...</i></h3>
<p>Specifies the keys for the table(s) either as the number of columns used as keys or by specifying them explicitly as comma separated arguments to the option. This is used for the detection of existing records.</p> <h3><b>-m</b> <i>ALIASDEF</i>, <b>--map</b>=<i>ALIASDEF</i></h3>
<p>Maps the names found in the first line of input to the actual column names in the database. The alias and the column name are separated with &quot;=&quot; signs and the different entries are separated by &quot;;&quot; signs, e.g. &quot;Art-No.=code;Short Description=shortdescr'&quot;.</p> <h3><b>--map-filter</b>=<i>FILTER</i></h3>
<p>Applies a filter to the column names read from the input file. Currently there is only the &quot;lc&quot; filter available.</p> <h3><b>--match-sql</b>=<i>FIELD:{STATEMENT}</i></h3>
<p>Updates only records where the value of the column <i>FIELD</i> is in the result set of the SQL statement <i>STATEMENT</i>, e.g. &quot;category:{select distinct name from categories}&quot;.</p> <h3><b>-o</b>, <b>--update-only</b></h3>
<p>Updates existing database entries only, stops if it detects new ones.</p> <h3><b>-r</b> <i>ROUTINE</i>, <b>--routine</b>=<i>ROUTINE</i></h3>
<p>Applies <i>ROUTINE</i> to any data record. <i>ROUTINE</i> must be a subroutine. dbs_update passes the table name and a hash reference to this subroutine. The keys of the hash are the column names and the values are the corresponding field values. If the return value of <i>ROUTINE</i> is not a truth value, the data record will be skipped.</p>
<p>&quot;sub {my ($table, $valref) = @_; <br/> unless (defined $$valref{country} &amp;&amp; $$valref{country} !~ /\S/) { <br/> $$valref{country} = &quot;Germany&quot;; <br/> } <br/> 1; }&quot;</p> <h3><b>--skipbadlines</b></h3>
<p>Lines not matching the assumed format are ignored. Without this option, dbs_update simply stops.</p> <h3><b>-t</b> <i>TABLE</i>, <b>--table</b>=<i>TABLE</i></h3>
<p>Uses <i>TABLE</i> as table name for all records instead of the first field name.</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DBIx::Easy</b>(3)</p>
