---
title: "DateTime::Format::Oracle(3)"
name: "datetime-format-oracle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-oracle/"
description: "DateTime::Format::Oracle – Parse and format Oracle dates and timestamps"
---

<p>DateTime::Format::Oracle – Parse and format Oracle dates and timestamps</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Oracle;
  $ENV{'NLS_DATE_FORMAT'} = 'YYYY-MM-DD HH24:MI:SS';
  my $dt = DateTime::Format::Oracle-&gt;parse_datetime('2003-01-16 23:12:01');
  my $string = DateTime::Format::Oracle-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>This module may be used to convert Oracle date and timestamp values into &quot;DateTime&quot; objects. It also can take a &quot;DateTime&quot; object and produce a date string matching the &quot;NLS_DATE_FORMAT&quot;.</p>
<p>Oracle has flexible date formatting via its &quot;NLS_DATE_FORMAT&quot; session variable. Date values will be returned from Oracle according to the current value of that variable. Date values going into Oracle must also match the current setting of &quot;NLS_DATE_FORMAT&quot;.</p>
<p>Timestamp values will match either the &quot;NLS_TIMESTAMP_FORMAT&quot; or &quot;NLS_TIMESTAMP_TZ_FORMAT&quot; session variables.</p>
<p>This module keeps track of these Oracle session variable values by examining environment variables of the same name. Each time one of Oracle's formatting session variables is updated, the %ENV hash must also be updated.</p> <h2>METHODS</h2>
<p>This class offers the following methods.</p>
<ul> <li>nls_date_format <p>This method is used to determine the current value of Oracle's &quot;NLS_DATE_FORMAT&quot;. It currently just reads the value from</p>  <pre>  $ENV{'NLS_DATE_FORMAT'}
    </pre> <p>or if that is not set, from the package variable $nls_date_format, which has a default value of &quot;YYYY-MM-DD HH24:MI:SS&quot;. This is a good default to have, but is not Oracle's default. Dates will fail to parse if Oracle's NLS_DATE_FORMAT and the value from this method are not the same.</p> <p>If you want to use the default from this module, you can do something like this after you connect to Oracle:</p>  <pre>  $dbh-&gt;do(
      &quot;alter session set nls_date_format = '&quot; .
      DateTime::Format::Oracle-&gt;nls_date_format .
      &quot;'&quot;
  );
    </pre> </li> <li>nls_timestamp_format <p>This method is used to determine the current value of Oracle's &quot;NLS_TIMESTAMP_FORMAT&quot;. It currently just reads the value from</p>  <pre>  $ENV{'NLS_TIMESTAMP_FORMAT'}
    </pre> <p>or if that is not set, from the package variable $nls_timestamp_format, which has a default value of &quot;YYYY-MM-DD HH24:MI:SS&quot;. This is a good default to have, but is not Oracle's default. Dates will fail to parse if Oracle's NLS_TIMESTAMP_FORMAT and the value from this method are not the same.</p> <p>If you want to use the default from this module, you can do something like this after you connect to Oracle:</p>  <pre>  $dbh-&gt;do(
      &quot;alter session set nls_timestamp_format = '&quot; .
      DateTime::Format::Oracle-&gt;nls_timestamp_format .
      &quot;'&quot;
  );
    </pre> </li> <li>nls_timestamp_tz_format <p>This method is used to determine the current value of Oracle's &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;. It currently just reads the value from</p>  <pre>  $ENV{'NLS_TIMESTAMP_TZ_FORMAT'}
    </pre> <p>or if that is not set, from the package variable $nls_timestamp_tz_format, which has a default value of &quot;YYYY-MM-DD HH24:MI:SS TZHTZM&quot;. This is a good default to have, but is not Oracle's default. Dates will fail to parse if Oracle's NLS_TIMESTAMP_TZ_FORMAT and the value from this method are not the same.</p> <p>If you want to use the default from this module, you can do something like this after you connect to Oracle:</p>  <pre>  $dbh-&gt;do(
      &quot;alter session set nls_timestamp_tz_format = '&quot; .
      DateTime::Format::Oracle-&gt;nls_timestamp_tz_format .
      &quot;'&quot;
  );
    </pre> </li> <li>parse_datetime <p>Given a string containing a date and/or time representation matching &quot;NLS_DATE_FORMAT&quot;, this method will return a new &quot;DateTime&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_date <p>Alias to &quot;parse_datetime&quot;. Oracle's date datatype also holds time information.</p> </li> <li>parse_timestamp <p>Given a string containing a date and/or time representation matching &quot;NLS_TIMESTAMP_FORMAT&quot;, this method will return a new &quot;DateTime&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_timestamptz =item * parse_timestamp_with_time_zone <p>Given a string containing a date and/or time representation matching &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;, this method will return a new &quot;DateTime&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>current_date_parser <p>The current &quot;DateTime::Format::Builder&quot; generated parsing method used by &quot;parse_datetime&quot; and &quot;parse_date&quot;.</p> </li> <li>current_timestamp_parser <p>The current &quot;DateTime::Format::Builder&quot; generated parsing method used by &quot;parse_timestamp&quot;.</p> </li> <li>current_timestamptz_parser <p>The current &quot;DateTime::Format::Builder&quot; generated parsing method used by &quot;parse_timestamptz&quot;.</p> </li> <li>format_datetime <p>Given a &quot;DateTime&quot; object, this method returns a string matching the current value of &quot;NLS_DATE_FORMAT&quot;.</p> <p>It is important to keep the value of $ENV{'NLS_DATE_FORMAT'} the same as the value of the Oracle session variable &quot;NLS_DATE_FORMAT&quot;.</p> <p>To determine the current value of Oracle's &quot;NLS_DATE_FORMAT&quot;:</p>  <pre>  select NLS_DATE_FORMAT from NLS_SESSION_PARAMETERS
    </pre> <p>To reset Oracle's &quot;NLS_DATE_FORMAT&quot;:</p>  <pre>  alter session set NLS_DATE_FORMAT='YYYY-MM-DD HH24:MI:SS'
    </pre> <p>It is generally a good idea to set &quot;NLS_DATE_FORMAT&quot; to an unambiguos value, with four-digit year, and hour, minute, and second.</p> </li> <li>format_date <p>Alias to &quot;format_datetime&quot;.</p> </li> <li>format_timestamp <p>Given a &quot;DateTime&quot; object, this method returns a string matching the current value of &quot;NLS_TIMESTAMP_FORMAT&quot;.</p> <p>It is important to keep the value of $ENV{'NLS_TIMESTAMP_FORMAT'} the same as the value of the Oracle session variable &quot;NLS_TIMESTAMP_FORMAT&quot;.</p> <p>To determine the current value of Oracle's &quot;NLS_TIMESTAMP_FORMAT&quot;:</p>  <pre>  select NLS_TIMESTAMP_FORMAT from NLS_SESSION_PARAMETERS
    </pre> <p>To reset Oracle's &quot;NLS_TIMESTAMP_FORMAT&quot;:</p>  <pre>  alter session set NLS_TIMESTAMP_FORMAT='YYYY-MM-DD HH24:MI:SS'
    </pre> <p>It is generally a good idea to set &quot;NLS_TIMESTAMP_FORMAT&quot; to an unambiguos value, with four-digit year, and hour, minute, and second.</p> </li> <li>format_timestamptz =item * format_timestamp_with_time_zone <p>Given a &quot;DateTime&quot; object, this method returns a string matching the current value of &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;.</p> <p>It is important to keep the value of $ENV{'NLS_TIMESTAMP_TZ_FORMAT'} the same as the value of the Oracle session variable &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;.</p> <p>To determine the current value of Oracle's &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;:</p>  <pre>  select NLS_TIMESTAMP_TZ_FORMAT from NLS_SESSION_PARAMETERS
    </pre> <p>To reset Oracle's &quot;NLS_TIMESTAMP_TZ_FORMAT&quot;:</p>  <pre>  alter session set NLS_TIMESTAMP_TZ_FORMAT='YYYY-MM-DD HH24:MI:SS TZHTZM'
    </pre> <p>It is generally a good idea to set &quot;NLS_TIMESTAMP_TZ_FORMAT&quot; to an unambiguos value, with four-digit year, and hour, minute, and second.</p> </li> <li>current_date_format <p>The current generated method used by &quot;format_datetime&quot;, &quot;format_date&quot;, and &quot;current_date_parser&quot; to keep track of the &quot;strptime&quot; translation of &quot;NLS_DATE_FORMAT&quot;.</p> </li> <li>current_timestamp_format <p>The current generated method used by &quot;format_timestamp&quot;, &quot;format_timestamp_with_time_zone&quot;, and &quot;current_timestamp_parser&quot; to keep track of the &quot;strptime&quot; translation of &quot;NLS_TIMESTAMP_FORMAT&quot;.</p> </li> <li>current_timestamptz_format <p>The current generated method used by &quot;format_timestamptz&quot;, &quot;format_timestamp_with_time_zone&quot;, and &quot;current_timestamp_parser&quot; to keep track of the &quot;strptime&quot; translation of &quot;NLS_TIMESTAMP_FORMAT&quot;.</p> </li> <li>oracle_to_posix <p>Given an &quot;NLS_DATE_FORMAT&quot;, &quot;NLS_TIMESTAMP_FORMAT&quot;, or &quot;NLS_TIMESTAMP_TZ_FORMAT&quot; value, this method returns a &quot;DateTime&quot;-compatible &quot;strptime&quot; format value.</p> <p>Translation is currently handled by &quot;Convert::NLS_DATE_FORMAT&quot;.</p> </li>
