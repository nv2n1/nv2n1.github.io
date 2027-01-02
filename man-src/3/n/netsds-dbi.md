---
title: "NetSDS::DBI(3)"
name: "netsds-dbi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-dbi/"
description: "NetSDS::DBI – DBI wrapper for NetSDS"
---

<p>NetSDS::DBI – DBI wrapper for NetSDS</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::DBI;
        $dbh = NetSDS::DBI-&gt;new(
                dsn    =&gt; 'dbi:Pg:dbname=test;host=127.0.0.1;port=5432',
                login  =&gt; 'user',
                passwd =&gt; 'topsecret',
        );
        print $db-&gt;call("select md5(?)", 'zuka')-&gt;fetchrow_hashref-&gt;{md5};</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::DBI&quot; module provides wrapper around DBI module.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd> <pre>    $dbh = NetSDS::DBI-&gt;new(
                dsn    =&gt; 'dbi:Pg:dbname=test;host=127.0.0.1;port=5432',
                login  =&gt; 'user',
                passwd =&gt; 'topsecret',
        );
    </pre> </dd> 
<dt><b>dbh()</b> - DBI connection handler accessor</dt> 
<dd>Returns: DBI object <p>This method provides accessor to DBI object and for low level access to database specific methods.</p> <p>Example (access to specific method):</p>  <pre>        my $quoted = $db-&gt;dbh-&gt;quote_identifier(undef, 'auth', 'services');
        # $quoted contains &quot;auth&quot;.&quot;services&quot; now
    </pre> </dd> 
<dt><b>call($sql, </b><b>@bind_params</b><b>)</b> - prepare and execute SQL query</dt> 
<dd>Method call() implements the following functionality:  <pre>        * check connection to DBMS and restore it
        * prepare chached SQL statement
        * execute statement with bind parameters
    </pre> <p>Parameters:</p>  <pre>        * SQL query with placeholders
        * bind parameters
    </pre> <p>Return:</p>  <pre>        * statement handler from DBI
    </pre> <p>Example:</p>  <pre>        $sth = $dbh-&gt;call(&quot;select * from users&quot;);
        while (my $row = $sth-&gt;fetchrow_hashref()) {
                print $row-&gt;{username};
        }
    </pre> </dd> 
<dt><b>fetch_call($sql, </b><b>@params</b><b>)</b> - call and fetch result</dt> 
<dd>Paramters: SQL query, parameters <p>Returns: arrayref of records as hashrefs</p> <p>Example:</p>  <pre>        # SQL DDL script:
        # create table users (
        #       id serial,
        #       login varchar(32),
        #       passwd varchar(32)
        # );
        # Now we fetch all data to perl structure
        my $table_data = $db-&gt;fetch_call(&quot;select * from users&quot;);
        # Process this data
        foreach my $user (@{$table_data}) {
                print &quot;User ID: &quot; . $user-&gt;{id};
                print &quot;Login: &quot; . $user-&gt;{login};
        }
    </pre> </dd> 
<dt><b>begin()</b> - start transaction</dt> 
 
<dt><b>commit()</b> - commit transaction</dt> 
 
<dt><b>rollback()</b> - rollback transaction</dt> 
 
<dt><b>quote()</b> - quote SQL string</dt> 
<dd>Example:  <pre>        # Encode $str to use in queries
        my $str = &quot;some crazy' string; with (dangerous characters&quot;;
        $str = $db-&gt;quote($str);
    </pre> </dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>_add_sets()</b> - add initial SQL query</dt> 
<dd>Example:  <pre>    $obj-&gt;_add_sets(&quot;set search_path to myscheme&quot;);
    $obj-&gt;_add_sets(&quot;set client_encoding to 'UTF-8'&quot;);
    </pre> </dd> 
<dt><b>_add_attrs()</b> - add DBI handler attributes</dt> 
<dd> <pre>    $self-&gt;_add_attrs(AutoCommit =&gt; 1);
    </pre> </dd> 
<dt><b>_check_connection()</b> - ping and reconnect</dt> 
<dd>Internal method checking connection and implement reconnect</dd> 
<dt><b>_connect()</b> - connect to DBMS</dt> 
<dd>Internal method starting connection to DBMS</dd>
</dl> <h2>EXAMPLES</h2>
<p>samples/testdb.pl</p> <h2>SEE ALSO</h2>
<p>DBI, DBD::Pg</p> <h2>TODO</h2>
<p>1. Make module less PostgreSQL specific.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
