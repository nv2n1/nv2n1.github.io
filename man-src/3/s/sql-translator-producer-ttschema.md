---
title: "SQL::Translator::Producer::TTSchema(3)"
name: "sql-translator-producer-ttschema"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-ttschema/"
description: "SQL::Translator::Producer::TTSchema – Produces output using the Template Toolkit from a SQL schema"
---

<p>SQL::Translator::Producer::TTSchema – <br/> Produces output using the Template Toolkit from a SQL schema</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator     = SQL::Translator-&gt;new(
      from           =&gt; 'MySQL',
      filename       =&gt; 'foo_schema.sql',
      to             =&gt; 'TTSchema',
      producer_args  =&gt; {
          ttfile     =&gt; 'foo_template.tt',  # Template file to use
          # Extra template variables
          tt_vars     =&gt; {
              author =&gt; "Mr Foo",
          },
          # Template config options
          tt_conf     =&gt; {
              INCLUDE_PATH =&gt; '/foo/templates',
          },
      },
  );
  print $translator-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>Produces schema output using a given Template Tookit template.</p>
<p>It needs one additional producer arg of &quot;ttfile&quot; which is the file name of the template to use. This template will be passed a variable called &quot;schema&quot;, which is the &quot;SQL::Translator::Producer::Schema&quot; object created by the parser. You can then use it to walk the schema via the methods documented in that module.</p>
<p>Here's a brief example of what the template could look like:</p>

<pre>  database: [% schema.database %]
  tables:
  [% FOREACH table = schema.get_tables %]
      [% table.name %]
      ================
      [% FOREACH field = table.get_fields %]
          [% field.name %]   [% field.data_type %]([% field.size %])
      [% END -%]
  [% END %]
</pre>
<p>See <i>t/data/template/basic.tt</i> for a more complete example.</p>
<p>The template will also get the set of extra variables given as a hashref via the &quot;tt_vars&quot; producer arg. (Note that the old style of passing this config in the &quot;ttargs&quot; producer arg has been deprecated).</p>
<p>You can set any of the options used to initialize the Template object by adding a &quot;tt_conf&quot; producer arg. See Template Toolkit docs for details of the options. (Note that the old style of passing this config directly in the &quot;ttargs&quot; producer args has been deprecated).</p>

<pre>  $translator          = SQL::Translator-&gt;new(
      to               =&gt; 'TT',
      producer_args    =&gt; {
          ttfile       =&gt; 'foo_template.tt',
          tt_vars      =&gt; {},
          tt_conf      =&gt; {
            INCLUDE_PATH =&gt; '/foo/templates/tt',
            INTERPOLATE  =&gt; 1,
          }
      },
  );
</pre>
<p>You can use this producer to create any type of text output you like, even using it to create your own versions of what the other producers make. For example, you could create a template that translates the schema into MySQL's syntax, your own HTML documentation, your own Class::DBI classes (or some other code) -- the opportunities are limitless!</p> <h3>Producer Args</h3>
<dl> 
<dt>ttfile</dt> 
<dd>The template file to generate the output with.</dd> 
<dt>tt_vars</dt> 
<dd>A hash ref of extra variables you want to add to the template.</dd> 
<dt>tt_conf</dt> 
<dd>A hash ref of configuration options to pass to the Template object's constructor.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Addison &lt;grommit@users.sourceforge.net&gt;.</p> <h2>TODO</h2>
<p><b>More template vars?</b> e.g. [% tables %] as a shortcut for [% schema.get_tables %].</p> <h2>SEE ALSO</h2>
<p>SQL::Translator.</p>
