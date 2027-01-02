---
title: "cyrus-dav_reconstruct(1)"
name: "cyrus-dav_reconstruct"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyrus-dav_reconstruct/"
description: "dav_reconstruct – Cyrus IMAP documentation"
---

<p>dav_reconstruct – Cyrus IMAP documentation</p>
<p>Rebuild the caldav and carddav database for a user/set of users.</p> <h2>SYNOPSIS</h2>
<pre><code>dav_reconstruct [ -C alt_config] [ -A &lt;audit tool&gt; ] [ -a ] &lt;userid_list&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>dav_reconstruct</b> fixes up the dav internal sqlite database which is used for lots of the dav commands to make them more efficient.</p>
<p>Any corruption to the dav database can cause the wrong stuff to be returned via caldav/carddav. Using dav_reconstruct can correct these faults.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C alt_config</b></dt> 
<dd>Alternative config file with cyrus settings.</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Process all users on this store.</dd>
</dl><dl> 
<dt><b>-A audit-tool, --audit-tool=audit-tool</b></dt> 
<dd>Name of a program to take two sqlite databases and compare them. This option currently does not work.</dd>
</dl><dl> 
<dt><b>userid_list</b></dt> 
<dd>List of users whose cal/card dav information you need to fix.</dd>
</dl><h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
