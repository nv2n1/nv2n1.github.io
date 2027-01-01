---
title: "gpg-key2ps(1)"
name: "gpg-key2ps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-key2ps/"
description: "gpg-key2ps – generates a PS file from a GnuPG keyring"
---

<p>gpg-key2ps – generates a PS file from a GnuPG keyring</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-key2ps [-r revoked-style] [-p papersize] [-1] [-s] keyid-or-name [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>gpg-key2ps generates a PostScript file with your OpenPGP key fingerprint (repeated as often as it fits) useful for keysigning parties. The only argument is the same as you would pass to GPG's list-keys command, either a key-id or a (partial) name. The PS data is written to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <b>--paper-size</b> <i>paper-size</i></dt> 
<dd>Select the output paper size. Default is to look into /etc/papersize or A4 if libpaper isn't installed.</dd> 
<dt><b>-s</b> <b>--show-subkeys</b></dt> 
<dd>Enable subkey information to be printed on the slips. Subkey information is normally not relevant to the key signing process.</dd> 
<dt><b>-r</b> <b>--revoked-style</b> <i>revoked-style</i></dt> 
<dd>Select how to mark revoked UIDs and subkeys. Five styles are available: <br/> <b>hide</b> don't show at all (default), <br/> <b>show</b> show normally, <br/> <b>grey</b> display in 50% grey, <br/> <b>note</b> add &quot;[revoked]&quot;, and <br/> <b>strike</b> strike through.</dd> 
<dt><b>-1</b></dt> 
<dd>Print only one column of paper slips instead of the default two. Useful for keys with long UIDs that otherwise won't fit.</dd> 
<dt><i>keyid</i></dt> 
<dd>Keyids to print. Multiple can be separated by spaces.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Print usage and exit.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>The default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>The gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>The default working directory for gpg. Default: &quot;$HOME/.gnupg&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</dt> 
<dd>GNU Privacy Guard.</dd> 
<dt><b>gpg-key2latex</b>(1)</dt> 
<dd>Like <b>gpg-key2ps</b>, but produces LaTeX output instead.</dd> 
<dt>https://www.debian.org/events/materials/business-cards/</dt> 
<dd><b>gpg-key2ps</b> prints plain fingerprint slips. If you are looking for something more stylish, look at these latex templates for business cards that also include fingerprints.</dd>
</dl> <h2>AUTHORS AND COPYRIGHT</h2>
<dl> 
<dt>(c) 2001-2005 Simon Richter &lt;sjr@debian.org&gt;</dt> 
 
<dt>(c) 2005-2008 Thijs Kinkhorst &lt;thijs@kinkhorst.com&gt;</dt> 
 
<dt>(c) 2005-2008 Christoph Berg &lt;cb@df7cb.de&gt;</dt> 

</dl>
