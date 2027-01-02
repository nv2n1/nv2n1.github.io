---
title: "Alzabo::RDBMSRules(3)"
name: "alzabo-rdbmsrules"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-rdbmsrules/"
description: "Alzabo::RDBMSRules – Base class for Alzabo RDBMS rulesets"
---

<p><br/>
sub reverse_engineer {
<br/> my $self = shift;
<br/> my $schema = shift;</p>
<pre>    my $dbh = $schema-&gt;driver-&gt;handle;
    foreach my $table ( $dbh-&gt;tables )
    {
        my $t = $schema-&gt;make_table( name =&gt; $table );
        $self-&gt;reverse_engineer_table($t);
    }
}
</pre>
<p>sub reverse_engineer_table { <br/> my $self = shift; <br/> my $table = shift;</p>

<pre>    my $dbh = $table-&gt;schema-&gt;driver-&gt;handle;
    my $sth = $dbh-&gt;column_info( undef, $table-&gt;schema-&gt;name, $table-&gt;name, undef );
    while ( my $col_info = $sth-&gt;fetchrow_hashref )
    {
        use Data::Dumper; warn Dumper $col_info;
        my %attr = ( name     =&gt; $col_info-&gt;{COLUMN_NAME},
                     type     =&gt; $col_info-&gt;{TYPE_NAME},
                     nullable =&gt; $col_info-&gt;{NULLABLE} ? 1 : 0,
                   );
        $attr{size} =
            $col_info-&gt;{COLUMN_SIZE} if $col_info-&gt;{COLUMN_SIZE};
        $attr{precision} =
            $col_info-&gt;{DECIMAL_DIGITS} if $col_info-&gt;{DECIMAL_DIGITS};
        $attr{default} =
            $col_info-&gt;{COLUMN_DEF} if defined $col_info-&gt;{COLUMN_DEF};
        $attr{comment} =
            $col_info-&gt;{REMARKS} if defined $col_info-&gt;{REMARKS};
        $table-&gt;make_column(%attr);
    }
    $self-&gt;reverse_engineer_table_primary_key($table);
}
</pre>
<p>sub reverse_engineer_table_primary_key { <br/> my $self = shift; <br/> my $table = shift;</p>

<pre>    my $dbh = $table-&gt;schema-&gt;driver-&gt;handle;
    my $sth = $dbh-&gt;column_info( undef, $table-&gt;schema-&gt;name, $table-&gt;name );
    while ( my $pk_info = $sth-&gt;fetchrow_hashref )
    {
        $table-&gt;add_primary_key( $table-&gt;column( $pk_info-&gt;{COLUMN_NAME} ) );
    }
}
</pre> <h2>NAME</h2>
<p>Alzabo::RDBMSRules - Base class for Alzabo RDBMS rulesets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::RDBMSRules;
  my $rules = Alzabo::RDBMSRules( rules =&gt; 'MySQL' );</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base class for all &quot;Alzabo::RDBMSRules&quot; modules. To instantiate a subclass call this class's &quot;new()&quot; method. See the &quot;SUBCLASSING Alzabo::RDBMSRules&quot; section for information on how to make a ruleset for the RDBMS of your choice.</p> <h2>METHODS</h2> <h3>available</h3>
