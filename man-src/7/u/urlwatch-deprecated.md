---
title: "urlwatch-deprecated(7)"
name: "urlwatch-deprecated"
section: "7"
letter: "u"
url: "/docs/linux/man/7-urlwatch-deprecated/"
description: "urlwatch-deprecated – Documentation of feature deprecation in urlwatch"
---

<p>urlwatch-deprecated – Documentation of feature deprecation in urlwatch</p>
<p>As features are deprecated and cleaned up, they are documented here with steps to update your configuration for replacements.</p> <h2>NETWORKIDLE0 AND NETWORKIDLE2 FOR WAIT_UNTIL IN BROWSER JOBS (SINCE 2.28)</h2>
<p>Since version 2.28, execution of browser jobs uses Playwright instead of pyppetteer.</p>
<p>The previously-supported <b>wait_until</b> values of <b>networkidle0</b> and <b>networkidle2</b> are not supported anymore. Playwright supports the values <b>load</b>, <b>domcontentloaded</b>, <b>networkidle</b> (discouraged) or <b>commit</b> instead.</p>
<p>Existing settings of <b>networkidle0</b> and <b>networkidle2</b> will be mapped to <b>networkidle</b>, and a warning will be issued. To silence the warning and continue to use <b>networkidle</b>, specify <b>wait_until: networkidle</b> explicitly.</p> <h2>FILTERS WITHOUT SUBFILTERS (SINCE 2.22)</h2>
<p>In older urlwatch versions, it was possible to write custom filters that do not take a <b>subfilter</b> as argument.</p>
<p>If you have written your own filter code like this:</p> 
<pre>class CustomFilter(filters.FilterBase):
    &quot;&quot;&quot;My old custom filter&quot;&quot;&quot;
    __kind__ = 'foo'
    def filter(self, data):
        ...
</pre>
<p>You have to update your filter to take an optional subfilter argument (if the filter configuration does not have a subfilter defined, the value of <b>subfilter</b> will be <b>None</b>):</p> 
<pre>class CustomFilter(filters.FilterBase):
    &quot;&quot;&quot;My new custom filter&quot;&quot;&quot;
    __kind__ = 'foo'
    def filter(self, data, subfilter):
        ...
</pre>
<h2>STRING-BASED FILTER DEFINITIONS (SINCE 2.19)</h2>
<p>With urlwatch 2.19, string-based filter lists are deprecated, because they are not as flexible as dict-based filter lists and had some problems (e.g. <b>:</b> and <b>,</b> are treated in a special way and cannot be used in subfilters easily). If you have a filter definition like this:</p> 
<pre>filter: css:body,html2text:re,strip
</pre>
<p>You can get the same results with a filter definition like this:</p> 
<pre>filter:
  - css:
      selector: body
  - html2text:
      method: re
  - strip
</pre>
<p>Since <b>selector</b> is the default subfilter for <b>css</b>, and <b>method</b> is the default subfilter for <b>html2text</b>, this can also be written as:</p> 
<pre>filter:
  - css: body
  - html2text: re
  - strip
</pre>
<p>If you just have a single filter such as:</p> 
<pre>filter: html2text
</pre>
<p>You can change this filter to dict-based using:</p> 
<pre>filter:
  - html2text
</pre>
<h2>KEYRING SETTING IN SMTP REPORTER CONFIGURATION (SINCE 2.18)</h2>
<p>Since version 2.18, the SMTP reporter configuration now uses <b>auth</b> to decide if SMTP authentication should be done or not. Previously, this setting was called <b>keyring</b>. If you have an old configuration like this:</p> 
<pre>report:
  email:
    smtp:
      host: localhost
      keyring: false
      port: 25
      starttls: true
    subject: '{count} changes: {jobs}'
</pre>
<p>You can change the setting to this (replace <b>keyring</b> with <b>auth</b>):</p> 
<pre>report:
  email:
    smtp:
      host: localhost
      auth: false
      port: 25
      starttls: true
    subject: '{count} changes: {jobs}'
</pre>
<h2>COPYRIGHT</h2>
<p>2024 Thomas Perl</p>
