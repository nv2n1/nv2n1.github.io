---
title: "Mail::SpamAssassin::Plugin::Reuse(3)"
name: "mail-spamassassin-plugin-reuse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-reuse/"
description: "Mail::SpamAssassin::Plugin::Reuse – For reusing old rule hits during a mass-check"
---

<p>Mail::SpamAssassin::Plugin::Reuse – For reusing old rule hits during a mass-check</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin    Mail::SpamAssassin::Plugin::Reuse
  ifplugin      Mail::SpamAssassin::Plugin::Reuse
  reuse NETWORK_RULE [ NETWORK_RULE_OLD_NAME ]
  run_reuse_tests_only 0/1
  endif</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this plugin is to work in conjunction with <b>mass-check</b> <b>--reuse</b> to map rules hit in input messages to rule hits in the mass-check output.</p>
<p>run_reuse_tests_only 1 is special option for spamassassin/spamd use. Only reuse flagged tests will be run. It will also _enable_ network/DNS lookups. This is mainly intended for fast mass processing of corpus messages, so they can be properly reused later. For example: <br/> spamd --pre=&quot;loadmodule Mail::SpamAssassin::Plugin::Reuse&quot; \ <br/> --pre=&quot;run_reuse_tests_only 1&quot; ... Such dedicated spamd could be scripted to add X-Spam-Status header to messages efficiently.</p>
