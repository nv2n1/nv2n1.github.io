---
title: "fagenrules(8)"
name: "fagenrules"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fagenrules/"
description: "fagenrules – a script that merges component fapolicyd rule files"
---

<p>fagenrules – a script that merges component fapolicyd rule files</p> <h2>SYNOPSIS</h2>
<pre><code>fagenrules [--check] [--load]</code></pre><h2>DESCRIPTION</h2>
<p><b>fagenrules</b> is a script that merges all component fapolicyd rules files, found in the fapolicyd rules directory, <i>/etc/fapolicyd/rules.d</i>, placing the merged file in <i>/etc/fapolicyd/compiled.rules</i>. Component fapolicyd rule files, must end in <i>.rules</i> in order to be processed. All other files in <i>/etc/fapolicyd/rules.d</i> are ignored.</p>
<p>The files are concatenated in order, based on their natural sort (see -v option of <a href="/docs/linux/man/1-ls/">ls</a>(1)) and stripped of empty and comment (#) lines.</p>
<p>The generated file is validated with the daemon policy parser before installation. If it differs from the existing compiled rules, it is synced and atomically renamed into <i>/etc/fapolicyd/compiled.rules</i> so the previous compiled rules remain in place on validation or installation failure.</p>
<p><b>fagenrules</b> prints the final SHA-256 ruleset identity when the installed compiled rules are unchanged or successfully updated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>test if rules have changed and need updating without overwriting compiled.rules.</dd> 
<dt><b>--load</b></dt> 
<dd>load old or newly built rules into the daemon.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/fapolicyd/rules.d/ /etc/fapolicyd/compiled.rules</p> <h2>SEE ALSO</h2>
<p><b>fapolicyd.rules</b>(5), <b>fapolicyd-cli</b>(8), <b>fapolicyd</b>(8).</p>
