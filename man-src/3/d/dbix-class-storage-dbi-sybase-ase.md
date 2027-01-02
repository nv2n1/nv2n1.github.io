---
title: "DBIx::Class::Storage::DBI::Sybase::ASE(3)"
name: "dbix-class-storage-dbi-sybase-ase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-ase/"
description: "DBIx::Class::Storage::DBI::Sybase::ASE – Sybase ASE SQL Server support for DBIx::Class"
---

<p>DBIx::Class::Storage::DBI::Sybase::ASE – Sybase ASE SQL Server support for DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code>This subclass supports DBD::Sybase for real (non-Microsoft) Sybase databases.</code></pre><h2>DESCRIPTION</h2>
<p>If your version of Sybase does not support placeholders, then your storage will be reblessed to DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars. You can also enable that driver explicitly, see the documentation for more details.</p>
<p>With this driver there is unfortunately no way to get the &quot;last_insert_id&quot; without doing a &quot;SELECT MAX(col)&quot;. This is done safely in a transaction (locking the table.) See &quot;INSERTS WITH PLACEHOLDERS&quot;.</p>
<p>A recommended connect_info setting:</p>

<pre>  on_connect_call =&gt; [['datetime_setup'], ['blob_setup', log_on_update =&gt; 0]]
</pre> <h2>METHODS</h2> <h3>connect_call_blob_setup</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; [ [ 'blob_setup', log_on_update =&gt; 0 ] ]
</pre>
<p>Does &quot;$dbh-&gt;{syb_binary_images} = 1;&quot; to return &quot;IMAGE&quot; data as raw binary instead of as a hex string.</p>
<p>Recommended.</p>
<p>Also sets the &quot;log_on_update&quot; value for blob write operations. The default is 1, but 0 is better if your database is configured for it.</p>
<p>See &quot;Handling IMAGE/TEXT data with <b>syb_ct_get_data()</b>/<b>syb_ct_send_data()</b>&quot; in DBD::Sybase.</p> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set:</p>

<pre>  $dbh-&gt;syb_date_fmt('ISO_strict'); # output fmt: 2004-08-21T14:36:48.080Z
  $dbh-&gt;do('set dateformat mdy');   # input fmt:  08/13/1979 18:08:55.080
</pre>
<p>This works for both &quot;DATETIME&quot; and &quot;SMALLDATETIME&quot; columns, note that &quot;SMALLDATETIME&quot; columns only have minute precision.</p> <h2>Schema::Loader Support</h2>
<p>As of version 0.05000, DBIx::Class::Schema::Loader should work well with most versions of Sybase ASE.</p> <h2>FreeTDS</h2>
<p>This driver supports DBD::Sybase compiled against FreeTDS (&lt;http://www.freetds.org/&gt;) to the best of our ability, however it is recommended that you recompile DBD::Sybase against the Sybase Open Client libraries. They are a part of the Sybase ASE distribution:</p>
<p>The Open Client FAQ is here: &lt;http://www.isug.com/Sybase_FAQ/ASE/section7.html&gt;.</p>
<p>Sybase ASE for Linux (which comes with the Open Client libraries) may be downloaded here: &lt;http://response.sybase.com/forms/ASE_Linux_Download&gt;.</p>
<p>To see if you're using FreeTDS run:</p>

<pre>  perl -MDBI -le 'my $dbh = DBI-&gt;connect($dsn, $user, $pass); print $dbh-&gt;{syb_oc_version}'
</pre>
<p>It is recommended to set &quot;tds version&quot; for your ASE server to 5.0 in &quot;/etc/freetds/freetds.conf&quot;.</p>
<p>Some versions or configurations of the libraries involved will not support placeholders, in which case the storage will be reblessed to DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars.</p>
<p>In some configurations, placeholders will work but will throw implicit type conversion errors for anything that's not expecting a string. In such a case, the &quot;auto_cast&quot; option from DBIx::Class::Storage::DBI::AutoCast is automatically set, which you may enable on connection with connect_call_set_auto_cast. The type info for the &quot;CAST&quot;s is taken from the &quot;data_type&quot; in DBIx::Class::ResultSource definitions in your Result classes, and are mapped to a Sybase type (if it isn't already) using a mapping based on SQL::Translator.</p>
<p>In other configurations, placeholders will work just as they do with the Sybase Open Client libraries.</p>
<p>Inserts or updates of TEXT/IMAGE columns will <b>NOT</b> work with FreeTDS.</p> <h2>INSERTS WITH PLACEHOLDERS</h2>
<p>With placeholders enabled, inserts are done in a transaction so that there are no concurrency issues with getting the inserted identity value using &quot;SELECT MAX(col)&quot;, which is the only way to get the &quot;IDENTITY&quot; value in this mode.</p>
<p>In addition, they are done on a separate connection so that it's possible to have active cursors when doing an insert.</p>
<p>When using &quot;DBIx::Class::Storage::DBI::Sybase::ASE::NoBindVars&quot; transactions are unnecessary and not used, as there are no concurrency issues with SELECT @@IDENTITY which is a session variable.</p> <h2>TRANSACTIONS</h2>
<p>Due to limitations of the TDS protocol and DBD::Sybase, you cannot begin a transaction while there are active cursors, nor can you use multiple active cursors within a transaction. An active cursor is, for example, a ResultSet that has been executed using &quot;next&quot; or &quot;first&quot; but has not been exhausted or reset.</p>
<p>For example, this will not work:</p>

