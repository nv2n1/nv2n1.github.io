---
title: "Alzabo::Runtime::InsertHandle(3)"
name: "alzabo-runtime-inserthandle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-inserthandle/"
description: "Alzabo::Runtime::InsertHandle – A handle representing an insert"
---

<p>Alzabo::Runtime::InsertHandle – A handle representing an insert</p> <h2>SYNOPSIS</h2>
<pre><code> my $handle =
     $table-&gt;insert_handle
         ( columns =&gt; [ $table-&gt;columns( 'name', 'job' ) ] );
 my $faye_row =
     $handle-&gt;insert( values =&gt;
                      { name =&gt; 'Faye',
                        job =&gt; 'HK Pop Chanteuse' } );
 my $guesch_row =
     $handle-&gt;insert( values =&gt;
                      { name =&gt; 'Guesch',
                        job =&gt; 'French Chanteuse and Dancer' } );</code></pre><h2>DESCRIPTION</h2>
<p>This object is analogous to a DBI statement handle, and can be used to insert multiple rows into a table more efficiently than repeatedly calling &quot;Alzabo::Runtime::Table-&gt;insert()&quot;.</p> <h2>METHODS</h2>
<p>Objects of this class provide one public method:</p> <h3>insert</h3>
<p>This method is used to insert a new row into a table.</p>
<p>It accepts the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>values <p>This should be a hash reference containing the values to be inserted into the table.</p> <p>If no value is given for a primary key column and the column is &quot;sequenced&quot; then the primary key will be auto-generated.</p> <p>If values are not provided for other columns which were given when &quot;Alzabo::Runtime::Table-&gt;insert_handle&quot; was called, this method first checks to see if a value was provided for the column when &quot;Alzabo::Runtime::Table-&gt;insert_handle&quot; was called. If none was provided, then the column's default value is used.</p> <p>If column values were passed to &quot;Alzabo::Runtime::Table-&gt;insert_handle&quot;, then these can be overridden by values passed to this method.</p> <p>It is not possible to override column values that were given as SQL functions when &quot;Alzabo::Runtime::Table-&gt;insert_handle&quot; was called.</p> </dd>
</dl>
<p>This method returns a new &quot;Alzabo::Runtime::Row&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Logic&quot;, &quot;Alzabo::Exception::Params&quot;</p>
