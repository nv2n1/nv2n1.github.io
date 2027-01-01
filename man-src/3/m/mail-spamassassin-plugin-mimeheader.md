---
title: "Mail::SpamAssassin::Plugin::MIMEHeader(3)"
name: "mail-spamassassin-plugin-mimeheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-mimeheader/"
description: "MIMEHeader – perform regexp tests against MIME headers"
---

<p>MIMEHeader – perform regexp tests against MIME headers</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin    Mail::SpamAssassin::Plugin::MIMEHeader
  mimeheader    NAME_OF_RULE    Content-Id =~ /foo/</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows regexp rules to be written against MIME headers in the message.</p> <h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<dl> 
<dt>mimeheader NAME_OF_RULE Header-Name =~ /pattern/modifiers</dt> 
<dd>Specify a rule. &quot;NAME_OF_RULE&quot; is the name of the rule to be used, &quot;Header-Name&quot; is the name of the MIME header to check, and &quot;/pattern/modifiers&quot; is the Perl regular expression to match against this. <p>Note that in a message of multiple parts, each header will be checked against the pattern separately. In other words, if multiple parts have a 'Content-Type' header, each header's value will be tested individually as a separate string.</p> <p>Header names are considered case-insensitive.</p> <p>The header values are normally cleaned up a little; for example, whitespace around the newline character in &quot;folded&quot; headers will be replaced with a single space. Append &quot;:raw&quot; to the header name to retrieve the raw, undecoded value, including pristine whitespace, instead.</p> </dd> 
<dt>tflags NAME_OF_RULE range=x-y</dt> 
<dd>Match only from specific MIME parts, indexed in the order they are parsed. Part 1 = main message headers. Part 2 = next part etc.  <pre> range=1    (match only main headers, not any subparts)
 range=2-   (match any subparts, but not the main headers)
 range=-3   (match only first three parts, including main headers)
 range=2-3  (match only first two subparts)
    </pre> </dd> 
<dt>tflags NAME_OF_RULE concat</dt> 
<dd>Concatenate all headers from all mime parts (possible range applied) into a single string for matching. This allows matching headers across multiple parts with single regex. Normally pattern is tested individually for different mime parts.</dd>
</dl>
