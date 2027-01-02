---
title: "klutshnik.cfg(5)"
name: "klutshnik-cfg"
section: "5"
letter: "k"
url: "/docs/linux/man/5-klutshnik-cfg/"
description: "klutshnik.cfg – configuration for for klutshnik client klutshnik"
---

<p>klutshnik.cfg – configuration for for klutshnik client klutshnik</p> <h2>DESCRIPTION</h2>
<p>This man page describes the format and various ways of configuring the klutshnik CLI client.</p>
<p>The client looks for the configuration in the following files and order:</p>
<dl> 
<dt>•</dt> 
<dd>/etc/klutshnik/config</dd> 
<dt>•</dt> 
<dd>~/.config/klutshnik/config</dd> 
<dt>•</dt> 
<dd>~/.klutshnikrc</dd> 
<dt>•</dt> 
<dd>./klutshnik.cfg</dd>
</dl>
<p>The configuration file format is TOML, see https://toml.io/ .</p> <h3>[Client] SECTION</h3>
<p>This section configures the general options of the client.</p> <h3>ID_SALT</h3>
<p>This value is used as an input to generating keyids for your records. You must set/change this value, it ensures that your record ids are unique. You must also make sure to not lose this value, if you do, you lose access to your records. Has no default, must be set.</p> <h3>THRESHOLD</h3>
<p>This value sets the threshold for your server configuration. This value is tightly dependent on the number of servers you have configured in the [servers] section.</p>
<p>In order to be able to rotate your DEK keys you need to have at least (t-1)*2 + 1 servers configured in your [servers] section. That means for the smallest threshold setup, this value is 2 and you need three servers configured in the [servers] section. The upper limit of this value 63, but it is highly optimistic to run such large setups reliably.</p> <h3>TS_EPSILON</h3>
<p>The time in seconds a distributed keygen (DKG) protocol message is considered fresh. anything older than this is considered invalid and aborts a DKG. Higher values help with laggy links, lower values can be fine if you have high-speed connections to all servers. Default: 1200s</p> <h3>CLIENTKEY_PATH</h3>
<p>This variable is a path pointing at a file containing a secret master key of the client. If this value is not set, it is expected on standard input for all operations that require this key.</p>
<p>Leaving this value commented out allows to pipe in the private key from password managers, or other more secure storage than the filesystem.</p>
<p>If this path is set, but the file does not exist klutshnik init will initialize this file.</p> <h3>LTSIGPUB</h3>
<p>This variable must be set to the public long-term signing key of the client, this public key must be base64 encoded and this encoded value prefixed by the string &quot;KLTPK-&quot;. The operation klutshnik init initialized this value.</p> <h3>DEBUG</h3>
<p>This is a boolean variable which enables a lot of low-level debug information.</p> <h3>VERBOSE</h3>
<p>This is a boolean variable which makes the client more verbose.</p> <h3>KEYSTORE</h3>
<p>This variable holds a path where the public key, their shares and threshold setup information for each of your keys is stored.</p> <h3>[servers] SECTION</h3>
<p>This section contains the list of servers for the client. The number of items in this list needs one more entry than the value of threshold, but in order to benefit from key updates, the number of servers must be (t-1)*2 +1, where t is the threshold value configured in the [client] section.</p>
<p>Servers are in their own sections, with the following pattern: [servers.&lt;name&gt;] Where name should be unique among all servers, simple labels like kms1, kms2, etc. are totally fine.</p> <h3>ADDRESS</h3>
<p>This can be either an IPv4 or IPv6 address to listen on.</p> <h3>PORT</h3>
<p>The port the server listens on.</p> <h3>SSL_CERT</h3>
<p>This variable is a path pointing at a file containing a TLS certificate. This is only needed for TLS certificates that are self-signed or otherwise not in signed by CAs in your CA store.</p> <h3>LTSIGKEY</h3>
<p>This variable is a path pointing at a file containing a public long-term signing key of the server. You need to get this from the operators of the klutshnik server.</p> <h3>NOISEKEY</h3>
<p>This variable is a path pointing at a file containing a public long-term Noise key of the server. You need to get this from the operators of the klutshnik server.</p> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd>/etc/klutshnik/config</dd> 
<dt>•</dt> 
<dd>~/.config/klutshnik/config</dd> 
<dt>•</dt> 
<dd>~/.klutshnikrc</dd> 
<dt>•</dt> 
<dd>./klutshnik.cfg</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>You <b>SHOULD</b> back up your configuration file, most importantly the value of id_salt<b> and your ltsigkey.</b></p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/klutshnik/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html (https://gnu.org/licenses/gpl.html). This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>https://klutshnik.info<b></b></p>
<p>klutshnik(1)<b></b></p>
