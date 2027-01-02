---
title: "SQL::Translator::Producer::SQLServer(3)"
name: "sql-translator-producer-sqlserver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-sqlserver/"
description: "SQL::Translator::Producer::SQLServer – MS SQLServer producer for SQL::Translator"
---

<p>SQL::Translator::Producer::SQLServer – MS SQLServer producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'SQLServer' );
  $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>This is currently a thin wrapper around the nextgen SQL::Translator::Generator::DDL::SQLServer DDL maker.</p> <h2>Extra Attributes</h2>
<dl> 
<dt>field.list</dt> 
<dd>List of values for an enum field.</dd>
</dl> <h2>TODO</h2>
<pre> * !! Write some tests !!
 * Reserved words list needs updating to SQLServer.
 * Triggers, Procedures and Views DO NOT WORK
    # Text of view is already a 'create view' statement so no need to
    # be fancy
    foreach ( $schema-&gt;get_views ) {
        my $name = $_-&gt;name();
        $output .= &quot;\n\n&quot;;
        $output .= &quot;--\n-- View: $name\n--\n\n&quot; unless $no_comments;
        my $text = $_-&gt;sql();
        $text =~ s/\r//g;
        $output .= &quot;$text\nGO\n&quot;;
    }
    # Text of procedure already has the 'create procedure' stuff
    # so there is no need to do anything fancy. However, we should
    # think about doing fancy stuff with granting permissions and
    # so on.
    foreach ( $schema-&gt;get_procedures ) {
        my $name = $_-&gt;name();
        $output .= &quot;\n\n&quot;;
        $output .= &quot;--\n-- Procedure: $name\n--\n\n&quot; unless $no_comments;
        my $text = $_-&gt;sql();
      $text =~ s/\r//g;
        $output .= &quot;$text\nGO\n&quot;;
    }
</pre> <h2>SEE ALSO</h2>
<p>SQL::Translator</p> <h2>AUTHORS</h2>
<p>See the included AUTHORS file: &lt;http://search.cpan.org/dist/SQL-Translator/AUTHORS&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 the SQL::Translator &quot;AUTHORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This code is free software and may be distributed under the same terms as Perl itself.</p>
