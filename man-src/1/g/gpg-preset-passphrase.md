---

title: "gpg-preset-passphrase(1)"
name: "gpg-preset-passphrase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-preset-passphrase/"
description: "gpg-preset-passphrase – Put a passphrase into gpg-agent's cache"
---

<p><b>gpg-preset-passphrase</b> - Put a passphrase into gpg-agent's cache</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-preset-passphrase [options] [command]
    cache-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpg-preset-passphrase</b> is a utility to seed the internal cache of a running <b>gpg-agent</b> with passphrases. It is mainly useful for unattended machines, where the usual <b>pinentry</b> tool may not be used and the passphrases for the to be used keys are given at machine startup.</p>
<p>This program works with GnuPG 2 and later. GnuPG 1.x is not supported.</p>
<p>Passphrases set with this utility don't expire unless the <b>--forget</b> option is used to explicitly clear them from the cache — or <b>gpg-agent</b> is either restarted or reloaded (by sending a SIGHUP to it). Note that the maximum cache time as set with <b>--max-cache-ttl</b> is still honored. It is necessary to allow this passphrase presetting by starting <b>gpg-agent</b> with the <b>--allow-preset-passphrase</b>.</p>

<p><b>gpg-preset-passphrase</b> is invoked this way:</p>
 <pre>gpg-preset-passphrase [options] [command] <i>cacheid</i></pre> <p><i>cacheid</i> is either a 40 character keygrip of hexadecimal characters identifying the key for which the passphrase should be set or cleared. The keygrip is listed along with the key when running the command: <b>gpgsm --with-keygrip --list-secret-keys</b>. Alternatively an arbitrary string may be used to identify a passphrase; it is suggested that such a string is prefixed with the name of the application (e.g <b>foo:12346</b>). Scripts should always use the option <b>--with-colons</b>, which provides the keygrip in a &quot;grp&quot; line (cf. ‘<i>doc/DETAILS</i>’)/</p>

<p>One of the following command options must be given:</p>

<dl> 
<dt><b>--preset</b></dt> 
<dd>Preset a passphrase. This is what you usually will use. <b>gpg-preset-passphrase</b> will then read the passphrase from <b>stdin</b>.  </dd> 
<dt><b>--forget</b></dt> 
<dd>Flush the passphrase for the given cache ID from the cache.  </dd>
</dl>

<p>The following additional options may be used:</p>

<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Output additional information while running.  </dd> 
<dt><b>-P <i>string</i></b></dt> 
 
<dt><b>--passphrase <i>string</i></b></dt> 
<dd>Instead of reading the passphrase from <b>stdin</b>, use the supplied <i>string</i> as passphrase. Note that this makes the passphrase visible for other users.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-gpgsm/">gpgsm</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1), <b><a href="/docs/linux/man/1-scdaemon/">scdaemon</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
