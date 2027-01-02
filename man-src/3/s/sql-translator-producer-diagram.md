---
title: "SQL::Translator::Producer::Diagram(3)"
name: "sql-translator-producer-diagram"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-diagram/"
description: "SQL::Translator::Producer::Diagram – ER diagram producer for SQL::Translator"
---

<p>SQL::Translator::Producer::Diagram – ER diagram producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<p>Use via SQL::Translator:</p><pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new(
      from          =&gt; 'MySQL',
      to            =&gt; 'Diagram',
      producer_args =&gt; {
          # All args are optional
          out_file         =&gt; 'schema.png',# if not provided will return from translate()
          output_type      =&gt; 'png',       # is default or 'jpeg'
          title            =&gt; 'My Schema', # default is filename
          font_size        =&gt; 'medium',    # is default or 'small,' 'large'
          imap_file        =&gt; '',          # filename to write image map coords
          imap_url         =&gt; '',          # base URL for image map
          gutter           =&gt; 30           # is default, px distance b/w cols
          num_columns      =&gt; 5,           # the number of columns
          no_lines         =&gt; 1,           # do not draw lines to show FKs
          add_color        =&gt; 1,           # give it some color
          show_fk_only     =&gt; 1,           # show only fields used in FKs
          join_pk_only     =&gt; 1,           # use only primary keys to figure PKs
          natural_join     =&gt; 1,           # intuit FKs if not defined
          skip_fields      =&gt; [...],       # list* of field names to exclude
          skip_tables      =&gt; [...],       # list* of table names to exclude
          skip_tables_like =&gt; [...],       # list* of regexen to exclude tables
      }
  ) or die SQL::Translator-&gt;error;
  $t-&gt;translate;</code></pre><p>* "list" can be either an array-ref or a comma-separated string</p><h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
