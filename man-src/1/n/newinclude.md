---
title: "newinclude(1)"
name: "newinclude"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newinclude/"
description: "newinclude – create a binary mailing list from an :include: file"
---

<p>newinclude – create a binary mailing list from an :include: file</p> <h2>SYNOPSIS</h2>
<pre><code>newinclude list</code></pre><h2>DESCRIPTION</h2>
<p><b>newinclude</b> reads a sendmail-style <b>:include:</b> file, <i>list</i>, and converts it into a binary format in <i>list<b>.bin</b></i> <b>for use by</b> <b>fastforward</b>.</p>
<p><b>newinclude</b> first writes the mailing list to <i>list<b>.tmp</b></i><b>,</b> <b>and then moves it to</b> <i>list<b>.bin</b></i><b>.</b> <b>If there is any problem creating</b> <i>list<b>.tmp</b></i><b>,</b> <b>newinclude</b> leaves <i>list<b>.bin</b></i> <b>alone.</b></p>
<p><b>newinclude</b> always creates <i>list<b>.bin</b></i> <b>world-readable.</b></p>
<p><b>COMPATIBILITY WARNING:</b> sendmail reads <i>list</i> directly; <b>fastforward</b> needs <i>list<b>.bin</b></i><b>.</b> <b>sendmail's strategy is a disaster if you save</b> <i>list</i> to disk at the same moment that sendmail reads it; the list will be truncated at a random spot, perhaps in the middle of an address. Furthermore, if the system crashes while you are writing <i>list</i>, <i>list</i> could be filled with all sorts of garbage.</p> <h2>LIST FORMAT</h2>
<p><i>list</i> may contain any number of lines; each line may contain any number of addresses or further <b>:include:</b> files. See <b><a href="/docs/linux/man/1-newaliases/">newaliases</a></b>(1) for details on the address format. Any line in <i>file</i> beginning with # is ignored.</p>
<p><b>COMPATIBILITY WARNING:</b> <b>newinclude</b> does not support file or program deliveries in <b>:include:</b> files. You can use the secure delivery mechanisms described in <b>dot-qmail(5)</b> instead.</p>
<p><b>COMPATIBILITY WARNING:</b> Versions of sendmail before V8 did not allow comments in <b>:include:</b> files.</p> <h2>SEE ALSO</h2>
<p>fastforward(1), <a href="/docs/linux/man/1-newaliases/">newaliases</a>(1), setmaillist(1), dot-qmail(5)</p>
