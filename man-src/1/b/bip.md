---

title: "bip(1)"
name: "bip"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bip/"
description: "bip – BIP IRC Proxy"
---

<p>bip – BIP IRC Proxy</p>
 <h2>SYNOPSIS</h2>
<pre><code>bip [ -n ] [ -f config_file ] [ -s bipdir ] [ -h ]</code></pre><h2>DESCRIPTION</h2>
<p>BIP is an IRC Proxy</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Don't daemonize. Log into stderr.  </dd> 
<dt><b>-f</b> config_file</dt> 
<dd>Use config_file as the configuration file. If no config file is given, bip will try to open ~/.bip/bip.conf.  </dd> 
<dt><b>-s</b> bipdir</dt> 
<dd>Set bip home directory to bipdir instead of $HOME/.bip. <b>bipdir</b> is the default parent directory for client certificate, configuration, logs, pid, oidentd.  </dd> 
<dt><b>-h</b></dt> 
<dd>Help.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>bip.conf</p>
 <h2>AUTHOR</h2>
<p>Arnaud 'nohar' Cornet Loïc 'Kyoshiro' Gomez</p>
<p>Thanks to jj, YS and lafouine, for hanging around while we were coding.</p>
<p>Crypto shamelessly taken from Christophe 'sexy' Devine.</p>
