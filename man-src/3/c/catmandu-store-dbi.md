---
title: "Catmandu::Store::DBI(3)"
name: "catmandu-store-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-dbi/"
description: "Catmandu::Store::DBI – A Catmandu::Store backed by DBI"
---

<p>Catmandu::Store::DBI – A Catmandu::Store backed by DBI</p> <h2>VERSION</h2>
<p>Version 0.0424</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu import JSON to DBI --data_source SQLite:mydb.sqlite &lt; data.json
    # Or via a configuration file
    $ cat catmandu.yml
    ---
    store:
       mydb:
         package: DBI
         options:
            data_source: "dbi:mysql:database=mydb"
            username: xyz
            password: xyz
    ...
    $ catmandu import JSON to mydb &lt; data.json
    $ catmandu export mydb to YAML &gt; data.yml
    $ catmandu export mydb --id 012E929E-FF44-11E6-B956-AE2804ED5190 to JSON &gt; record.json
    $ catmandu count mydb
    $ catmandy delete mydb
    # From perl
    use Catmandu::Store::DBI;
    my $store = Catmandu::Store::DBI-&gt;new(
        data_source =&gt; 'DBI:mysql:database=mydb', # prefix "DBI:" optional
        username =&gt; 'xyz', # optional
        password =&gt; 'xyz', # optional
    );
    my $obj1 = $store-&gt;bag-&gt;add({ name =&gt; 'Patrick' });
    printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
    # Force an id in the store
    my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
    my $obj3 = $store-&gt;bag-&gt;get('test123');
    $store-&gt;bag-&gt;delete('test123');
    $store-&gt;bag-&gt;delete_all;
    # All bags are iterators
    $store-&gt;bag-&gt;each(sub { ... });
    $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::DBI is a Perl package that can store data into DBI backed databases. The database as a whole is a 'store' Catmandu::Store. Databases tables are 'bags' (Catmandu::Bag).</p>
<p>Databases need to be preconfigured for accepting Catmandu data. When no specialized Catmandu tables exist in a database then Catmandu will create them automatically. See &quot;DATABASE CONFIGURATION&quot; below.</p>
<p>DO NOT USE Catmandu::Store::DBI on an existing database! Tables and data can be deleted and changed.</p> <h2>LIMITATIONS</h2>
<p>Currently only MySQL, Postgres and SQLite are supported. Text columns are also assumed to be utf-8.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>data_source</dt> 
<dd>Required. The connection parameters to the database. See DBI for more information. <p>Examples:</p>  <pre>      dbi:mysql:foobar   &lt;= a local mysql database 'foobar'
      dbi:Pg:dbname=foobar;host=myserver.org;port=5432 &lt;= a remote PostGres database
      dbi:SQLite:mydb.sqlite &lt;= a local SQLLite file based database mydb.sqlite
      dbi:Oracle:host=myserver.org;sid=data01 &lt;= a remote Oracle database
    </pre> <p>Drivers for each database need to be available on your computer. Install then with:</p>  <pre>    cpanm DBD::mysql
    cpanm DBD::Pg
    cpanm DBD::SQLite
    </pre> </dd> 
<dt>user</dt> 
<dd>Optional. A user name to connect to the database</dd> 
<dt>password</dt> 
<dd>Optional. A password for connecting to the database</dd> 
<dt>default_order</dt> 
<dd>Optional. Default the default sorting of results when returning an iterator. Choose 'ID' to order on the configured identifier field, 'NONE' to skip all ordering, or &quot;$field&quot; where $field is the name of a table column. By default set to 'ID'.</dd>
</dl> <h2>DATABASE CONFIGURATION</h2>
<p>When no tables exists for storing data in the database, then Catmandu will create them. By default tables are created for each Catmandu::Bag which contain an '_id' and 'data' column.</p>
<p>This behavior can be changed with mapping option:</p>

<pre>    my $store = Catmandu::Store::DBI-&gt;new(
        data_source =&gt; 'DBI:mysql:database=test',
        bags =&gt; {
            # books table
            books =&gt; {
                mapping =&gt; {
                    # these keys will be directly mapped to columns
                    # all other keys will be serialized in the data column
                    title =&gt; {type =&gt; 'string', required =&gt; 1, column =&gt; 'book_title'},
                    isbn =&gt; {type =&gt; 'string', unique =&gt; 1},
                    authors =&gt; {type =&gt; 'string', array =&gt; 1}
                }
            }
        }
    );
</pre>
<p>For keys that have a corresponding table column configured, the method 'select' of class Catmandu::Store::DBI::Bag provides a more efficiënt way to query records.</p>
<p>See Catmandu::Store::DBI::Bag for more information.</p> <h3>Column types</h3>
<dl> 
<dt>string</dt> 
 
<dt>integer</dt> 
 
<dt>binary</dt> 
 
<dt>datetime</dt> 
<dd>Only MySQL, PostgreSQL</dd> 
<dt>datetime_milli</dt> 
<dd>Only MySQL, PostgreSQL</dd> 
<dt>json</dt> 
<dd>Only PostgreSQL <p>This is mapped internally to postgres field of type &quot;jsonb&quot;.</p> <p>Please use the serializer Catmandu::Serializer::json_string,</p> <p>if you choose to store the perl data structure into this type of field.</p> <p>Reasons:</p> <p>* there are several types of serializers. E.g. serializer &quot;messagepack&quot; <br/> produces a string that is not accepted by a jsonb field in postgres</p> <p>* the default serializer Catmandu::Serializer::json converts the perl data structure to a binary json string, <br/> and the DBI client reencodes that utf8 string (because jsonb is a sort of text field), <br/> so you end up having a double encoded string.</p> </dd>
</dl> <h3>Column options</h3>
<dl> 
<dt>column</dt> 
<dd>Name of the table column if it differs from the key in your data.</dd> 
<dt>array</dt> 
<dd>Boolean option, default is 0. Note that this is only supported for PostgreSQL.</dd> 
<dt>unique</dt> 
<dd>Boolean option, default is 0.</dd> 
<dt>index</dt> 
<dd>Boolean option, default is 0. Ignored if &quot;unique&quot; is true.</dd> 
<dt>required</dt> 
<dd>Boolean option, default is 0.</dd>
</dl> <h2>AUTO RECONNECT</h2>
<p>This library automatically connects to the underlying</p>
<p>database, and reconnects when that connection is lost.</p>
<p>There is one exception though: when the connection is lost</p>
<p>in the middle of a transaction, this is skipped and</p>
<p>a Catmandu::Error is thrown. Reconnecting during a</p>
<p>transaction would have returned a new transaction,</p>
<p>and (probably?) committed the lost transaction</p>
<p>contrary to your expectation. There is actually no way to</p>
<p>recover from that, so throwing an error seemed</p>
<p>liked to a &quot;good&quot; way to solve that.</p>
<p>In order to avoid this situation, try to avoid</p>
<p>a big time lap between database actions during</p>
<p>a transaction, as your server may have thrown</p>
<p>you out.</p>
<p>P.S. the mysql option &quot;mysql_auto_reconnect&quot;</p>
<p>does NOT automatically reconnect during a transaction</p>
<p>exactly for this reason.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, DBI</p>