<p>A list of names representing the available &quot;Alzabo::RDBMSRules&quot; subclasses. Any one of these names would be appropriate as the &quot;rdbms&quot; parameter for the &quot;Alzabo::RDBMSRules-&gt;new()&quot; method.</p> <h3>new</h3>
<p>The constructor always accepts one parameter, &quot;rdbms&quot;, which is the name of the RDBMS to be used.</p>
<p>Some subclasses may accept additional values.</p>
<p>The constructor returns a new &quot;Alzabo::RDBMSRules&quot; object of the appropriate subclass.</p>
<p>Throws: &quot;Alzabo::Exception::Eval&quot;</p> <h3>schema_sql (&quot;Alzabo::Create::Schema&quot; object)</h3>
<p>Returns a list of SQL statements which would create the given schema.</p> <h3>index_sql (&quot;Alzabo::Create::Index&quot; object)</h3>
<p>Returns a list of SQL statements to create the specified index.</p> <h3>drop_table_sql (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Returns a list of SQL statements to drop the specified table.</p> <h3>drop_index_sql (&quot;Alzabo::Create::Index&quot; object)</h3>
<p>Returns a list of SQL statements to drop the specified index.</p> <h3>schema_sql_diff</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Schema&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Schema&quot; object</li>
</ul>
<p>This method compares the two schema objects and returns an array of SQL statements which turn the &quot;old&quot; schema into the &quot;new&quot; one.</p> <h3>table_sql_diff</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Table&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Table&quot; object</li>
</ul>
<p>This method compares the two table objects and returns an array of SQL statements which turn the &quot;old&quot; table into the &quot;new&quot; one.</p> <h3>type_is_numeric (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is numeric (integer or floating point).</p> <h3>quote_identifiers</h3>
<p>Returns true or false to indicate whether or not the generated DDL SQL statements should have their identifiers quoted or not. This may be overridden by subclasses. It defaults to false.</p> <h3>can_alter_table_name</h3>
<p>If this is true, then when syncing a schema, the object will call &quot;alter_table_name_sql()&quot; to change the table's name. Otherwise it will call &quot;recreate_table_sql()&quot;.</p> <h3>can_alter_column_name</h3>
<p>If this is true, then when syncing a schema, the object will call &quot;alter_column_name_sql()&quot; to change the table's name. Otherwise it will call &quot;recreate_table_sql()&quot;.</p> <h3>Virtual Methods</h3>
<p>The following methods are not implemented in the &quot;Alzabo::RDBMSRules&quot; class itself and must be implemented in its subclasses.</p> <h3>column_types</h3>
<p>Returns a list of valid column types.</p> <h3>feature ($feature)</h3>
<p>Given a string defining a feature, this method indicates whether or not the given RDBMS supports that feature. By default, this method always returns false unless overridden in the subclass.</p>
<p>Features that may be asked for:</p>
<ul> <li>extended_column_types <p>Column types that must be input directly from a user, as opposed to being chosen from a list. MySQL's ENUM and SET types are examples of such types.</p> </li> <li>index_column_prefixes <p>MySQL supports the notion of column prefixes in indexes, allowing you to index only a portion of a large text column.</p> </li> <li>fulltext_indexes <p>This should be self-explanatory.</p> </li> <li>functional_indexes <p>Indexes on functions, as supported by PostgreSQL.</p> </li>
</ul> <h3>validate_schema_name (&quot;Alzabo::Schema&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the schema's name is not valid.</p> <h3>validate_table_name (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the table's name is not valid.</p> <h3>validate_column_name (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the column's name is not valid.</p> <h3>validate_column_type ($type_as_string)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the type is not valid.</p>
<p>This method returns a canonized version of the type.</p> <h3>validate_column_length (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the length or precision is not valid for the given column.</p> <h3>validate_column_attribute</h3>
<p>This method takes two parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>attribute =&gt; $attribute</li>
</ul>
<p>This method is a bit different from the others in that it takes an existing column object and a <b>potential</b> attribute.</p>
<p>It throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the attribute is is not valid for the column.</p> <h3>validate_primary_key (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the column is not a valid primary key for its table.</p> <h3>validate_sequenced_attribute (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the column cannot be sequenced.</p> <h3>validate_index (&quot;Alzabo::Create::Index&quot; object)</h3>
<p>Throws an &quot;Alzabo::Exception::RDBMSRules&quot; if the index is not valid.</p> <h3>table_sql (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Returns an array of SQL statements to create the specified table.</p> <h3>column_sql (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Returns an array of SQL statements to create the specified column.</p> <h3>foreign_key_sql (&quot;Alzabo::Create::ForeignKey&quot; object)</h3>
<p>Returns an array of SQL statements to create the specified foreign key.</p> <h3>drop_column_sql (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Returns an array of SQL statements to drop the specified column.</p> <h3>drop_foreign_key_sql (&quot;Alzabo::Create::ForeignKey&quot; object)</h3>
<p>Returns an array of SQL statements to drop the specified foreign key.</p> <h3>column_sql_add (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Returns an array of SQL statements to add the specified column.</p> <h3>column_sql_diff</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Column&quot; object</li>
</ul>
<p>This method compares the two table objects and returns an array of SQL statements which turn the &quot;old&quot; table into the &quot;new&quot; one.</p> <h3>index_sql_diff</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Index&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Index&quot; object</li>
</ul>
<p>This method compares the two index objects and returns an array of SQL statements which turn the &quot;old&quot; index into the &quot;new&quot; one.</p> <h3>alter_primary_key_sql</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Table&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Table&quot; object</li>
</ul>
<p>This method compares the two table objects and returns an array of SQL statements which alter the &quot;old&quot; one's primary key to match the &quot;new&quot; one's.</p> <h3>alter_table_name_sql (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Given a table, this method is expected to change the table's name from &quot;$table-&gt;former_name&quot; to &quot;$table-&gt;name&quot;. This will only be called if the rules object returns true for &quot;can_alter_table_name()&quot;.</p> <h3>alter_column_name_sql (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Given a column, this method is expected to change the table's name from &quot;$column-&gt;former_name&quot; to &quot;$column-&gt;name&quot;. This will only be called if the rules object returns true for &quot;can_alter_column_name()&quot;.</p> <h3>recreate_table_sql</h3>
<p>This method takes two parameters:</p>
<ul> <li>new =&gt; &quot;Alzabo::Create::Table&quot; object</li> <li>old =&gt; &quot;Alzabo::Create::Table&quot; object</li>
</ul>
<p>This method is expected to drop the old table and create the new one.</p>
<p>However, it <b>must</b> preserve all the data stored in the old table, excluding data in columns that are being dropped. Additionally, if there are sequences associated with columns in the old table, they should not be dropped.</p>
<p>This method will only be called if either &quot;can_alter_table_name()&quot; or &quot;can_alter_column_name()&quot; return false.</p> <h3>reverse_engineer (&quot;Alzabo::Create::Schema&quot; object)</h3>
<p>Given a schema object (which presumably has no tables), this method uses the schema's &quot;Alzabo::Driver&quot; object to connect to an existing database and reverse engineer it into the appropriate Alzabo objects.</p> <h3>type_is_integer (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is an integer type.</p> <h3>type_is_floating_point (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a floating point type.</p> <h3>type_is_character (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a character type. This is defined as any type which is defined to store text, regardless of length.</p> <h3>type_is_date (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a date type. This is <b>not</b> true for datetime types.</p> <h3>type_is_datetime (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a datetime type. This is <b>not</b> true for date types.</p> <h3>type_is_time (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a time type. This is <b>not</b> true for datetime types.</p> <h3>type_is_time_interval (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean indicating whether or not the column is a time interval type.</p> <h2>SUBCLASSING Alzabo::RDBMSRules</h2>
<p>To create a subclass of &quot;Alzabo::RDBMSRules&quot; for your particular RDBMS is fairly simple.</p>
<p>Here's a sample header to the module using a fictional RDBMS called FooDB:</p>

<pre> package Alzabo::RDBMSRules::FooDB;
 use strict;
 use vars qw($VERSION);
 use Alzabo::RDBMSRules;
 use base qw(Alzabo::RDBMSRules);
</pre>
<p>The next step is to implement a &quot;new()&quot; method and the methods listed under the section &quot;Virtual Methods&quot;. The new method should look a bit like this:</p>

<pre> 1:  sub new
 2:  {
 3:      my $proto = shift;
 4:      my $class = ref $proto || $proto;
 5:      my %p = @_;
 6:
 7:      my $self = bless {}, $self;
 8:
 9:      return $self;
 10:  }
</pre>
<p>The hash %p contains any values passed to the &quot;Alzabo::RDBMSRules-&gt;new&quot; method by its caller.</p>
<p>Lines 1-7 should probably be copied verbatim into your own &quot;new&quot; method. Line 5 can be deleted if you don't need to look at the parameters.</p>
<p>The rest of your module should simply implement the methods listed under the &quot;Virtual Methods&quot; section of this documentation.</p>
<p>Look at the included &quot;Alzabo::RDBMSRules&quot; subclasses for examples. Feel free to contact me for further help if you get stuck. Please tell me what database you're attempting to implement, and include the code you've written so far.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;dave@urth.org&gt;</p>
