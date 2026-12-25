---
title: "polkitd.conf(5)"
name: "polkitd-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-polkitd-conf/"
description: "polkitd.conf – The polkit system daemon configuration file"
---

<p>polkitd.conf – The polkit system daemon configuration file</p> <h2>DESCRIPTION</h2>
<p>The <b>polkitd.conf</b> file is the configuration file for the <b>polkitd</b> system daemon. The configuration format is INI style, with sections and key=value pairs.</p>
<p>The configuration file located at /etc/polkit-1/polkitd.conf has the highest precedence, if found. If not, /run/polkit-1/polkitd.conf will be used. If neither file is found, /usr/lib/polkit-1/polkitd.conf will be used. If no configuration file is found, default settings compiled into <b>polkitd</b> will be used.</p> <h2>[POLKITD] SECTION</h2>
<p>The [Polkitd] section accepts the following keys.</p> <h3>ExpirationSeconds=</h3>
<p>Specifies the default expiration time, in seconds, for temporary authorizations granted by <b>polkitd</b> via interactive authentication. The default value is 300 (5 minutes).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8),</p>
