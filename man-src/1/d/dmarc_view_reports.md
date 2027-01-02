---
title: "dmarc_view_reports(1)"
name: "dmarc_view_reports"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmarc_view_reports/"
description: "dmarc_view_reports – view the contents of the DMARC data store"
---

<p>dmarc_view_reports – view the contents of the DMARC data store</p> <h2>SYNOPSIS</h2>
<pre><code>  dmarc_view_reports [ --option=value ]</code></pre><p>Dumps the contents of the DMARC data store to your terminal. The most recent records are show first.</p><h3>Search Options</h3><pre><code>    rid          - report ID (internal database ID)
    author       - report author (Yahoo! Inc, google.com, etc..)
    from_dom     - message sender domain
    begin        - epoch start time to display messages after
    end          - epoch end time to display messages before
    disposition  - DMARC disposition (none,quarantine,reject)
    dkim         - DKIM alignment result (pass/fail)
    spf          - SPF alignment result  (pass/fail)
    limit        - limit number of reports returned (defaults to 100)
    sort         - sort by: rid, author, from_domain, begin, end (append :asc or :desc)</code></pre><p>The default sort is "rid:desc" (newest reports first). You can also use "--sort=newest" or "--sort=oldest".</p><p>Prefix a value with "!" to negate the match (exclude matching records). This is supported for "author", "from_dom", "disposition", "dkim", and "spf". For example, "--author=!google.com" will exclude reports authored by google.com.</p><h3>Other Options</h3><pre><code>  dmarc_view_reports [ --geoip --dns --help --verbose ]
    geoip        - do GeoIP lookups (requires the free Maxmind GeoCityLitev6 database).
    dns          - do reverse DNS lookups and display hostnames
    help         - print this syntax guide
    verbose      - print additional debug info</code></pre><h2>EXAMPLES</h2>
<p>To view a specific report by its ID:</p>

<pre>  dmarc_view_reports --rid=560
</pre>
<p>To search for all reports from google.com that failed DMARC alignment:</p>

<pre>  dmarc_view_reports --author=google.com --dkim=fail --spf=fail
</pre>
<p>Note that we don't use --disposition. That would only tell us the result of applying DMARC policy, not necessarily if the messages failed DMARC alignment.</p>
<p>To exclude reports from google.com:</p>

<pre>  dmarc_view_reports --author=!google.com
</pre>
<p>To exclude rows with a specific disposition:</p>

<pre>  dmarc_view_reports --disposition=!none
</pre>
<p>To show only the newest 50 reports:</p>

<pre>    dmarc_view_reports --limit=50
</pre>
<p>To view oldest reports first:</p>

<pre>    dmarc_view_reports --sort=oldest
</pre>
<p>To display GeoIP lookup data for the source ip:</p>

<pre>  dmarc_view_reports --geoip
</pre>
<p>By default; city, country_code &amp; continent_code are shown. You can optionally pass a comma delimited string to --geoip= with any of the following fields:</p>
<p>country_code country_code3 country_name region region_name city postal_code latitude longitude time_zone area_code continent_code metro_code</p>

<pre>  dmarc_view_reports --geoip=country_name,continent_code
  dmarc_view_reports --geoip=continent_code,country_name # keep order
  dmarc_view_reports --geoip=city,city,city              # repeat
</pre> <h2>SAMPLE OUTPUT</h2>
<pre> ID             Recipient           From/Sender     Report-Start
  | -- Qty                        Source IP   Disposition    DKIM     SPF
 570        theartfarm.com          simerson.net  2013-05-20 09:40:50
  | --   1                   75.126.200.152    quarantine    fail    fail
 568              yeah.net              tnpi.net  2013-05-21 09:00:00
  | --   1                   111.176.77.138        reject    fail    fail
 567               126.com              tnpi.net  2013-05-21 09:00:00
  | --   1                    49.73.135.125        reject    fail    fail
 565            google.com             mesick.us  2013-05-20 17:00:00
  | --  88                   208.75.177.101          none    pass    pass
 564            google.com        theartfarm.com  2013-05-20 17:00:00
  | --   3                   208.75.177.101          none    pass    pass
 563            google.com          lynboyer.com  2013-05-20 17:00:00
  | --   1          2a00:1450:4010:c03::235          none    pass    fail  forwarded
  | --  12                   208.75.177.101          none    pass    pass
  | --   1                   209.85.217.174          none    pass    fail  forwarded
 561            google.com          simerson.net  2013-05-20 17:00:00
  | --   1                   208.75.177.101          none    pass    pass
 560            google.com              tnpi.net  2013-05-20 17:00:00
  | --   1                   208.75.177.101          none    pass    pass
  | --   1                    27.20.110.240        reject    fail    fail
 559           hotmail.com          lynboyer.com  2013-05-20 20:00:00
  | --   6                   208.75.177.101          none    pass    pass
</pre> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul>
