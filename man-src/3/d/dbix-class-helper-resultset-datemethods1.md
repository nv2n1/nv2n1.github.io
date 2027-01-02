---
title: "DBIx::Class::Helper::ResultSet::DateMethods1(3)"
name: "dbix-class-helper-resultset-datemethods1"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-datemethods1/"
description: "DBIx::Class::Helper::ResultSet::DateMethods1 – Work with dates in your RDBMS nicely"
---

<p>DBIx::Class::Helper::ResultSet::DateMethods1 – Work with dates in your RDBMS nicely</p> <h2>SYNOPSIS</h2>
<pre><code> package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::DateMethods1');
 # in code using resultset
 # get count per year/month
 $rs-&gt;search(undef, {
    columns =&gt; {
       count =&gt; '*',
       year  =&gt; $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year'),
       month =&gt; $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'month'),
    },
    group_by =&gt; [
       $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year'),
       $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'month'),
    ],
 });
 
 # mysql
 (SELECT `me`.*, EXTRACT(MONTH FROM `me`.`start`), EXTRACT(YEAR FROM `me`.`start`) FROM `HasDateOps` `me` GROUP BY EXTRACT(YEAR FROM `me`.`start`), EXTRACT(MONTH FROM `me`.`start`))
 # SQLite
 (SELECT "me".*, STRFTIME('%m', "me"."start"), STRFTIME('%Y', "me"."start") FROM "HasDateOps" "me" GROUP BY STRFTIME('%Y', "me"."start"), STRFTIME('%m', "me"."start"))</code></pre><h2>DESCRIPTION</h2>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p>
