---
title: "make_combined_log2(1)"
name: "make_combined_log2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_combined_log2/"
description: "make_combined_log.pl – make combined logfile from SQL database"
---

<p>make_combined_log.pl – make combined logfile from SQL database</p> <h2>SYNOPSIS</h2>
<pre><code>make_combined_log.pl &lt;days&gt; &lt;virtual host&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This perl script extracts the httpd access data from a MySQL database and formats it properly for parsing by 3rd-party log analysis tools.</p>
<p>The script is intended to be run out by cron. Its commandline arguments tell it how many days' worth of access records to extract, and which virtual_host you are interested in (because many people log several virthosts to one MySQL db.) This permits you to run it daily, weekly, every 9 days -- whatever you decide.</p>
 <h2>NOTE</h2>
<p>By &quot;days&quot; I mean &quot;chunks of 24 hours prior to the moment this script is run.&quot; So if you run it at 4:34 p.m. on the 12th, it will go back through 4:34 p.m. on the 11th.</p>
 <h2>KNOWN ISSUES</h2>
<p>Because GET and POST are not discriminated in the MySQL log, we'll just assume that all requests are GETs. This should have negligible effect on any analysis software. This could be remedied IF you stored the full HTTP request in your database instead of just the URI, but that's going to cost you a LOT of space really quickly...</p>
<p>Because this is somewhat of a quick hack it doesn't do the most robust error checking in the world. Run it by hand to confirm your usage before putting it in crontab.</p>
 <h2>AUTHOR</h2>
<p>Edward Rudd &lt;eddie@omegaware.com&gt;</p>
 <h2>MAN PAGE CREATED BY</h2>
<p>Michael A. Toth &lt;lirul.lists@gmail.com&gt; - based on comments of script</p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man (1)</b> by the same author.</p>
