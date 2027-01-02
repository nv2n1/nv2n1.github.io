---
title: "Rex::Commands::Cron(3)"
name: "rex-commands-cron"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-cron/"
description: "Rex::Commands::Cron – Simple Cron Management"
---

<p>Rex::Commands::Cron – Simple Cron Management</p> <h2>DESCRIPTION</h2>
<p>With this Module you can manage your cronjobs.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Cron;
 cron add =&gt; "root", {
        minute =&gt; '5',
        hour  =&gt; '*',
        day_of_month   =&gt; '*',
        month =&gt; '*',
        day_of_week =&gt; '*',
        command =&gt; '/path/to/your/cronjob',
      };
 cron list =&gt; "root";
 cron delete =&gt; "root", 3;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>cron_entry($name, %option)</h3>
<p>Manage cron entries.</p>

<pre> cron_entry &quot;reload-httpd&quot;,
   ensure       =&gt; &quot;present&quot;,
   command      =&gt; &quot;/etc/init.d/httpd restart&quot;,
   minute       =&gt; &quot;1,5&quot;,
   hour         =&gt; &quot;11,23&quot;,
   month        =&gt; &quot;1,5&quot;,
   day_of_week  =&gt; &quot;1,3&quot;,
   day_of_month =&gt; &quot;1,3,5&quot;,
   user         =&gt; &quot;root&quot;,
   on_change    =&gt; sub { say &quot;cron added&quot;; };
 # remove an entry
 cron_entry &quot;reload-httpd&quot;,
   ensure       =&gt; &quot;absent&quot;,
   command      =&gt; &quot;/etc/init.d/httpd restart&quot;,
   minute       =&gt; &quot;1,5&quot;,
   hour         =&gt; &quot;11,23&quot;,
   month        =&gt; &quot;1,5&quot;,
   day_of_week  =&gt; &quot;1,3&quot;,
   day_of_month =&gt; &quot;1,3,5&quot;,
   user         =&gt; &quot;root&quot;,
   on_change    =&gt; sub { say &quot;cron removed.&quot;; };
</pre> <h3>cron($action =&gt; $user, ...)</h3>
<p>With this function you can manage cronjobs.</p>
<p>List cronjobs.</p>

<pre> use Rex::Commands::Cron;
 use Data::Dumper;
 task &quot;listcron&quot;, &quot;server1&quot;, sub {
   my @crons = cron list =&gt; &quot;root&quot;;
   print Dumper(\@crons);
 };
</pre>
<p>Add a cronjob.</p>
<p>This example will add a cronjob running on minute 1, 5, 19 and 40. Every hour and every day.</p>

<pre> use Rex::Commands::Cron;
 use Data::Dumper;
 task &quot;addcron&quot;, &quot;server1&quot;, sub {
    cron add =&gt; &quot;root&quot;, {
      minute =&gt; &quot;1,5,19,40&quot;,
      command =&gt; '/path/to/your/cronjob',
    };
 };
</pre>
<p>This example will add a cronjob running on the 1st, 3rd and 5th day of January and May, but only when it's a Monday or Wednesday. On those days, the job will run when the hour is 11 or 23, and the minute is 1 or 5 (in other words at 11:01, 11:05, 23:01 and 23:05).</p>

<pre> task &quot;addcron&quot;, &quot;server1&quot;, sub {
    cron add =&gt; &quot;root&quot;, {
      minute =&gt; &quot;1,5&quot;,
      hour  =&gt; &quot;11,23&quot;,
      month  =&gt; &quot;1,5&quot;,
      day_of_week =&gt; &quot;1,3&quot;,
      day_of_month =&gt; &quot;1,3,5&quot;,
      command =&gt; '/path/to/your/cronjob',
    };
 };
</pre>
<p>Delete a cronjob.</p>
<p>This example will delete the 4th cronjob. Counting starts with zero (0).</p>

<pre> task &quot;delcron&quot;, &quot;server1&quot;, sub {
    cron delete =&gt; &quot;root&quot;, 3;
 };
</pre>
<p>Managing Environment Variables inside cron.</p>

<pre> task &quot;mycron&quot;, &quot;server1&quot;, sub {
    cron env =&gt; user =&gt; add =&gt; {
      MYVAR =&gt; &quot;foo&quot;,
    };
    cron env =&gt; user =&gt; delete =&gt; $index;
    cron env =&gt; user =&gt; delete =&gt; 1;
    cron env =&gt; user =&gt; &quot;list&quot;;
 };
</pre>
