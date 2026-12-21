---
title: "Date::Language(3)"
name: "date-language"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-language/"
description: "Date::Language – Language specific date formatting and parsing"
---

<p>Date::Language – Language specific date formatting and parsing</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>  use Date::Language;
  my $lang = Date::Language-&gt;new('German');
  $lang-&gt;time2str("%a %b %e %T %Y\n", time);</code></pre><h2>DESCRIPTION</h2>
<p>Date::Language provides objects to parse and format dates for specific languages. Available languages are</p>

<pre>  Afar                    French                  Russian_cp1251
  Amharic                 Gedeo                   Russian_koi8r
  Austrian                German                  Sidama
  Brazilian               Greek                   Somali
  Chinese                 Hungarian               Spanish
  Chinese_GB              Icelandic               Swedish
  Czech                   Italian                 Tigrinya
  Danish                  Norwegian               TigrinyaEritrean
  Dutch                   Oromo                   TigrinyaEthiopian
  English                 Romanian                Turkish
  Finnish                 Russian                 Bulgarian
  Occitan
</pre> <h2>NAME</h2>
<p>Date::Language - Language specific date formatting and parsing</p> <h2>METHODS</h2>
<dl> 
<dt>time2str</dt> 
<dd>See &quot;time2str&quot; in Date::Format</dd> 
<dt>strftime</dt> 
<dd>See &quot;strftime&quot; in Date::Format</dd> 
<dt>ctime</dt> 
<dd>See &quot;ctime&quot; in Date::Format</dd> 
<dt>asctime</dt> 
<dd>See &quot;asctime&quot; in Date::Format</dd> 
<dt>str2time</dt> 
<dd>See &quot;str2time&quot; in Date::Parse</dd> 
<dt>strptime</dt> 
<dd>See &quot;strptime&quot; in Date::Parse</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
