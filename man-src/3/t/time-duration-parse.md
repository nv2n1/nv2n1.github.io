---
title: "Time::Duration::Parse(3)"
name: "time-duration-parse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-duration-parse/"
description: "Time::Duration::Parse – Parse string that represents time duration"
---

<p>Time::Duration::Parse – Parse string that represents time duration</p> <h2>SYNOPSIS</h2>
<pre><code>  use Time::Duration::Parse;
  my $seconds = parse_duration("2 minutes and 3 seconds"); # 123</code></pre><h2>DESCRIPTION</h2>
<p>Time::Duration::Parse is a module to parse human readable duration strings like <i>2 minutes and 3 seconds</i> to seconds.</p>
<p>It does the opposite of &quot;duration_exact&quot; in Time::Duration function in Time::Duration and is roundtrip safe. So, the following is always true.</p>

<pre>  use Time::Duration::Parse;
  use Time::Duration;
  my $seconds = int rand 100000;
  is( parse_duration(duration_exact($seconds)), $seconds );
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>parse_duration</dt> 
<dd> <pre>  $seconds = parse_duration($string);
    </pre> <p>Parses duration string and returns seconds. When it encounters an error in a given string, it dies with an exception saying &quot;Unknown timespec: blah blah blah&quot;. This function is exported by default.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Time::Duration::Parse::More has the same interface as this module, but supports more expressions and memoization.</p>
<p>Time::Duration can be used for the reverse of this module: given a number of seconds it will provide an English description of the duration.</p>
<p>Time::Duration::Object provides an OO interface to Time::Duration.</p>
<p>Time::Duration::LocaleObject provides an OO interface to the &quot;Time::Duration::??&quot; modules, which provide language-specific versions of Time::Duration.</p>
<p>DateTime::Format::Duration can be used to parse natural language descriptions of durations, returning an instance of DateTime::Duration, which can then be converted to seconds using the &quot;in_units()&quot; method.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Time-Duration-Parse&gt;</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Some internal code is taken from Cache and Cache::Cache modules on CPAN.</p>
