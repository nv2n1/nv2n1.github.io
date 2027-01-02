---
title: "bbstored-config(8)"
name: "bbstored-config"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbstored-config/"
description: "bbstored-config – Box Backup store daemon configuration file generator"
---

<p>bbstored-config – Box Backup store daemon configuration file generator</p> <h2>SYNOPSIS</h2>
<pre><code>bbstored-config configdir servername username</code></pre><h2>DESCRIPTION</h2>
<p>The bbstored-config script creates configuration files and server certificates for a bbstored instance. It takes three parameters:</p>
<p>configdir</p>
<p>The directory where config files will reside. A <i>bbstored</i> subdirectory will be created where several config files will reside. The <i>bbstored.conf</i> file will be created in <i>configdir</i>.</p>
<p>servername</p>
<p>The name of the server that is being configured. Usually the fully qualified domain name of the machine in question.</p>
<p>username</p>
<p>The name of the user that should be running the <b>bbstored</b> process. Recommended name: _bbstored.</p>
<p>A valid <b>raidfile.conf</b>(5) must be found in configdir. Several steps are taken during the run of <b>bbstored-config</b>:</p>

<p>•Server certificates are created. This requires interaction from the operator.</p>

<p>•The RAID volumes are checked to ensure that the configuration is consistent and will work.</p>

<p>•Instructions for next steps to take are shown. These steps may be different for different OS platforms, so pay close attention to these instructions.</p> <h2>FILES</h2>
<p><i>/etc/box/bbstored.conf</i></p> <h2>SEE ALSO</h2>
<p><b>bbstored.conf</b>(5), <b>bbstored</b>(8), <b>bbstored-certs</b>(8), <b>raidfile-config</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