<p>This ResultSet component gives the user tools to do <b>mostly</b> portable date manipulation in the database. Before embarking on a cross database project, take a look at &quot;IMPLEMENTATION&quot; to see what might break on switching databases.</p>
<p>This package has a few types of methods.</p>
<dl> 
<dt>Search Shortcuts</dt> 
<dd>These, like typical ResultSet methods, return another ResultSet. See &quot;dt_before&quot;, &quot;dt_on_or_before&quot;, &quot;dt_on_or_after&quot;, and &quot;dt_after&quot;.</dd> 
<dt>The date helper</dt> 
<dd>There is only one: &quot;utc&quot;. Makes searching with dates a little easier.</dd> 
<dt>SQL generators</dt> 
<dd>These help generate more complex queries. The can be used in many different parts of &quot;search&quot; in DBIx::Class::ResultSet. See &quot;utc_now&quot;, &quot;dt_SQL_pluck&quot;, and &quot;dt_SQL_add&quot;.</dd>
</dl> <h2>TYPES</h2>
<p>Because these methods are so limited in scope they can be a bit more smart than typical &quot;SQL::Abstract&quot; trees.</p>
<p>There are &quot;smart types&quot; that this package supports.</p>
<ul> <li>vanilla scalars (1, &quot;2012-12-12 12:12:12&quot;) <p>bound directly as untyped values</p> </li> <li>hashrefs with an &quot;-ident&quot; (&quot;{ -ident =&gt; '.foo' }&quot;) <p>As usual this gets flattened into a column. The one special feature in this module is that columns starting with a dot will automatically be prefixed with &quot;current_source_alias&quot; in DBIx::Class::ResultSet.</p> </li> <li>DateTime objects <p>&quot;DateTime&quot; objects work as if they were passed to &quot;utc&quot;.</p> </li> <li>&quot;ScalarRef&quot; (&quot;\'NOW()'&quot;) <p>As usual in &quot;DBIx::Class&quot;, &quot;ScalarRef&quot;'s will be flattened into regular SQL.</p> </li> <li>&quot;ArrayRefRef&quot; (&quot;\[&quot;SELECT foo FROM bar WHERE id = ?&quot;, [{}, 1]]&quot;) <p>As usual in &quot;DBIx::Class&quot;, &quot;ArrayRefRef&quot;'s will be flattened into SQL with bound values.</p> </li>
</ul>
<p>Anything not mentioned in the above list will explode, one way or another.</p> <h2>IMPLEMENTATION</h2>
<p>The exact details for the functions your database engine provides.</p>
<p>If a piece of functionality is flagged with ⚠, it means that the feature in question is not portable at all, and only supported on that engine.</p> <h3>&quot;SQL Server&quot;</h3>
<ul> <li>&quot;utc_now&quot; - GETUTCDATE &lt;http://msdn.microsoft.com/en-us/library/ms178635.aspx&gt;</li> <li>&quot;dt_SQL_pluck&quot; - DATEPART &lt;http://msdn.microsoft.com/en-us/library/ms174420.aspx&gt; <p>Supported units</p> </li>
</ul> <ul> <li>year</li> <li>quarter</li> <li>month</li> <li>day_of_year</li> <li>day_of_month</li> <li>week</li> <li>day_of_week</li> <li>hour</li> <li>minute</li> <li>second</li> <li>millisecond</li> <li>nanosecond ⚠</li> <li>non_iso_day_of_week <p>SQL Server offers both &quot;ISO_WEEK&quot; and &quot;weekday&quot;. For interop reasons &quot;weekday&quot; uses the &quot;ISO_WEEK&quot; version.</p> </li> <li>timezone_as_minutes ⚠</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;dt_SQL_add&quot; - DATEADD &lt;http://msdn.microsoft.com/en-us/library/ms186819.aspx&gt; <p>Supported units</p> </dd>
</dl> <ul> <li>year</li> <li>quarter</li> <li>month</li> <li>day</li> <li>week</li> <li>hour</li> <li>minute</li> <li>second</li> <li>millisecond</li> <li>nanosecond ⚠</li> <li>iso_day_of_week</li> <li>timezone_as_minutes ⚠</li>
</ul>  <h3>&quot;SQLite&quot;</h3>
<ul> <li>&quot;utc_now&quot; - DATETIME('now') &lt;https://www.sqlite.org/lang_datefunc.html&gt;</li> <li>&quot;dt_SQL_pluck&quot; - STRFTIME &lt;https://www.sqlite.org/lang_datefunc.html&gt; <p>Note: &quot;SQLite&quot;'s pluck implementation pads numbers with zeros, because it is implemented on based on a formatting function. If you want your code to work on SQLite you'll need to strip off (or just numify) what you get out of the database first.</p> <p>Available units</p> </li>
</ul> <ul> <li>month</li> <li>day_of_month</li> <li>year</li> <li>hour</li> <li>day_of_year</li> <li>minute</li> <li>second</li> <li>day_of_week</li> <li>week</li> <li>julian_day ⚠</li> <li>seconds_since_epoch</li> <li>fractional_seconds ⚠</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;dt_SQL_add&quot; - DATETIME &lt;https://www.sqlite.org/lang_datefunc.html&gt; <p>Available units</p> </dd>
</dl> <ul> <li>day</li> <li>hour</li> <li>minute</li> <li>second</li> <li>month</li> <li>year</li>
</ul>  <h3>&quot;PostgreSQL&quot;</h3>
<ul> <li>&quot;utc_now&quot; - CURRENT_TIMESTAMP &lt;http://www.postgresql.org/docs/current/static/functions-datetime.html#FUNCTIONS-DATETIME-CURRENT&gt;</li> <li>&quot;dt_SQL_pluck&quot; - date_part &lt;http://www.postgresql.org/docs/current/static/functions-datetime.html#FUNCTIONS-DATETIME-EXTRACT&gt; <p>Available units</p> </li>
</ul> <ul> <li>century ⚠</li> <li>decade ⚠</li> <li>day_of_month</li> <li>day_of_week</li> <li>day_of_year</li> <li>seconds_since_epoch</li> <li>hour</li> <li>iso_day_of_week</li> <li>iso_year</li> <li>microsecond</li> <li>millenium ⚠</li> <li>millisecond</li> <li>minute</li> <li>month</li> <li>quarter</li> <li>second</li> <li>timezone ⚠</li> <li>timezone_hour ⚠</li> <li>timezone_minute ⚠</li> <li>week</li> <li>year</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;dt_SQL_add&quot; - Addition and interval &lt;http://www.postgresql.org/docs/current/static/functions-datetime.html#OPERATORS-DATETIME-TABLE&gt; <p>To be clear, it ends up looking like: &quot;(&quot;some_column&quot; + 5 * interval '1 minute')&quot;</p> <p>Available units</p> </dd>
</dl> <ul> <li>century ⚠</li> <li>decade ⚠</li> <li>day</li> <li>hour</li> <li>microsecond ⚠</li> <li>millisecond</li> <li>minute</li> <li>month</li> <li>second</li> <li>week</li> <li>year</li>
</ul>  <h3>&quot;MySQL&quot;</h3>
<ul> <li>&quot;utc_now&quot; - UTC_TIMESTAMP &lt;https://dev.mysql.com/doc/refman/5.1/en/date-and-time-functions.html#function_utc-timestamp&gt;</li> <li>&quot;dt_SQL_pluck&quot; - EXTRACT &lt;https://dev.mysql.com/doc/refman/5.1/en/date-and-time-functions.html#function_extract&gt; <p>Available units</p> </li>
</ul> <ul> <li>microsecond</li> <li>second</li> <li>minute</li> <li>hour</li> <li>day_of_month</li> <li>week</li> <li>month</li> <li>quarter</li> <li>year</li> <li>second_microsecond ⚠</li> <li>minute_microsecond ⚠</li> <li>minute_second ⚠</li> <li>hour_microsecond ⚠</li> <li>hour_second ⚠</li> <li>hour_minute ⚠</li> <li>day_microsecond ⚠</li> <li>day_second ⚠</li> <li>day_minute ⚠</li> <li>day_hour ⚠</li> <li>year_month ⚠</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;dt_SQL_add&quot; - DATE_ADD &lt;https://dev.mysql.com/doc/refman/5.1/en/date-and-time-functions.html#function_date-add&gt; <p>Available units</p> </dd>
</dl> <ul> <li>microsecond</li> <li>second</li> <li>minute</li> <li>hour</li> <li>day</li> <li>week</li> <li>month</li> <li>quarter</li> <li>year</li>
</ul>  <h3>&quot;Oracle&quot;</h3>
<ul> <li>&quot;utc_now&quot; - sys_extract_utc(SYSTIMESTAMP) &lt;http://docs.oracle.com/cd/B19306_01/server.102/b14200/functions167.htm&gt;</li> <li>&quot;dt_SQL_pluck&quot; - EXTRACT <p>Available units</p> </li>
</ul> <ul> <li>second</li> <li>minute</li> <li>hour</li> <li>day_of_month</li> <li>month</li> <li>year</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;dt_SQL_add&quot; - Addition and NUMTODSINTERVAL &lt;http://docs.oracle.com/cd/B19306_01/server.102/b14200/functions103.htm&gt; <p>To be clear, it ends up looking like: &quot;(&quot;some_column&quot; + NUMTODSINTERVAL(4, 'MINUTE')&quot;</p> <p>Available units</p> </dd>
</dl> <ul> <li>second</li> <li>minute</li> <li>hour</li> <li>day</li>
</ul>  <h2>CONTRIBUTORS</h2>
<p>These people worked on the original implementation, and thus deserve some credit for at least providing me a reference to implement this based off of:</p>
<dl> 
<dt>Alexander Hartmaier (abraxxa) for Oracle implementation details</dt> 
 
