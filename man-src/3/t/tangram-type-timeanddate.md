---
title: "Tangram::Type::TimeAndDate(3)"
name: "tangram-type-timeanddate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-timeanddate/"
description: "Tangram::Type::TimeAndDate – map date & time fields"
---

<p>Tangram::Type::TimeAndDate – map date &amp; time fields</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   # any of:
   use Tangram::Type::Date;   # RAW - use with caution
   use Tangram::Type::Time;
   use Tangram::Type::Date::Cooked;   # pure ISO-8601
   use Tangram::Type::Date::DateTime;
   use Tangram::Type::Date::Manip;
   use Tangram::Type::Date::TimePiece;
   Tangram::Schema-&gt;new(
      classes =&gt; {
          NaturalPerson =&gt; {
             fields =&gt; {
                 rawdatetime =&gt; [ qw( birth death ) ],
                 rawdate =&gt; [ qw( depart return ) ],
                 rawtime =&gt; [ qw( breakfast lunch dinner ) ],
                 cookeddatetime =&gt; [ qw( cooked ) ],
                 dmdatetime =&gt; [ qw( datemanip ) ],
                 timepiece =&gt; [ qw( fob ) ],
                 datetime =&gt; [ qw( bloat ) ],</code></pre><h2>DESCRIPTION</h2>
<p>These classes are responsible for mapping strings to SQL date or time types. These classes are not imported by Tangram.pm, thus they must be explicitly imported via a &quot;use&quot; directive.</p>
<p>The three typetags &quot;rawdate&quot;, &quot;rawtime&quot; and &quot;rawdatetime&quot; are for mapping strings to SQL date/time types, for databases that differentiate between &quot;dates&quot; and &quot;times&quot;. 'Raw' means that Tangram doesn't attempt to interpret the strings, it merely passes them down to DBI.</p>
<p>&quot;cookeddatetime&quot; is like &quot;rawdatetime&quot; except that the date is converted from the DBMS format to ISO-8601 in the form :</p>

<pre>  YYYY-MM-DDTHH:MM:SS
</pre>
<p>for example:</p>

<pre>  2004-12-25T13:14:15
</pre>
<p>Other modules then further cook this ISO date into an object as is the convention for a particular module. This only works with back-ends that allow per-connection settings for the default date format, such as Tangram::Driver::Oracle.</p>
<p>On the way back out, the date is converted back to the DBMS format. This is achieved via vendor-specific functions mentioned in &quot;Tangram::Relational&quot;.</p>
<p>The persistent fields may be specified either as a hash or as an array of field names.</p>
<p>In the hash form, each entry consists in a field name and an associated option hash. The option hash may contain the following fields:</p>
<ul> <li>col</li> <li>sql</li>
</ul>
<p>&quot;col&quot; sets the name of the column used to store the field's value. This field is optional, it defaults to the persistent field name. Override if the field name is not an acceptable SQL column name.</p>
<p>&quot;sql&quot; sets the SQL type of the column. Used by <b>Schema::deploy()</b> when initializing a database. Defaults to 'VARCHAR(255) NULL' for strings, 'INT NULL' for ints and 'REAL NULL' for reals.</p>
<p>The persistent fields may also be specified as an array of strings, in which case the defaults are used.</p>
