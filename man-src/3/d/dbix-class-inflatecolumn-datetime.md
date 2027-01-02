---
title: "DBIx::Class::InflateColumn::DateTime(3)"
name: "dbix-class-inflatecolumn-datetime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-datetime/"
description: "DBIx::Class::InflateColumn::DateTime – Auto-create DateTime objects from date and datetime columns."
---

<p>DBIx::Class::InflateColumn::DateTime – Auto-create DateTime objects from date and datetime columns.</p> <h2>SYNOPSIS</h2>
<p>Load this component and then declare one or more columns to be of the datetime, timestamp or date datatype.</p><pre><code>  package Event;
  use base 'DBIx::Class::Core';
  __PACKAGE__-&gt;load_components(qw/InflateColumn::DateTime/);
  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'datetime' }
    create_date =&gt; { data_type =&gt; 'date' }
  );</code></pre><p>Then you can treat the specified column as a DateTime object.</p><pre><code>  print "This event starts the month of ".
    $event-&gt;starts_when-&gt;month_name();</code></pre><p>If you want to set a specific timezone and locale for that field, use:</p><pre><code>  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'datetime', timezone =&gt; "America/Chicago", locale =&gt; "de_DE" }
  );</code></pre><p>If you want to inflate no matter what data_type your column is, use inflate_datetime or inflate_date:</p><pre><code>  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'varchar', inflate_datetime =&gt; 1 }
  );
  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'varchar', inflate_date =&gt; 1 }
  );</code></pre><p>It's also possible to explicitly skip inflation:</p><pre><code>  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'datetime', inflate_datetime =&gt; 0 }
  );</code></pre><p>NOTE: Don't rely on "InflateColumn::DateTime" to parse date strings for you. The column is set directly for any non-references and "InflateColumn::DateTime" is completely bypassed. Instead, use an input parser to create a DateTime object. For instance, if your user input comes as a 'YYYY-MM-DD' string, you can use "DateTime::Format::ISO8601" thusly:</p><pre><code>  use DateTime::Format::ISO8601;
  my $dt = DateTime::Format::ISO8601-&gt;parse_datetime('YYYY-MM-DD');</code></pre><h2>DESCRIPTION</h2>
<p>This module figures out the type of DateTime::Format::* class to inflate/deflate with based on the type of DBIx::Class::Storage::DBI::* that you are using. If you switch from one database to a different one your code should continue to work without modification (though note that this feature is new as of 0.07, so it may not be perfect yet - bug reports to the list very much welcome).</p>
<p>If the data_type of a field is &quot;date&quot;, &quot;datetime&quot; or &quot;timestamp&quot; (or a derivative of these datatypes, e.g. &quot;timestamp with timezone&quot;), this module will automatically call the appropriate parse/format method for deflation/inflation as defined in the storage class. For instance, for a &quot;datetime&quot; field the methods &quot;parse_datetime&quot; and &quot;format_datetime&quot; would be called on deflation/inflation. If the storage class does not provide a specialized inflator/deflator, &quot;[parse|format]_datetime&quot; will be used as a fallback. See &quot;Formatters And Stringification&quot; in DateTime for more information on date formatting.</p>
<p>For more help with using components, see &quot;USING&quot; in DBIx::Class::Manual::Component.</p> <h3>register_column</h3>
<p>Chains with the &quot;register_column&quot; in DBIx::Class::Row method, and sets up datetime columns appropriately. This would not normally be directly called by end users.</p>
<p>In the case of an invalid date, DateTime will throw an exception. To bypass these exceptions and just have the inflation return undef, use the &quot;datetime_undef_if_invalid&quot; option in the column info:</p>

<pre>    &quot;broken_date&quot;,
    {
        data_type =&gt; &quot;datetime&quot;,
        default_value =&gt; '0000-00-00',
        is_nullable =&gt; 1,
        datetime_undef_if_invalid =&gt; 1
    }
</pre> <h2>USAGE NOTES</h2>
<p>If you have a datetime column with an associated &quot;timezone&quot;, and subsequently create/update this column with a DateTime object in the DateTime::TimeZone::Floating timezone, you will get a warning (as there is a very good chance this will not have the result you expect). For example:</p>

<pre>  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'datetime', timezone =&gt; &quot;America/Chicago&quot; }
  );
  my $event = $schema-&gt;resultset('EventTZ')-&gt;create({
    starts_at =&gt; DateTime-&gt;new(year=&gt;2007, month=&gt;12, day=&gt;31, ),
  });
</pre>
<p>The warning can be avoided in several ways:</p>
<dl> 
<dt>Fix your broken code</dt> 
<dd>When calling &quot;set_time_zone&quot; on a Floating DateTime object, the timezone is simply set to the requested value, and <b>no time conversion takes place</b>. It is always a good idea to be supply explicit times to the database:  <pre>  my $event = $schema-&gt;resultset('EventTZ')-&gt;create({
    starts_at =&gt; DateTime-&gt;new(year=&gt;2007, month=&gt;12, day=&gt;31, time_zone =&gt; &quot;America/Chicago&quot; ),
  });
    </pre> </dd> 
<dt>Suppress the check on per-column basis</dt> 
<dd> <pre>  __PACKAGE__-&gt;add_columns(
    starts_when =&gt; { data_type =&gt; 'datetime', timezone =&gt; &quot;America/Chicago&quot;, floating_tz_ok =&gt; 1 }
  );
    </pre> </dd> 
<dt>Suppress the check globally</dt> 
<dd>Set the environment variable DBIC_FLOATING_TZ_OK to some true value.</dd>
</dl>
<p>Putting extra attributes like timezone, locale or floating_tz_ok into extra =&gt; {} has been <b>DEPRECATED</b> because this gets you into trouble using DBIx::Class::Schema::Versioned. Instead put it directly into the columns definition like in the examples above. If you still use the old way you'll see a warning - please fix your code then!</p> <h2>SEE ALSO</h2>
<dl> 
<dt>More information about the add_columns method, and column metadata, can be found in the documentation for DBIx::Class::ResultSource.</dt> 
 
<dt>Further discussion of problems inherent to the Floating timezone: Floating DateTimes and $dt-&gt;set_time_zone</dt> 

</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
