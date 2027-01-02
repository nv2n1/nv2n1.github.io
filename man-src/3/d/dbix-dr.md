---
title: "DBIx::DR(3)"
name: "dbix-dr"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dr/"
description: "DBIx::DR – easy DBI helper (perl inside SQL and blessed results)"
---

<p>DBIx::DR – easy DBI helper (perl inside SQL and blessed results)</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dbh = DBIx::DR-&gt;connect($dsn, $login, $passed);
    $dbh-&gt;perform(
        'UPDATE tbl SET a = 1 WHERE id = &lt;%= $id %&gt;',
        id =&gt; 123
    );
    my $rowset = $dbh-&gt;select(
        'SELECT * FROM tbl WHERE id IN (&lt;% list @$ids %&gt;)',
        ids =&gt; [ 123, 456 ]
    );
    my $rowset = $dbh-&gt;select(-f =&gt; 'sqlfile.sql.ep', ids =&gt; [ 123, 456 ]);
    while(my $row = $rowset-&gt;next) {
        print "id: %d, value: %s\n", $row-&gt;id, $row-&gt;value;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The package <i>extends</i> DBI and allows You:</p>
<ul> <li>to use perl inside Your SQL requests;</li> <li>to bless resultsets into Your package;</li> <li>to place Your SQL's into dedicated directory;</li> <li>to use usual DBI methods.</li>
</ul> <h2>Additional 'connect' options.</h2> <h3>dr_iterator</h3>
<p>A string describes iterator class. Default value is '<b>dbix-dr-iterator#new</b>' (decamelized string).</p> <h3>dr_item</h3>
<p>A string describes item (one row) class. Default value is '<b>dbix-dr-iterator-item#new</b>' (decamelized string).</p> <h3>dr_sql_dir</h3>
<p>Directory path to seek sql files (If You use dedicated SQLs).</p> <h3>dr_decode_errors</h3>
<p>Decode database errors into utf-8</p> <h3>dr_sql_utf8</h3>
<p>Default value: &quot;true&quot;. If true, it will open sql files with option &quot;:utf8&quot;.</p> <h2>METHODS</h2>
<p>All methods can receive the following arguments:</p>
<dl> 
<dt>-f =&gt; $sql_file_name</dt> 
<dd>It will load SQL-request from file. It will seek file in directory that was defined in dr_sql_dir param of connect. <p>You needn't to use suffixes (<b>.sql.ep</b>) here, but You can.</p> </dd> 
<dt>-item =&gt; 'decamelized_obj_define'</dt> 
<dd>It will bless (or construct) row into specified class. See below. Default value defined by dr_item argument of <b>DBI::connect</b>.</dd> 
<dt>-noitem</dt> 
<dd>Do not bless row into any class.</dd> 
<dt>-iterator =&gt; 'decamelized_obj_define'</dt> 
<dd>It will bless (or construct) rowset into specified class. Default value defined by dr_iterator argument of <b>DBI::connect</b>.</dd> 
<dt>-noiterator</dt> 
<dd>Do not bless rowset into any class.</dd> 
<dt>-noitem_iter</dt> 
<dd>Do not pass iterator as second argument to item constructor.</dd> 
<dt>-dbi =&gt; HASHREF</dt> 
<dd>Additional DBI arguments.</dd> 
<dt>-hash =&gt; FIELDNAME</dt> 
<dd>Selects into HASH. Iterator will operate by names (not numbers).</dd> 
<dt>-die =&gt; 0|1</dt> 
<dd>If <b>true</b> the method will die with SQL-request.</dd> 
<dt>-warn =&gt; 0|1</dt> 
<dd>If <b>true</b> the method will warn with SQL-request.</dd>
</dl> <h3>Decamelized strings</h3>
<p>Are strings that represent class [ and method ].</p>

<pre> foo_bar                =&gt; FooBar
 foo_bar#subroutine     =&gt; FooBar-&gt;subroutine
 foo_bar-baz            =&gt; FooBar::Baz
</pre> <h3>perform</h3>
<p>Does SQL-request like '<b>UPDATE</b>', '<b>INSERT</b>', etc.</p>

<pre>    $dbh-&gt;perform($sql, value =&gt; 1, other_value =&gt; 'abc');
    $dbh-&gt;perform(-f =&gt; $sql_file_name, value =&gt; 1, other_value =&gt; 'abc');
</pre> <h3>select</h3>
<p>Does SQL-request, pack results into iterator class. By default it uses DBIx::DR::Iterator class.</p>

<pre>    my $res = $dbh-&gt;select(-f =&gt; $sql_file_name, value =&gt; 1);
    while(my $row = $res-&gt;next) {
        printf &quot;RowId: %d, RowValue: %s\n&quot;, $row-&gt;id, $row-&gt;value;
    }
    my $row = $row-&gt;get(15);  # row 15
    my $res = $dbh-&gt;select(-f =&gt; $sql_file_name,
            value =&gt; 1, -hash =&gt; 'name');
    while(my $row = $res-&gt;next) {
        printf &quot;RowId: %d, RowName: %s\n&quot;, $row-&gt;id, $row-&gt;name;
    }
    my $row = $row-&gt;get('Vasya');  # row with name eq 'Vasya'
</pre> <h3>single</h3>
<p>Does SQL-request that returns one row. Pack results into item class. Does SQL-request, pack results (one row) into item class. By default it uses DBIx::DR::Iterator::Item class.</p> <h2>Template language</h2>
<p>You can use perl inside Your SQL requests:</p>

<pre>    % my $foo = 1;
    % my $bar = 2;
    &lt;% my $foo_bar = $foo + $bar %&gt;
    ..
    % use POSIX;
    % my $gid = POSIX::getgid;
</pre>
<p>There are two functions available inside perl:</p> <h3>quote</h3>
<p>Replaces argument to '<b>?</b>', add argument value into bindlist. You can also use shortcut '<b>=</b>' instead of the function.</p>
<p><b>Example 1</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = &lt;% quote $id %&gt;
</pre>
<p><b>Result</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = ?
</pre>
<p>and <b>bindlist</b> will contain <b>id</b> value.</p>
<p>If You use DBIx::DR::ByteStream in place of string the function will recall immediate function.</p>
<p><b>Example 2</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = &lt;%= $id %&gt;
</pre> <h3>immediate</h3>
<p>Replaces argument to its value. You can also use shortcut '<b>==</b>' instead of the function.</p>
<p><b>Example 1</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = &lt;% immediate $id %&gt;
</pre>
<p><b>Result</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = 123
</pre>
<p>Where 123 is <b>id</b> value.</p>
<p>Be carful! Using the operator You can produce code that will be amenable to SQL-injection.</p>
<p><b>Example 2</b></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        id = &lt;%== $id %&gt;
</pre> <h2>Helpers</h2>
<p>There are a few default helpers.</p> <h3>list</h3>
<p>Expands array into Your SQL request.</p>
<p><i>Example</i></p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        status IN (&lt;% list @$ids %&gt;)
</pre>
<p>Result</p>

<pre>    SELECT
        *
    FROM
        tbl
    WHERE
        status IN (?,?,? ...)
</pre>
<p>and <b>bindlist</b> will contain <b>ids</b> values.</p> <h3>hlist</h3>
<p>Expands array of hash into Your SQL request. The first argument can be a list of required keys. Places each group into brackets.</p>
<p><i>Example</i></p>

<pre>    INSERT INTO
        tbl
            ('a', 'b')
    VALUES
        &lt;% hlist ['a', 'b'] =&gt; @$inserts
</pre>
<p>Result</p>

<pre>    INSERT INTO
        tbl
            ('a', 'b')
    VALUES
        (?, ?), (?, ?) ...
</pre>
<p>and <b>bindlist</b> will contain all <b>inserts</b> values.</p> <h3>include</h3>
<p>Includes the other SQL-part.</p>
<p><i>Example</i></p>

<pre>    % include 'other_sql', argument1 =&gt; 1, argument2 =&gt; 2;
</pre> <h3>stacktrace</h3>
<p>Returns perl stacktrace. You can use the helper for debug Your code. The helper receives the following position-arguments:</p>
<dl> 
<dt>(first) $skip (default = 0)</dt> 
<dd>How many frames to skip.</dd> 
<dt>(second) $dept (default = 0)</dt> 
<dd>How many frames to print.</dd> 
<dt>(third) $separator (default &quot;, &quot;)</dt> 
<dd>Separator between stackframes.</dd>
</dl>
<p><i>Examples</i></p>

<pre>    /* &lt;%= stacktrace %&gt; */
    /* &lt;%= stacktrace $skip, $depth, $separator %&gt; */
</pre> <h2>User's helpers</h2>
<p>You can add Your helpers using method set_helper.</p> <h3>set_helper</h3>
<p>Sets (or replaces) helpers.</p>

<pre>    $dbh-&gt;set_helper(foo =&gt; sub { ... }, bar =&gt; sub { ... });
</pre>
<p>Each helper receives template object as the first argument.</p>
<p>Examples:</p>

<pre>    $dbh-&gt;set_helper(foo_AxB =&gt; sub {
        my ($tpl, $a, $b) = @_;
        $tpl-&gt;quote($a * $b);
    });
</pre>
<p>You can use quote and immediate functions inside Your helpers.</p>
<p>If You want use the other helper inside Your helper You have to do that by Yourself. To call the other helper You can also use &quot;$tpl-&gt;call_helper&quot; function.</p>
<p><i>call_helper</i></p>

<pre>    $dbh-&gt;set_helper(
        foo =&gt; sub {
            my ($tpl, $a, $b) = @_;
            $tpl-&gt;quote('foo' . $a . $b);
        },
        bar =&gt; sub {
            my $tpl = shift;
            $tpl-&gt;call_helper(foo =&gt; 'b', 'c');
        }
    );
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2011 Dmitry E. Oboukhov &lt;unera@debian.org&gt;
 Copyright (C) 2011 Roman V. Nikolaev &lt;rshadow@rambler.ru&gt;
 This program is free software, you can redistribute it and/or
 modify it under the terms of the Artistic License.
</pre> <h2>VCS</h2>
<p>The project is placed git repo on github: &lt;https://github.com/unera/dbix-dr/&gt;</p>
