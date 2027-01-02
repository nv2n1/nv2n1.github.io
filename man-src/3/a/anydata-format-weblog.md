---
title: "AnyData::Format::Weblog(3)"
name: "anydata-format-weblog"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-weblog/"
description: "AnyData::Format::Weblog – tiedhash & DBI/SQL access to HTTPD Logs"
---

<p>AnyData::Format::Weblog – tiedhash &amp; DBI/SQL access to HTTPD Logs</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $weblog = adTie( 'Weblog', $filename );
 while (my $hit = each %$weblog) {
    print $hit-&gt;{remotehost},"\n" if $hit-&gt;{request} =~ /mypage.html/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('hits','Weblog','access_log','ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT remotehost FROM hits WHERE request LIKE '%mypage.html%'
 });
 # ... other DBI/SQL read operations</code></pre><h2>DESCRIPTION</h2>
<p>This is a plug-in format parser for the AnyData and DBD::AnyData modules. You can gain read access to Common Log Format files web server log files (e.g. NCSA or Apache) either through tied hashes or arrays or through SQL database queries.</p>
<p>Fieldnames are taken from the W3 definitions found at</p>
<p>http://www.w3.org/Daemon/User/Config/Logging.html#common-logfile-format</p>

<pre> remotehost
 usernname
 authuser
 date
 request
 status
 bytes
</pre>
<p>In addition, two extra fields that may be present in extended format logfiles are:</p>

<pre> referer
 client
</pre>
<p>This module does not currently support writing to weblog files.</p>
<p>Please refer to the documentation for AnyData.pm and DBD::AnyData.pm for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
