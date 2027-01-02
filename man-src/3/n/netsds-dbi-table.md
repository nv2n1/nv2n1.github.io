---
title: "NetSDS::DBI::Table(3)"
name: "netsds-dbi-table"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-dbi-table/"
description: "NetSDS::DBI::Table"
---

<p>NetSDS::DBI::Table</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::DBI::Table;
        my $q = NetSDS::DBI::Table-&gt;new(
                dsn    =&gt; 'dbi:Pg:dbname=netsdsdb;host=127.0.0.1',
                user   =&gt; 'netsds',
                passwd =&gt; 'test',
                table  =&gt; 'public.messages',
        ) or warn NetSDS::DBI::Table-&gt;errstr();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::DBI::Table&quot; module provides commonly used CRUD functionality for data stored in single database.</p>
<p>Main idea was that we can agree about some limitations:</p>
<p>* every such table contains &quot;id&quot; field that is primary key</p>
<p>* we use PostgreSQL DBMS with all it's features</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new([...])</b> - class constructor</dt> 
<dd> <pre>        my $tbl = NetSDS::DBI::Table-&gt;new(
                dsn =&gt; 'dbi:Pg:dbname=content',
                login =&gt; 'netsds',
                passwd =&gt; 'topsecret,
                table =&gt; 'content.meta',
        );
    </pre> </dd> 
<dt><b>fetch(%params)</b> - get records from table as array of hashrefs</dt> 
<dd>Paramters (hash): <p>* fields - fetch fields by list</p> <p>* filter - arrayref of SQL expressions like &quot;status = 'active'&quot; for &quot;WHERE&quot; clause</p> <p>* order - arrayref of SQL expressions like &quot;id desc&quot; for &quot;ORDER BY&quot; clause</p> <p>* limit - max number of records to fetch (LIMIT N)</p> <p>* offset - records to skip from beginning (OFFSET N)</p> <p>* for_update - records selected for further update within current transaction</p> <p>Returns: message as array of hashrefs</p> <p>Sample:</p>  <pre>        my @messages = $q-&gt;fetch(
                fields =&gt; ['id', 'now() as time'],
                filter =&gt; ['msg_status = 5', 'date_received &lt; now()'], # where msg_status=5 and date_received &lt; now()
                order  =&gt; ['id desc', 'src_addr'], # order by id desc, src_addr
                limit =&gt; 3, # fetch 3 records
                offset =&gt; 5, # from 6-th record
                for_update =&gt; 1, # for update
        )
    </pre> </dd> 
<dt><b>insert_row(%key_val_pairs)</b> - insert record into table</dt> 
<dd>Paramters: record fields as hash <p>Returns: id of inserted record</p>  <pre>        my $user_id = $tbl-&gt;insert_row(
                'login' =&gt; 'vasya',
                'password' =&gt; $encrypted_passwd,
        );
    </pre> </dd> 
<dt><b>insert(@records_list)</b> - mass insert</dt> 
<dd>Paramters: list of records (as hashrefs) <p>Returns: array of inserted records &quot;id&quot;</p> <p>This method allows mass insert of records.</p>  <pre>        my @user_ids = $tbl-&gt;insert(
                { login =&gt; 'vasya', password =&gt; $str1 },
                { login =&gt; 'masha', password =&gt; $str2 },
                { login =&gt; 'petya', password =&gt; $str3, active =&gt; 'false' },
        );
    </pre> <p><b>Warning!</b> This method use separate INSERT queries and in fact is only wrapper for multiple insert_row() calls. So it's not so fast as one insert but allows to use different key-value pairs for different records.</p> </dd> 
<dt><b>update_row($id, </b><b>%params</b><b>)</b> - update record parameters</dt> 
<dd>Paramters: id, new parameters as hash <p>Returns: updated record as hash</p> <p>Example:</p>  <pre>        my %upd = $table-&gt;update_row($msg_id,
                status =&gt; 'failed',
                dst_addr =&gt; '380121234567',
                );
    </pre> <p>After this %upd hash will contain updated table record.</p> </dd> 
<dt><b>update(%params)</b> - update records by filter</dt> 
<dd>Paramters: filter, new values  <pre>        $tbl-&gt;update(
                filter =&gt; ['active = true', 'created &gt; '2008-01-01'],
                set =&gt; {
                        info =&gt; 'Created after 2007 year',
                }
        );
    </pre> </dd> 
<dt><b>get_count(%params)</b> - retrieve number of records</dt> 
<dd>Just return total number of records by calling:  <pre>        # SELECT COUNT(id) FROM schema.table
        my $count = $tbl-&gt;get_count();
        my $count_active = $tbl-&gt;get_count(filter =&gt; ['active = true']);
    </pre> </dd> 
<dt><b>delete_by_id(@ids)</b> - delete records by identifier</dt> 
<dd>Paramters: list of record id <p>Returns: 1 if ok, undef if error</p> <p>Method deletes records from SQL table by it's identifiers.</p>  <pre>        if ($tbl-&gt;remove(5, 8 ,19)) {
                print &quot;Records successfully removed.&quot;;
        }
    </pre> </dd> 
<dt><b>delete(@filters)</b> - delete records</dt> 
<dd>Paramters: list of filters <p>Returns: 1 if ok, undef if error</p>  <pre>        $tbl-&gt;delete(
                'active = false',
                'expire &lt; now()',
        );
    </pre> </dd> 
<dt><b>get_fields()</b> - get list of fields</dt> 
<dd>Example:  <pre>        my @fields = @{ $tbl-&gt;get_fields() };
        print &quot;Table fields: &quot; . join (', ', @fields);
    </pre> </dd> 
<dt><b>has_field($field)</b> - check if field exists</dt> 
<dd>Paramters: field name <p>Example:</p>  <pre>        if ($tbl-&gt;has_field('uuid')) {
                $tbl-&gt;call(&quot;delete tbldata where uuid=?&quot;, $uuid);
        }
    </pre> <p><b>NOTE</b>: this method works only for restricted tables that use &quot;fields&quot; parameter at construction time.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See &quot;samples/test_db_table.pl&quot; script</p> <h2>BUGS</h2>
<p>Bad documentation</p> <h2>SEE ALSO</h2>
<p>NetSDS::DBI</p>
<p>&lt;http://en.wikipedia.org/wiki/Create,_read,_update_and_delete&gt;</p> <h2>TODO</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
