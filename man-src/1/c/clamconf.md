---

title: "clamconf(1)"
name: "clamconf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamconf/"
description: "clamconf – Clam AntiVirus configuration utility"
---

<p>clamconf – Clam AntiVirus configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>clamconf [options]</code></pre><h2>DESCRIPTION</h2>
<p>clamconf displays the values of configuration options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display software version and exit.</dd> 
<dt><b>-c DIR, --config-dir DIR</b></dt> 
<dd>Search for configuration files clamd.conf and freshclam.conf in DIR.</dd> 
<dt><b>-n, --non-default</b></dt> 
<dd>Only print non-default settings.</dd> 
<dt><b>-g CONFIG_NAME, --generate-config=CONFIG_NAME</b></dt> 
<dd>Generate example configuration file.</dd>
</dl> <h2>CREDITS</h2>
<p>The idea of this tool is based on Postfix's postconf. clamconf was created under pressure from Tomasz Papszun ;-)</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5)</p>
