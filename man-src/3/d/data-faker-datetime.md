---
title: "Data::Faker::DateTime(3)"
name: "data-faker-datetime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-faker-datetime/"
description: "Data::Faker::DateTime – Data::Faker plugin"
---

<p>Data::Faker::DateTime – Data::Faker plugin</p> <h2>SYNOPSIS AND USAGE</h2>
<p>See Data::Faker</p> <h2>DATA PROVIDERS</h2>
<dl> 
<dt>unixtime</dt> 
<dd>Return a unix time (seconds since the epoch) for a random time between the epoch and now.</dd> 
<dt>date</dt> 
<dd>Return a random date as a string, using a random date format (see date_format).</dd> 
<dt>time</dt> 
<dd>Return a random time as a string, using a random time format (see time_format).</dd> 
<dt>rfc822</dt> 
<dd>Return an RFC 822 formatted random date. This method may not work on systems using a non-GNU strftime implementation (kindly let me know if that is the case.)</dd> 
<dt>ampm</dt> 
<dd>Returns am or pm randomly (in the current locale) using one of the formats specified in ampm_format.</dd> 
<dt>time_format</dt> 
<dd>Return a random time format.</dd> 
<dt>date_format</dt> 
<dd>Return a random date format.</dd> 
<dt>ampm_format</dt> 
<dd>Return a random am/pm format.</dd> 
<dt>datetime_format</dt> 
<dd>Return a random date and time format.</dd> 
<dt>month</dt> 
<dd>Return a random month name, unabbreviated, in the current locale.</dd> 
<dt>month_abbr</dt> 
<dd>Return a random month name, abbreviated, in the current locale.</dd> 
<dt>weekday</dt> 
<dd>Return a random weekday name, unabbreviated, in the current locale.</dd> 
<dt>weekday_abbr</dt> 
<dd>Return a random weekday name, abbreviated, in the current locale.</dd> 
<dt>sqldate</dt> 
<dd>Return a random date in the ISO8601 format commonly used by SQL servers (YYYY-MM-DD).</dd> 
<dt>datetime_locale</dt> 
<dd>Return a datetime string in the preferred date representation for the current locale, for a random date.</dd> 
<dt>date_locale</dt> 
<dd>Return a date string in the preferred date representation for the current locale, for a random date.</dd> 
<dt>time_locale</dt> 
<dd>Return a time string in the preferred date representation for the current locale, for a random date.</dd> 
<dt>century</dt> 
<dd>Return a random century number.</dd> 
<dt>dayofmonth</dt> 
<dd>Return a random day of the month.</dd>
</dl> <h2>UTILITY METHODS</h2>
<dl> 
<dt>Data::Faker::DateTime::timestr($format);</dt> 
<dd>Given a strftime format specifier, this method passes it through to POSIX::strftime along with a random date to display in that format. <p>Perl passes this through to the strftime function of your system library, so it is possible that some of the formatting tokens used here will not work on your system.</p> </dd>
</dl> <h2>NOTES AND CAVEATS</h2>
<dl> 
<dt>Be careful building timestamps from pieces</dt> 
<dd>Be very careful about building date/time representations in formats that are not already listed here. For example if you wanted to get a date that consists of just the month and day, you should NOT do this:  <pre>  my $faker = Data::Faker-&gt;new();
  print join(' ',$faker-&gt;month,$faker-&gt;dayofmonth).&quot;\n&quot;;
    </pre> <p>This is bad because you might end up with 'February 31' for example. Instead you should use the timestr utility function to provide you a formatted time for a valid date, or better still, write a plugin function that does it:</p>  <pre>  my $faker = Data::Faker-&gt;new();
  print $faker-&gt;my_short_date().&quot;\n&quot;;
  package Data::Faker::MyExtras;
  use base qw(Data::Faker);
  use Data::Faker::DateTime;
  __PACKAGE__-&gt;register_plugin(
    my_short_date =&gt; sub { Data::Faker::DateTime::timestr('%M %e') },
  );
    </pre> </dd> 
<dt>POSIX::strftime</dt> 
<dd>See the documentation above regarding the timestr utility method for some caveats related to strftime and your system library.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Faker</p> <h2>AUTHOR</h2>
<p>Jason Kohles, &lt;email@jasonkohles.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2005 by Jason Kohles</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
