---
title: "sqlt-diff(1)"
name: "sqlt-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqlt-diff/"
description: "sqlt-diff – find the differences b/w two schemas"
---

<p>sqlt-diff – find the differences b/w two schemas</p> <h2>SYNOPSIS</h2>
<p>For help:</p><pre><code>  sqlt-diff -h|--help</code></pre><p>For a list of all valid parsers:</p><pre><code>  sqlt -l|--list</code></pre><p>To diff two schemas:</p><pre><code>  sqlt-diff [options] file_name1=parser1 file_name2=parser2</code></pre><p>Options:</p><pre><code>  -d|--debug   Show debugging info
  -t|--trace   Turn on tracing for Parse::RecDescent
  -c|--case-insensitive   Compare tables/columns case-insensitively
  --ignore-index-names    Ignore index name differences
  --ignore-constraint-names   Ignore constraint name differences
  --mysql_parser_version=&lt;#####&gt; Specify a target MySQL parser version
                                 for dealing with /*! comments
  --output-db=&lt;Producer&gt;  This Producer will be used instead of one
                          corresponding to parser1 to format output
                          for new tables
  --ignore-view-sql    Ignore view SQL differences
  --ignore-proc-sql    Ignore procedure SQL differences
  --no-batch-alters    Do not clump multile alters to the same table into a
                       single ALTER TABLE statement where possible.
  --quote=&lt;character&gt;  Use &lt;character&gt; to quote all table and field
                       names in statements</code></pre><h2>DESCRIPTION</h2>
<p>sqlt-diff is a utility for creating a file of SQL commands necessary to transform the first schema provided to the second. While not yet exhaustive in its ability to mutate the entire schema, it will report the following</p>
<ul> <li>New tables <p>Using the Producer class of the target (second) schema, any tables missing in the first schema will be generated in their entirety (fields, constraints, indices).</p> </li> <li>Missing/altered fields <p>Any fields missing or altered between the two schemas will be reported as:</p>  <pre>  ALTER TABLE &lt;table_name&gt;
    [DROP &lt;field_name&gt;]
    [CHANGE &lt;field_name&gt; &lt;datatype&gt; (&lt;size&gt;)] ;
    </pre> </li> <li>Missing/altered indices <p>Any indices missing or of a different type or on different fields will be indicated. Indices that should be dropped will be reported as such:</p>  <pre>  DROP INDEX &lt;index_name&gt; ON &lt;table_name&gt; ;
    </pre> <p>An index of a different type or on different fields will be reported as a new index as such:</p>  <pre>  CREATE [&lt;index_type&gt;] INDEX [&lt;index_name&gt;] ON &lt;table_name&gt;
    ( &lt;field_name&gt;[,&lt;field_name&gt;] ) ;
    </pre> </li>
</ul>
<p>ALTER, CREATE, DROP statements are created by SQL::Translator::Producer::*, see there for support/problems.</p>
<p>Currently (v0.0900), only MySQL is supported by this code.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, &lt;http://sqlfairy.sourceforge.net&gt;.</p>
