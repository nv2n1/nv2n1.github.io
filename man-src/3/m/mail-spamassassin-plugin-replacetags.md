---
title: "Mail::SpamAssassin::Plugin::ReplaceTags(3)"
name: "mail-spamassassin-plugin-replacetags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-replacetags/"
description: "Mail::SpamAssassin::Plugin::ReplaceTags – tags for SpamAssassin rules"
---

<p>Mail::SpamAssassin::Plugin::ReplaceTags – tags for SpamAssassin rules</p>
<p>The plugin allows rules to contain regular expression tags to be used in regular expression rules. The tags make it much easier to maintain complicated rules.</p>
<p>Warning: This plugin relies on data structures specific to this version of SpamAssassin; it is not guaranteed to work with other versions of SpamAssassin.</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin    Mail::SpamAssassin::Plugin::ReplaceTags
  replace_start &lt;
  replace_end   &gt;
  replace_tag   A       [a@]
  replace_tag   G       [gk]
  replace_tag   I       [il|!1y\?\xcc\xcd\xce\xcf\xec\xed\xee\xef]
  replace_tag   R       [r3]
  replace_tag   V       (?:[vu]|\\\/)
  replace_tag   SP      [\s~_-]
  body          VIAGRA_OBFU     /(?!viagra)&lt;V&gt;+&lt;SP&gt;*&lt;I&gt;+&lt;SP&gt;*&lt;A&gt;+&lt;SP&gt;*&lt;G&gt;+&lt;SP&gt;*&lt;R&gt;+&lt;SP&gt;*&lt;A&gt;+/i
  describe      VIAGRA_OBFU     Attempt to obfuscate "viagra"
  replace_rules VIAGRA_OBFU</code></pre><h2>RULE DEFINITIONS AND PRIVILEGED SETTINGS</h2>
<dl> 
<dt>replace_tag tagname expression</dt> 
<dd>Assign a valid regular expression to tagname. <p>Note: It is not recommended to put quantifiers inside the tag, it's better to put them inside the rule itself for greater flexibility.</p> </dd> 
<dt>replace_pre tagname expression</dt> 
<dd>Assign a valid regular expression to tagname. The expression will be placed before each tag that is replaced.</dd> 
<dt>replace_inter tagname expression</dt> 
<dd>Assign a valid regular expression to tagname. The expression will be placed between each two immediately adjacent tags that are replaced.</dd> 
<dt>replace_post tagname expression</dt> 
<dd>Assign a valid regular expression to tagname. The expression will be placed after each tag that is replaced.</dd> 
<dt>replace_rules list_of_tests</dt> 
<dd>Specify a list of symbolic test names (separated by whitespace) of tests which should be modified using replacement tags. Only simple regular expression body, header, uri, full, rawbody tests are supported.</dd> 
<dt>replace_start string</dt> 
 
<dt>replace_end string</dt> 
<dd>String(s) which indicate the start and end of a tag inside a rule. Only tags enclosed by the start and end strings are found and replaced.</dd>
</dl>
