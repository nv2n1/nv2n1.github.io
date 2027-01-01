---
title: "Mail::SpamAssassin::Plugin::Phishing(3)"
name: "mail-spamassassin-plugin-phishing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-phishing/"
description: "Mail::SpamAssassin::Plugin::Phishing – check uris against phishing feed"
---

<p>Mail::SpamAssassin::Plugin::Phishing – check uris against phishing feed</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::Phishing
  ifplugin Mail::SpamAssassin::Plugin::Phishing
    phishing_openphish_feed /etc/spamassassin/openphish-feed.txt
    phishing_phishtank_feed /etc/spamassassin/phishtank-feed.csv
    phishing_phishstats_feed /etc/spamassassin/phishstats-feed.csv
    phishing_phishing_database_feed /etc/spamassassin/phishing-database-feed.csv
    body     URI_PHISHING      eval:check_phishing()
    describe URI_PHISHING      Url match phishing in feed
  endif</code></pre><h2>DESCRIPTION</h2>
<p>This plugin finds uris used in phishing campaigns detected by OpenPhish, PhishTank or PhishStats feeds.</p>
<p>The Openphish free feed is updated every 6 hours and can be downloaded from https://openphish.com/feed.txt.</p>
<p>The PhishTank free feed is updated every 1 hours and can be downloaded from http://data.phishtank.com/data/online-valid.csv. To avoid download limits a registration is required.</p>
<p>The PhishStats feed is updated every 90 minutes and can be downloaded from https://phishstats.info/phish_score.csv.</p>
<p>The Phishing Database feed is updated every few hours and can be downloaded from https://phish.co.za/latest/phishing-links-ACTIVE.txt</p> <h2>ADMIN PREFERENCES</h2>
<p>The following options can be used in site-wide (&quot;local.cf&quot;) configuration files to customize how the module handles phishing uris</p>
<dl> 
<dt>phishing_openphish_feed</dt> 
<dd>Absolute path of the downloaded OpenPhish datafeed.</dd> 
<dt>phishing_phishtank_feed</dt> 
<dd>Absolute path of the downloaded PhishTank datafeed.</dd> 
<dt>phishing_uri_noparam ( 0 | 1 ) (default: 0)</dt> 
<dd>If this option is set uri parameters will not be take into consideration when parsing the phishing uris datafeed. If this option is enabled and the url without parameters has no subdirectories (like https://www.kisa.link/url_redirector.php?url=...) the url will be skipped.</dd> 
<dt>phishing_phishstats_feed</dt> 
<dd>Absolute path of the downloaded PhishStats datafeed.</dd> 
<dt>phishing_phishstats_minscore ( 0 - 10 ) (default: 6)</dt> 
<dd>Minimum score to take into consideration for phishing uris downloaded from PhishStats datafeed.</dd> 
<dt>phishing_phishing_database_feed</dt> 
<dd>Absolute path of the downloaded Phishing Database datafeed.</dd>
</dl> <h2>ADMIN PREFERENCES</h2>
<p>The following options can be used in site-wide (&quot;local.cf&quot;) configuration files to customize how the module handles phishing uris</p>
