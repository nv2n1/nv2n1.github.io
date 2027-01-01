---
title: "cyrus-cyr_buildinfo(8)"
name: "cyrus-cyr_buildinfo"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_buildinfo/"
description: "cyr_buildinfo – Cyrus IMAP documentation"
---

<p>cyr_buildinfo – Cyrus IMAP documentation</p>
<p>Cyrus build-configuration inspection tool</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_buildinfo [ -C config-file ] [format]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_buildinfo</b> is a tool to inspect the build configuration of a Cyrus release. The intent is to provide compilation settings during runtime and testing.</p>
<p><b>cyr_buildinfo</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>This option is ignored, but accepted for compatibility with other Cyrus tools.</dd>
</dl><dl> 
<dt><b>format</b></dt> 
<dd>Specify one of the following:</dd>
</dl> <p><b>pretty</b> - print the build configuration in indented JSON format. This is the default.</p><p><b>dense</b> - print the build configuration in dense JSON format.</p>
<p><b>flat</b> - print the build configuration as flattened properties. Note that the print order is non-deterministic.</p>
<h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