<pre>  $schema-&gt;txn_do(sub {
    my $rs = $schema-&gt;resultset('Book');
    while (my $result = $rs-&gt;next) {
      $schema-&gt;resultset('MetaData')-&gt;create({
        book_id =&gt; $result-&gt;id,
        ...
      });
    }
  });
</pre>
<p>This won't either:</p>

<pre>  my $first_row = $large_rs-&gt;first;
  $schema-&gt;txn_do(sub { ... });
</pre>
<p>Transactions done for inserts in &quot;AutoCommit&quot; mode when placeholders are in use are not affected, as they are done on an extra database handle.</p>
<p>Some workarounds:</p>
<ul> <li>use DBIx::Class::Storage::DBI::Replicated</li> <li>connect another Schema</li> <li>load the data from your cursor with &quot;all&quot; in DBIx::Class::ResultSet</li>
</ul> <h2>MAXIMUM CONNECTIONS</h2>
<p>The TDS protocol makes separate connections to the server for active statements in the background. By default the number of such connections is limited to 25, on both the client side and the server side.</p>
<p>This is a bit too low for a complex DBIx::Class application, so on connection the client side setting is set to 256 (see &quot;maxConnect&quot; in DBD::Sybase.) You can override it to whatever setting you like in the DSN.</p>
<p>See &lt;http://infocenter.sybase.com/help/index.jsp?topic=/com.sybase.help.ase_15.0.sag1/html/sag1/sag1272.htm&gt; for information on changing the setting on the server side.</p> <h2>DATES</h2>
<p>See &quot;connect_call_datetime_setup&quot; to setup date formats for DBIx::Class::InflateColumn::DateTime.</p> <h2>LIMITED QUERIES</h2>
<p>Because ASE does not have a good way to limit results in SQL that works for all types of queries, the limit dialect is set to GenericSubQ.</p>
<p>Fortunately, ASE and DBD::Sybase support cursors properly, so when GenericSubQ is too slow you can use the software_limit DBIx::Class::ResultSet attribute to simulate limited queries by skipping over records.</p> <h2>TEXT/IMAGE COLUMNS</h2>
<p>DBD::Sybase compiled with FreeTDS will <b>NOT</b> allow you to insert or update &quot;TEXT/IMAGE&quot; columns.</p>
<p>Setting &quot;$dbh-&gt;{LongReadLen}&quot; will also not work with FreeTDS use either:</p>

<pre>  $schema-&gt;storage-&gt;dbh-&gt;do(&quot;SET TEXTSIZE $bytes&quot;);
</pre>
<p>or</p>

<pre>  $schema-&gt;storage-&gt;set_textsize($bytes);
</pre>
<p>instead.</p>
<p>However, the &quot;LongReadLen&quot; you pass in connect_info is used to execute the equivalent &quot;SET TEXTSIZE&quot; command on connection.</p>
<p>See &quot;connect_call_blob_setup&quot; for a connect_info setting you need to work with &quot;IMAGE&quot; columns.</p> <h2>BULK API</h2>
<p>The experimental DBD::Sybase Bulk API support is used for populate in <b>void</b> context, in a transaction on a separate connection.</p>
<p>To use this feature effectively, use a large number of rows for each populate call, eg.:</p>

<pre>  while (my $rows = $data_source-&gt;get_100_rows()) {
    $rs-&gt;populate($rows);
  }
</pre>
<p><b>NOTE:</b> the add_columns calls in your &quot;Result&quot; classes <b>must</b> list columns in database order for this to work. Also, you may have to unset the &quot;LANG&quot; environment variable before loading your app, as &quot;BCP -Y&quot; is not yet supported in DBD::Sybase .</p>
<p>When inserting IMAGE columns using this method, you'll need to use &quot;connect_call_blob_setup&quot; as well.</p> <h2>COMPUTED COLUMNS</h2>
<p>If you have columns such as:</p>

<pre>  created_dtm AS getdate()
</pre>
<p>represent them in your Result classes as:</p>

<pre>  created_dtm =&gt; {
    data_type =&gt; undef,
    default_value =&gt; \'getdate()',
    is_nullable =&gt; 0,
    inflate_datetime =&gt; 1,
  }
</pre>
<p>The &quot;data_type&quot; must exist and must be &quot;undef&quot;. Then empty inserts will work on tables with such columns.</p> <h2>TIMESTAMP COLUMNS</h2>
<p>&quot;timestamp&quot; columns in Sybase ASE are not really timestamps, see: &lt;http://dba.fyicenter.com/Interview-Questions/SYBASE/The_timestamp_datatype_in_Sybase_.html&gt;.</p>
<p>They should be defined in your Result classes as:</p>

<pre>  ts =&gt; {
    data_type =&gt; 'timestamp',
    is_nullable =&gt; 0,
    inflate_datetime =&gt; 0,
  }
</pre>
<p>The &quot;&lt;inflate_datetime =&quot; 0&gt;&gt; is necessary if you use DBIx::Class::InflateColumn::DateTime, and most people do, and still want to be able to read these values.</p>
<p>The values will come back as hexadecimal.</p> <h2>TODO</h2>
<ul> <li>Transitions to AutoCommit=0 (starting a transaction) mode by exhausting any active cursors, using eager cursors.</li> <li>Real limits and limited counts using stored procedures deployed on startup.</li> <li>Blob update with a LIKE query on a blob, without invalidating the WHERE condition.</li> <li>bulk_insert using prepare_cached (see comments.)</li>
</ul> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
