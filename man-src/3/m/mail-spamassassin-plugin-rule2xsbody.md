---
title: "Mail::SpamAssassin::Plugin::Rule2XSBody(3)"
name: "mail-spamassassin-plugin-rule2xsbody"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-rule2xsbody/"
description: "Mail::SpamAssassin::Plugin::Rule2XSBody – speed up SpamAssassin by compiling regexps"
---

<p>Mail::SpamAssassin::Plugin::Rule2XSBody – speed up SpamAssassin by compiling regexps</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::Rule2XSBody</code></pre><h2>DESCRIPTION</h2>
<p>This plugin will use native-code object files representing the ruleset, in order to provide significant speedups in rule evaluation.</p>
<p>Note that &quot;sa-compile&quot; must be run in advance, in order to compile the ruleset using &quot;re2c&quot; and the C compiler. See the &quot;sa-compile&quot; documentation for more details.</p>
