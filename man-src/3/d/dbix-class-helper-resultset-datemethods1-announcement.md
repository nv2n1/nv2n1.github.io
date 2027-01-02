---
title: "DBIx::Class::Helper::ResultSet::DateMethods1::Announcement(3)"
name: "dbix-class-helper-resultset-datemethods1-announcement"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-datemethods1-announcement/"
description: "DBIx::Class::Helper::ResultSet::DateMethods1::Announce – Original Announcement of DBIx::Class::Helper::ResultSet::DateMethods1"
---

<p>DBIx::Class::Helper::ResultSet::DateMethods1::Announce – Original Announcement of DBIx::Class::Helper::ResultSet::DateMethods1</p> <h2>Content</h2>
<p>A little over three years ago &lt;https://github.com/frioux/dbic-withdates/commit/5e6893d4cb873eca75118061c104bed9b891dee0&gt; I got inspired while on vacation to Crested Butte, CO and started a branch in DBIC called merely, &quot;date-ops.&quot; The idea was to allow users to call various date functions, portably, directly in DBIC. With some help from some people who use other databases, I got it working with SQL Server, SQLite, PostgreSQL, MySQL, and Oracle.</p>
<p>Unfortunately after we finished it ( about six months after I started &lt;https://github.com/frioux/dbic-withdates/commit/fcb5b33a58426ee9d4b87fd84144d05d7a1cf9e9&gt; ) it merely languished. There were some technical issues we never got around to ironing out, mostly because it wasn't clear to us what the cost of not taking care of them would be.</p>
<p>Fast forward a few more months and I was working on a greenfield project at work. I wanted to do some date math in the database, so far I did all of my development against SQLite but deployed to SQL Server, and it looked like the date ops were my solution. I decided that given that I was the primary author of them, I could live with deploying them to production. I did exactly that and had pretty much no problems. Well, no problems until I had to upgrade DBIC. Every time I needed to upgrade DBIC I had to merge/rebase the branch. It turned out to be much more work than I bargained for, and I ended up just never updating DBIC.</p>
<p>At some point ( just under a month ago &lt;https://github.com/frioux/DBIx-Class-Helpers/commit/5fefda2e5dafb0b78e9ee5a687fb698899d8d2ff&gt; ) I decided that I needed to upgrade DBIC and that maintaining these date ops was no longer tenable. Armed with three more years of experience than I had when I started I embarked on converting the date ops to date methods, that would work as Helpers. In addition to not being core, so I could release at my own pace, I could also version the API, so if I end up making some critical mistakes or needing to break the API for some features in the future, I can merely release &quot;::DateMethods2&quot;. So without further ado:</p> <h2>Announcing &quot;DBIx::Class::Helper::ResultSet::DateMethods1&quot;</h2>
<p>Do you store dates in your database? Do you ever want to manipulate them efficiently? Well here's your solution!</p>
<p>First, how do you search in a more comprehensible way?</p>

<pre> $rs-&gt;dt_on_or_before(
   { -ident =&gt; '.when_created' },
   DateTime-&gt;now-&gt;subtract(days =&gt; 7),
 );
</pre>
<p>&quot;dt_on_or_before&quot; (as well as &quot;dt_before&quot;, &quot;dt_on_or_after&quot;, or &quot;dt_after&quot;) merely aliases &quot;&lt;=&quot;, &quot;&lt;&quot;, &quot;&gt;=&quot;, and &quot;&gt;&quot;, respectively. Instead of trying to think about the numerical meaning of a date on a timeline, just use these named methods. In addition to the nicer name, they can take DateTime object (which are automatically converted to UTC), and autoprepend &quot;current_source_alias&quot; in DBIx::Class::ResultSet when passed an &quot;-ident&quot; that starts with a &quot;.&quot;. You can pass any of a value, a column (via &quot;-ident&quot;), a subquery, literal sql, or a &quot;DateTime&quot; object to either parameter slots of these methods.</p>
<p>Second, how do I really leverage this module to do stuff with dates in my database?</p>
<p>Here's a query I originally wrote with date ops. Basically it groups some columns by some &quot;date parts&quot; like year, month, day, etc. You can use it to make nice reports of things like how many things have been done per month, or maybe find out if the system is more busy in the summer:</p>

<pre> $rs-&gt;search(undef, {
    columns =&gt; {
       count =&gt; '*',
       year  =&gt; $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year'),
       month =&gt; $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'month'),
    },
    group_by =&gt; [
      $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'year'),
      $rs-&gt;dt_SQL_pluck({ -ident =&gt; '.start' }, 'month'),
    ],
 )-&gt;hri-&gt;all
</pre>
<p>I use that exact query (though I give the user a UI for which dateparts to include) in my system, and it works on SQL Server and SQLite, and it's fast. Awesome.</p>
<p>Or how about a query to discover how many issues were resolved before the next full day after their creation? Check it out:</p>

<pre> # note that 'day', 1 should also work
 $rs-&gt;dt_before(
   { -ident =&gt; '.resolution' },
   $rs-&gt;dt_SQL_add({ -ident =&gt; '.creation' }, 'hour', 24),
 )-&gt;all
</pre>
<p>Both of the above queries work on all of the supported datebases!</p>
<p>Third, some little helpers to extend the above.</p>
<p>On top of those things, I also throw in a couple other handy methods. One, &quot;utc&quot; converts a DateTime object to a string, in the UTC timezone. Hopefully you shouldn't need it directly, but I've already ended up using it in places where our code forced me to return a simple hash to get merged into a search query, instead of letting me call methods on an RS.</p>
<p>Another lagniappe is &quot;utc_now&quot; which returns some literal sql that resolves to the current date and time in UTC on your database. You can pass it in to search just like you would datetime. So if your server and your database have in sync clocks, these would do the same thing:</p>

<pre> $rs-&gt;dt_on_or_before(
   { -ident =&gt; '.when_created' },
   DateTime-&gt;now-&gt;subtract(days =&gt; 7),
 );
 $rs-&gt;dt_on_or_before(
   { -ident =&gt; '.when_created' },
   $rs-&gt;dt_SQL_add($rs-&gt;utc-&gt;now, 'day', -7),
 );
</pre>
<p>(NOTE: many people seem to hold suspect the idea that the clock is correct on a given server. If you can't trust the clock of a server, you probably can't trust the server. Use NTP.)</p>
<p>And that's it. I hope you can use and enjoy these helpers!</p> <h2>SEE ALSO</h2>
<p>original blog post &lt;https://blog.afoolishmanifesto.com/posts/announcing-helper-resultset-datemethods1/&gt;</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