<dt>Devin Austin (dhoss) for Pg implementation details</dt> 
 
<dt>Rafael Kitover (caelum) for providing a test environment with lots of DBs</dt> 

</dl> <h2>WHENCE dt_SQL_diff?</h2>
<p>The original implementation of these date helpers (originally dubbed date operators) included a third operator called &quot;diff&quot;. It existed to subtract one date from another and return a duration. After using it a few times and getting bitten every time, I decided to stop using it and instead compare against actual dates always. If someone can come up with a good use case I am interested in re-implementing &quot;dt_SQL_diff&quot;, but I worry that it will be very unportable and generally not very useful.</p> <h2>METHODS</h2> <h3>utc</h3>
<pre> $rs-&gt;search({
   'some_date' =&gt; $rs-&gt;utc($datetime),
 })-&gt;all
</pre>
<p>Takes a DateTime object, updates the &quot;time_zone&quot; to &quot;UTC&quot;, and formats it according to whatever database engine you are using.</p>
<p>Dies if you pass it a date with a &quot;floating time_zone&quot;.</p> <h3>utc_now</h3>
<p>Returns a &quot;ScalarRef&quot; representing the way to get the current date and time in &quot;UTC&quot; for whatever database engine you are using.</p> <h3>dt_before</h3>
<pre> $rs-&gt;dt_before({ -ident =&gt; '.start' }, { -ident =&gt; '.end' })-&gt;all
</pre>
<p>Takes two values, each an expression of &quot;TYPES&quot;.</p> <h3>dt_on_or_before</h3>
<pre> $rs-&gt;dt_on_or_before({ -ident =&gt; '.start' }, DateTime-&gt;now)-&gt;all
</pre>
<p>Takes two values, each an expression of &quot;TYPES&quot;.</p> <h3>dt_on_or_after</h3>
<pre> $rs-&gt;dt_on_or_after(DateTime-&gt;now, { ident =&gt; '.end' })-&gt;all
</pre>
<p>Takes two values, each an expression of &quot;TYPES&quot;.</p> <h3>dt_after</h3>
<pre> $rs-&gt;dt_after({ ident =&gt; '.end' }, $rs-&gt;get_column('datecol')-&gt;as_query)-&gt;all
</pre>
<p>Takes two values, each an expression of &quot;TYPES&quot;.</p> <h3>dt_SQL_add</h3>
<pre> # which ones start in 3 minutes?
 $rs-&gt;dt_on_or_after(
    { ident =&gt; '.start' },
    $rs-&gt;dt_SQL_add($rs-&gt;utc_now, 'minute', 3)
 )-&gt;all
</pre>
<p>Takes three arguments: a date conforming to &quot;TYPES&quot;, a unit, and an amount. The idea is to add the given unit to the datetime. See your &quot;IMPLEMENTATION&quot; for what units are accepted.</p> <h3>dt_SQL_subtract</h3>
<p>Same as dt_SQL_add, but subtracts the amount.</p>
<p>Only confirmed to work with Postgres, MySQL and SQLite. It should work with Oracle and MSSQL, but due to lack of access to those DB engines the implementation was done only based on docs.</p>
<p>This method was implemented by Thomas Klausner &lt;https://domm.plix.at&gt; and sponsored by Ctrl O &lt;https://www.ctrlo.com/&gt;.</p> <h3>dt_SQL_pluck</h3>
<pre> # get count per year
 $rs-&gt;search(undef, {
    columns =&gt; {
       count =&gt; '*',
       year  =&gt; $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year'),
    },
    group_by =&gt; [$rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year')],
 })-&gt;hri-&gt;all
</pre>
<p>Takes two arguments: a date conforming to &quot;TYPES&quot; and a unit. The idea is to pluck a given unit from the datetime. See your &quot;IMPLEMENTATION&quot; for what units are accepted.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
