---
title: "Mail::SpamAssassin::Plugin::URILocalBL(3)"
name: "mail-spamassassin-plugin-urilocalbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-urilocalbl/"
description: "URILocalBL – blocklist URIs using local information (ISP names, address lists, and country codes)"
---

<p>URILocalBL – blocklist URIs using local information (ISP names, address lists, and country codes)</p> <h2>SYNOPSIS</h2>
<p>This plugin creates some new rule test types, such as "uri_block_cc", "uri_block_cidr", and "uri_block_isp". These rules apply to the URIs found in the HTML portion of a message, i.e. &lt;a href=...&gt; markup.</p><pre><code>  loadplugin    Mail::SpamAssassin::Plugin::URILocalBL</code></pre><p>Why local blocklisting? There are a few excellent, effective, and well-maintained DNSBL's out there. But they have several drawbacks:</p><ul> <li>blocklists can cover tens of thousands of entries, and you can't select which ones you use;</li> <li>verifying that it's correctly configured can be non-trivial;</li> <li>new blocklisting entries may take a while to be detected and entered, so it's not instantaneous.</li>
</ul><p>Sometimes all you want is a quick, easy, and very surgical blocklisting of a particular site or a particular ISP. This plugin is defined for that exact usage case.</p><h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<p>The format for defining a rule is as follows:</p>

<pre>  uri_block_cc SYMBOLIC_TEST_NAME cc1 cc2 cc3 cc4 ..
  uri_block_cc SYMBOLIC_TEST_NAME !cc1 !cc2 ..
</pre>
<p>or:</p>

<pre>  uri_block_cont SYMBOLIC_TEST_NAME co1 co2 co3 co4 ..
  uri_block_cont SYMBOLIC_TEST_NAME !co1 !co2 ..
</pre>
<p>or:</p>

<pre>  uri_block_cidr SYMBOLIC_TEST_NAME a.a.a.a b.b.b.b/cc
</pre>
<p>or:</p>

<pre>  uri_block_isp SYMBOLIC_TEST_NAME &quot;Data Rancid&quot; McCarrier Phishers-r-Us
</pre>
<p>Example rule for matching a URI in China:</p>

<pre>  uri_block_cc TEST1 cn
</pre>
<p>If you specify list of negations, such rule will match ANY country except the listed ones (Finland, Sweden):</p>

<pre>  uri_block_cc TEST1 !fi !se
</pre>
<p>Continents uri_block_cont works exactly the same as uri_block_cc.</p>
<p>This would block the URL http://www.baidu.com/index.htm. Similarly, to match a Spam-haven netblock:</p>

<pre>  uri_block_cidr TEST2 65.181.64.0/18
</pre>
<p>would match a netblock where several phishing sites were recently hosted.</p>
<p>And to block all CIDR blocks registered to an ISP, one might use:</p>

<pre>  uri_block_isp TEST3 &quot;Data Rancid&quot; ColoCrossing
</pre>
<p>Quote ISP names containing spaces.</p>
<p>Lastly, if there's a country that you want to block but there's an explicit host you wish to exempt from that blocklist, you can use:</p>

<pre>  uri_block_exclude TEST1 www.baidu.com
</pre>
<p>if you wish to exempt URL's referring to this host. The same syntax is applicable to CIDR and ISP blocks as well.</p> <h2>DEPENDENCIES</h2>
<p>The Country-Code based filtering can use any Mail::SpamAssassin::GeoDB supported module like MaxMind::DB::Reader (GeoIP2) or Geo::IP. ISP based filtering might require a paid subscription database like GeoIPISP.</p>
