---
title: "bbstored(8)"
name: "bbstored"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbstored/"
description: "bbstored – Box Backup store daemon"
---

<p>bbstored – Box Backup store daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bbstored [config-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>bbstored</b> runs on a central server. Clients running <b>bbackupd</b> connect to the server and upload files.</p>
<p>The only argument is optional and specifies a non-default configuration file. By default it will look for the configuration file as <i>/etc/box/bbstored.conf</i>.</p> <h2>FILES</h2>
<p><i>/etc/box/bbstored.conf</i></p> <h2>SEE ALSO</h2>
<p><b>bbstored.conf</b>(5), <b>bbstored-config</b>(8), <b>raidfile-config</b>(8), <b>raidfile.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
