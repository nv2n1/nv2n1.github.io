---
title: "parcimonie(1)"
name: "parcimonie"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parcimonie/"
description: "parcimonie – privacy-friendly helper to refresh a GnuPG keyring"
---

<p>parcimonie – privacy-friendly helper to refresh a GnuPG keyring</p> <h2>VERSION</h2>
<p>Version 0.12.0</p> <h2>SYNOPSIS</h2>
<pre><code>parcimonie [options]</code></pre><h2>DESCRIPTION</h2>
<p>parcimonie is a daemon that slowly refreshes a GnuPG public keyring from a keyserver.</p>
<p>Its refreshes one key at a time; between every key update, parcimonie sleeps a random amount of time, long enough for the previously used Tor circuit to expire.</p>
<p>This process is meant to make it hard for an attacker to correlate the multiple performed key update operations.</p>
<p>See the design.md document to learn more about the threat and risk models parcimonie attempts to help coping with.</p> <h2>USAGE</h2>
<p>1. Configure GnuPG to be able to use a keyserver with Tor.</p>
<p>If you already have configured a keyserver and you run Tor 0.3.0.3-alpha-1 or newer from Debian, then parcimonie will probably work fine and you can skip this step. Otherwise, you will probably need to replace your keyserver with the one documented below, or to enable IPv6 traffic in your Tor client (by enabling the IPv6Traffic flag for your SocksPort).</p>
<p>Add to ~/.gnupg/dirmngr.conf something like:</p>

<pre>        keyserver hkp://jirk5u4osbsr34t5.onion
</pre>
<p>2. Run &quot;parcimonie --verbose&quot;.</p>
<p>3. Check the output for misconfiguration or bugs.</p>
<p>4. Once happy, start the daemon without the --verbose option. <br/> Note: the Debian package automatically starts the daemon with your X session.</p> <h2>OPTIONS</h2>
<p>The following command lists available options:</p>

<pre>    parcimonie --help
</pre> <h3>Tor configuration vs. --minimum-lapse-time</h3>
<p>In case you set the Tor MaxCircuitDirtiness setting yourself, you probably want to pass parcimonie a matching --minimum-lapse-time option so that subsequent key fetches use different Tor circuits.</p>
<p>Just make sure this remains true:</p>

<pre>        minimum-lapse-time &gt;= Tor MaxCircuitDirtiness
</pre> <h3>hkpms://</h3>
<p>We recommend using hkpms; see http://web.monkeysphere.info/ for details. When a hkpms:// keyserver is being used, one needs to do two additional steps since gpgkeys_hkpms does not work in the torsocks wrapped environment parcimonie uses by default to run gpg.</p>
<p><i>Torify gpgkeys_hkpms</i></p>
<p>Just add the following line to gpg.conf:</p>

<pre>    keyserver-options http-proxy=socks://127.0.0.1:9050
</pre>
<p><i>Hey, parcimonie, gpg is already torified</i></p>
<p>Pass the --gnupg-already-torified switch to the parcimonie daemon command-line. parcimonie will then rely on the keyserver-options previously added to gpg.conf, and won't attempt to torify gpg connections itself.</p> <h2>AUTHOR</h2>
<p>intrigeri &lt;intrigeri@boum.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 intrigeri &lt;intrigeri@boum.org&gt;</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &lt;https://salsa.debian.org/intrigeri/parcimonie/-/issues&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for parcimonie with the man command.</p>

<pre>    man parcimonie
</pre>
<p>You can also look for information at:</p>
<dl> 
<dt>•</dt> 
<dd>parcimonie's homepage <p>&lt;https://salsa.debian.org/intrigeri/parcimonie&gt;</p> </dd>
</dl>