</ul> <h2>LIMITATIONS</h2>
<p>Oracle is more flexible with the case of names, such as the month, whereas &quot;DateTime&quot; generally returns names in &quot;ucfirst&quot; format.</p>

<pre>  MONTH -&gt; FEBRUARY
  Month -&gt; February
  month -&gt; february
</pre>
<p>All translate to:</p>

<pre>  %B    -&gt; February
</pre> <h3>TIME ZONES</h3>
<p>Oracle returns all dates and timestamps in a time zone similar to the &quot;DateTime&quot; floating time zone, except for 'timestamp with time zone' columns.</p> <h3>INTERVAL ELEMENTS</h3>
<p>I have not implemented &quot;parse_duration&quot;, &quot;format_duration&quot;, &quot;parse_interval&quot;, nor &quot;format_interval&quot;, and have no plans to do so.</p>
<p>If you need these features, unit tests, method implementations, and pointers to documentation are all welcome.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>TODO</h2>
<p>Possibly read an environment variable to determine a time zone to use instead of 'floating'.</p>
<p>Test and document creating an instance via &quot;new&quot;.</p> <h2>AUTHOR</h2>
<p>Nathan Gray, &lt;kolibrie@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>I might have put this module off for another couple years without the lure of Jifty, Catalyst, and DBIx::Class pulling at me.</p>
<p>Thanks to Dan Horne for his RFC draft of this module.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2006, 2008, 2011 Nathan Gray.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p>Convert::NLS_DATE_FORMAT</p>
<p>datetime@perl.org mailing list</p>
<p>http://datetime.perl.org/</p>
