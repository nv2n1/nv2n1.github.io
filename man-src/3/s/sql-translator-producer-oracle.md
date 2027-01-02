---
title: "SQL::Translator::Producer::Oracle(3)"
name: "sql-translator-producer-oracle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-oracle/"
description: "SQL::Translator::Producer::Oracle – Oracle SQL producer"
---

<p>SQL::Translator::Producer::Oracle – Oracle SQL producer</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'Oracle' );
  print $translator-&gt;translate( $file );</code></pre><h2>DESCRIPTION</h2>
<p>Creates an SQL DDL suitable for Oracle.</p> <h2>producer_args</h2>
<dl> 
<dt>delay_constraints</dt> 
<dd>This option remove the primary key and other key constraints from the CREATE TABLE statement and adds ALTER TABLEs at the end with it.</dd> 
<dt>quote_field_names</dt> 
<dd>Controls whether quotes are being used around column names in generated DDL.</dd> 
<dt>quote_table_names</dt> 
<dd>Controls whether quotes are being used around table, sequence and trigger names in generated DDL.</dd>
</dl> <h2>NOTES</h2> <h3>Autoincremental primary keys</h3>
<p>This producer uses sequences and triggers to autoincrement primary key columns, if necessary. SQLPlus and DBI expect a slightly different syntax of CREATE TRIGGER statement. You might have noticed that this producer returns a scalar containing all statements concatenated by newlines or an array of single statements depending on the context (scalar, array) it has been called in.</p>
<p>SQLPlus expects following trigger syntax:</p>

<pre>    CREATE OR REPLACE TRIGGER ai_person_id
    BEFORE INSERT ON person
    FOR EACH ROW WHEN (
     new.id IS NULL OR new.id = 0
    )
    BEGIN
     SELECT sq_person_id.nextval
     INTO :new.id
     FROM dual;
    END;
    /
</pre>
<p>Whereas if you want to create the same trigger using &quot;do&quot; in DBI, you need to omit the last slash:</p>

<pre>    my $dbh = DBI-&gt;connect('dbi:Oracle:mysid', 'scott', 'tiger');
    $dbh-&gt;do(&quot;
        CREATE OR REPLACE TRIGGER ai_person_id
        BEFORE INSERT ON person
        FOR EACH ROW WHEN (
         new.id IS NULL OR new.id = 0
        )
        BEGIN
         SELECT sq_person_id.nextval
         INTO :new.id
         FROM dual;
        END;
    &quot;);
</pre>
<p>If you call this producer in array context, we expect you want to process the returned array of statements using DBI like &quot;deploy&quot; in DBIx::Class::Schema does.</p>
<p>To get this working we removed the slash in those statements in version 0.09002 of SQL::Translator when called in array context. In scalar context the slash will be still there to ensure compatibility with SQLPlus.</p> <h2>CREDITS</h2>
<p>Mad props to Tim Bunce for much of the logic stolen from his &quot;mysql2ora&quot; script.</p> <h2>AUTHORS</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;, Alexander Hartmaier &lt;abraxxa@cpan.org&gt;, Fabien Wernli &lt;faxmodem@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, DDL::Oracle, mysql2ora.</p>
