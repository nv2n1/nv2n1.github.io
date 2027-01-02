---
title: "SQL::Translator::Producer::TT::Table(3)"
name: "sql-translator-producer-tt-table"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-tt-table/"
description: "SQL::Translator::Producer::TT::Table – Produces output using the Template Toolkit from a SQL schema, per table."
---

<p>SQL::Translator::Producer::TT::Table – <br/> Produces output using the Template Toolkit from a SQL schema, per table.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Normal STDOUT version
  #
  my $translator     = SQL::Translator-&gt;new(
      from           =&gt; 'MySQL',
      filename       =&gt; 'foo_schema.sql',
      to             =&gt; 'TT::Table',
      producer_args  =&gt; {
          tt_table     =&gt; 'foo_table.tt',
      },
  );
  print $translator-&gt;translate;
  # To generate a file per table
  #
  my $translator     = SQL::Translator-&gt;new(
      from           =&gt; 'MySQL',
      filename       =&gt; 'foo_schema.sql',
      to             =&gt; 'TT::Table',
      producer_args  =&gt; {
          tt_table       =&gt; 'foo_table.tt.html',
          mk_files      =&gt; 1,
          mk_files_base =&gt; "./doc/tables",
          mk_file_ext   =&gt; ".html",
          on_exists     =&gt; "replace",
      },
  );
  #
  # ./doc/tables/ now contains the templated tables as $tablename.html
  #</code></pre><h2>DESCRIPTION</h2>
<p>Produces schema output using a given Template Tookit template, processing that template for each table in the schema. Optionally allows you to write the result for each table to a separate file.</p>
<p>It needs one additional producer_arg of &quot;tt_table&quot; which is the file name of the template to use. This template will be passed a template var of &quot;table&quot;, which is the current SQL::Translator::Schema::Table table we are producing, which you can then use to walk the schema via the methods documented in that module. You also get &quot;schema&quot; as a shortcut to the SQL::Translator::Schema for the table and &quot;translator&quot;, the SQL::Translator object for this parse in case you want to get access to any of the options etc set here.</p>
<p>Here's a brief example of what the template could look like:</p>

<pre>  [% table.name %]
  ================
  [% FOREACH field = table.get_fields %]
      [% field.name %]   [% field.data_type %]([% field.size %])
  [% END -%]
</pre>
<p>See <i>t/data/template/table.tt</i> for a more complete example.</p>
<p>You can also set any of the options used to initialize the Template object by adding them to your producer_args. See Template Toolkit docs for details of the options.</p>

<pre>  $translator          = SQL::Translator-&gt;new(
      to               =&gt; 'TT',
      producer_args    =&gt; {
          ttfile       =&gt; 'foo_template.tt',
          INCLUDE_PATH =&gt; '/foo/templates/tt',
          INTERPOLATE  =&gt; 1,
      },
  );
</pre>
<p>If you set &quot;mk_files&quot; and its additional options the producer will write a separate file for each table in the schema. This is useful for producing things like HTML documentation where every table gets its own page (you could also use TTSchema producer to add an index page). It's also particularly good for code generation where you want to produce a class file per table.</p> <h2>OPTIONS</h2>
<dl> 
<dt>tt_table</dt> 
<dd>File name of the template to run for each table.</dd> 
<dt>mk_files</dt> 
<dd>Set to true to output a file for each table in the schema (as well as returning the whole lot back to the Translalor and hence STDOUT). The file will be named after the table, with the optional &quot;mk_files_ext&quot; added and placed in the directory &quot;mk_files_base&quot;.</dd> 
<dt>mk_files_ext</dt> 
<dd>Extension (without the dot) to add to the filename when using mk_files.</dd> 
<dt>mk_files_base = DIR</dt> 
<dd>Dir to build the table files into when using mk_files. Defaults to the current directory.</dd> 
<dt>mk_file_dir</dt> 
<dd>Set true and if the file needs to written to a directory that doesn't exist, it will be created first.</dd> 
<dt>on_exists [Default:replace]</dt> 
<dd>What to do if we are running with mk_files and a file already exists where we want to write our output. One of &quot;skip&quot;, &quot;die&quot;, &quot;replace&quot;, &quot;insert&quot;. The default is die. <p><b>replace</b> - Over-write the existing file with the new one, clobbering anything already there.</p> <p><b>skip</b> - Leave the original file as it was and don't write the new version anywhere.</p> <p><b>die</b> - Die with an existing file error.</p> <p><b>insert</b> - Insert the generated output into the file between a set of special comments (defined by the following options.) Any code between the comments will be overwritten (ie the results from a previous produce) but the rest of the file is left alone (your custom code). This is particularly useful for code generation as it allows you to generate schema derived code and then add your own custom code to the file. Then when the schema changes you just re-produce to insert the new code.</p> </dd> 
<dt>insert_comment_start</dt> 
<dd>The comment to look for in the file when on_exists is &quot;insert&quot;. Default is &quot;SQLF INSERT START&quot;. Must appear on it own line, with only whitespace either side, to be recognised.</dd> 
<dt>insert_comment_end</dt> 
<dd>The end comment to look for in the file when on_exists is &quot;insert&quot;. Default is &quot;SQLF INSERT END&quot;. Must appear on it own line, with only whitespace either side, to be recognised.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Addison &lt;grommit@users.sourceforge.net&gt;.</p> <h2>TODO</h2>
<p>- Some tests for the various on exists options (they have been tested implicitly through use in a project but need some proper tests).</p>
<p>- More docs on code generation strategies.</p>
<p>- Better hooks for filename generation.</p>
<p>- Integrate with TT::Base and <br/> TTSchema.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator.</p>
