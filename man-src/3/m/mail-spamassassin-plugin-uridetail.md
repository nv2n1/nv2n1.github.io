---
title: "Mail::SpamAssassin::Plugin::URIDetail(3)"
name: "mail-spamassassin-plugin-uridetail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-uridetail/"
description: "URIDetail – test URIs using detailed URI information"
---

<p>URIDetail – test URIs using detailed URI information</p> <h2>SYNOPSIS</h2>
<p>This plugin creates a new rule test type, known as "uri_detail". These rules apply to all URIs found in the message.</p><pre><code>  loadplugin    Mail::SpamAssassin::Plugin::URIDetail</code></pre><h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<p>The format for defining a rule is as follows:</p>

<pre>  uri_detail SYMBOLIC_TEST_NAME key1 =~ /value1/i  key2 !~ /value2/ ...
</pre>
<p>Supported keys are:</p>
<p>&quot;raw&quot; is the raw URI prior to any cleaning (e.g. &quot;http://spamassassin.apache%2Eorg/&quot;).</p>
<p>&quot;type&quot; is the tag(s) which referenced the raw_uri. <i>parsed</i> is a faked type which specifies that the raw_uri was parsed from the rendered text. <i>redirect</i> is a faked type which specifies that the raw_uri was discovered by following a URL redirector (see the Redirectors plugin); the tag(s) from the originating URI are also preserved on the redirected entry.</p>
<p>&quot;cleaned&quot; is a list including the raw URI and various cleaned versions of the raw URI (http://spamassassin.apache%2Eorg/, https://spamassassin.apache.org/).</p>
<p>&quot;text&quot; is the anchor text(s) (text between &lt;a&gt; and &lt;/a&gt;) that linked to the raw URI.</p>
<p>&quot;domain&quot; is the domain(s) found in the cleaned URIs, as trimmed to registrar boundary by <b>Mail::SpamAssassin::Util::RegistrarBoundaries</b>(3).</p>
<p>&quot;host&quot; is the full host(s) in the cleaned URIs. (Supported since SA 3.4.5)</p>
<p>Example rule for matching a URI where the raw URI matches &quot;%2Ebar&quot;, the domain &quot;bar.com&quot; is found, and the type is &quot;a&quot; (an anchor tag).</p>

<pre>  uri_detail TEST1 raw =~ /%2Ebar/  domain =~ /^bar\.com$/  type =~ /^a$/
</pre>
<p>Example rule to look for suspicious &quot;https&quot; links:</p>

<pre>  uri_detail FAKE_HTTPS text =~ /\bhttps:/  cleaned !~ /\bhttps:/
</pre>
<p>Regular expressions should be delimited by slashes.</p>
<p>Negating matches is supported in SpamAssassin 4.0.2 or higher by prefixing the key with an exclamation mark.</p>
<p>Example rule to look for links where the text contains &quot;id.me&quot; but the host is not &quot;id.me&quot;:</p>

<pre>  uri_detail FAKE_ID_ME   text =~ /\bid\.me\b/  !host =~ /^id\.me$/
</pre>
<p>The difference between '!key =~ ...' and 'key !~ ...' is due to the fact that keys can contain multiple values. '!key =~ ...' will be true if none of the values match the regex, while 'key !~ ...' will be true if any of the values do not match the regex.</p>
<p>For example, consider the following data structure:</p>

<pre>  {
    host =&gt; {
      'id.me' =&gt; 1,
      'example.com' =&gt; 1,
    },
    text =&gt; [
      'Login to ID.me'
    ]
  }
</pre>
<p>The rule 'host !~ /^id\.me$/' would be true, because 'example.com' does not match the regex. The rule '!host =~ /^id\.me$/' would be false, because it is the logical negation of 'host =~ /^id\.me$/' which is true because 'id.me' matches the regex.</p>
<p>There must not be any whitespace between the key and the negation operator.</p>
