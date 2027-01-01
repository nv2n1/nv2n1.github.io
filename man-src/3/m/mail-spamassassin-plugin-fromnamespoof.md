---
title: "Mail::SpamAssassin::Plugin::FromNameSpoof(3)"
name: "mail-spamassassin-plugin-fromnamespoof"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-fromnamespoof/"
description: "FromNameSpoof – perform various tests to detect spoof attempts using the From header name section"
---

<p>FromNameSpoof – perform various tests to detect spoof attempts using the From header name section</p> <h2>SYNOPSIS</h2>
<p>loadplugin Mail::SpamAssassin::Plugin::FromNameSpoof</p><pre><code> # From:name and From:addr do not match, matching depends on C&lt;fns_check&gt; setting
 header  __PLUGIN_FROMNAME_SPOOF  eval:check_fromname_spoof()
 # From:name and From:addr do not match (same as above rule and C&lt;fns_check 0&gt;)
 header  __PLUGIN_FROMNAME_DIFFERENT  eval:check_fromname_different()
 # From:name and From:addr domains differ
 header  __PLUGIN_FROMNAME_DOMAIN_DIFFER  eval:check_fromname_domain_differ()
 # From:name looks like it contains an email address (not same as From:addr)
 header  __PLUGIN_FROMNAME_EMAIL  eval:check_fromname_contains_email()
 # From:name matches any To:addr
 header  __PLUGIN_FROMNAME_EQUALS_TO  eval:check_fromname_equals_to()
 # From:name and From:addr owners differ
 header  __PLUGIN_FROMNAME_OWNERS_DIFFER  eval:check_fromname_owners_differ()
 # From:name matches Reply-To:addr
 header  __PLUGIN_FROMNAME_EQUALS_REPLYTO  eval:check_fromname_equals_replyto()</code></pre><h2>DESCRIPTION</h2>
<p>Perform various tests against From:name header to detect spoofing. Steps in place to ensure minimal FPs.</p> <h2>CONFIGURATION</h2>
<p>The plugin allows you to skip emails that have been DKIM signed by specific senders:</p>

<pre>  fns_ignore_dkim googlegroups.com
</pre>
<p>FromNameSpoof allows for a configurable closeness when matching the From:addr and From:name, the closeness can be adjusted with:</p>

<pre>  fns_extrachars 50
</pre>
<p><b>Note</b> that FromNameSpoof detects the &quot;owner&quot; of a domain by the following search:</p>

<pre>  &lt;owner&gt;.&lt;tld&gt;
</pre>
<p>By default FromNameSpoof will ignore the TLD when comparing addresses:</p>

<pre>  fns_check 1
</pre>
<p>Check levels:</p>

<pre>  0 - Strict checking of From:name != From:addr
  1 - Allow for different TLDs
  2 - Allow for different aliases but same domain
</pre>
<p>&quot;Owner&quot; info can also be mapped as aliases with &quot;fns_add_addrlist&quot;. For example, to consider &quot;googlemail.com&quot; as &quot;gmail&quot;:</p>

<pre>  fns_add_addrlist (gmail) *@googlemail.com
</pre> <h2>TAGS</h2>
<p>The following tags are added to the set if a spoof is detected. They are available for use in reports, header fields, other plugins, etc.:</p>

<pre>  _FNSFNAMEADDR_
    Detected spoof address from From:name header
  _FNSFNAMEDOMAIN_
    Detected spoof domain from From:name header
  _FNSFNAMEOWNER_
    Detected spoof owner from From:name header
  _FNSFADDRADDR_
    Actual From:addr address
  _FNSFADDRDOMAIN_ 
    Actual From:addr domain
  _FNSFADDROWNER_
    Actual From:addr owner
</pre> <h2>EXAMPLE</h2>
<pre>  header  __PLUGIN_FROMNAME_SPOOF  eval:check_fromname_spoof()
  header  __PLUGIN_FROMNAME_EQUALS_TO  eval:check_fromname_equals_to()
  meta     FROMNAME_SPOOF_EQUALS_TO (__PLUGIN_FROMNAME_SPOOF &amp;&amp; __PLUGIN_FROMNAME_EQUALS_TO)
  describe FROMNAME_SPOOF_EQUALS_TO From:name is spoof to look like To: address
  score    FROMNAME_SPOOF_EQUALS_TO 1.2
</pre>
