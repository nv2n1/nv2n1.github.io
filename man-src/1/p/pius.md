---
title: "pius(1)"
name: "pius"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pius/"
description: "pius – PGP Individual UID Signer"
---

<p>pius – PGP Individual UID Signer</p> <h2>SYNOPSIS</h2>
<pre><code>pius [options] -s &lt;signer-keyid&gt; &lt;keyid&gt; [ &lt;keyid&gt; ... ]
pius [options] -A -r &lt;keyring-path&gt; -s &lt;signer-keyid&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pius</b> is a tool for individually signing all of the UIDs on a set of keys, and emailing an encrypted copy of each such signature to the email address associated with that UID.</p>
<p>As a result of this process, the recipient can choose which signatures to import. Also, signatures of inactive uids are not delivered. This tool greatly reduces time and error when signing keys.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-A</b>, <b>--all-keys</b></dt> 
<dd>Sign all keys on the keyring. Requires <b>-r</b>.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>-b</b> <i>PATH</i>, <b>--gpg-path=</b><i>PATH</i></dt> 
<dd>Path to gpg binary. [default: <i>/usr/bin/gpg2</i>]</dd> 
<dt><b>-e</b>, <b>--encrypt-outfiles</b></dt> 
<dd>Encrypt output files with respective keys.</dd> 
<dt><b>-H</b> <i>HOSTNAME</i>, <b>--mail-host=</b><i>HOSTNAME</i></dt> 
<dd>Hostname of SMTP server. [default: <i>localhost</i>]</dd> 
<dt><b>-I</b>, <b>--import</b></dt> 
<dd>Also import the unsigned keys from the keyring into the default keyring. Ignored if <b>-r</b> is not specified, or if it's the same as the default keyring.</dd> 
<dt><b>-m</b> <i>FROM-EMAIL</i>, <b>--mail=</b><i>FROM-EMAIL</i></dt> 
<dd>Email the encrypted, signed keys to the respective email addresses using <i>FROM-EMAIL</i> as the sender. See also <b>-H</b> and <b>-P</b>.</dd> 
<dt><b>-M</b> <i>FILE</i>, <b>--mail-text=</b><i>FILE</i></dt> 
<dd>Use the text in <i>FILE</i> as the body of email when sending out emails instead of the default text. To see the default text use <b>--print-default-email</b>. Requires <b>-m</b>.</dd> 
<dt><b>-N</b>, <b>--no-sort-keyring</b></dt> 
<dd>Do not sort the keyring by name.</dd> 
<dt><b>-n</b> <i>TO-EMAIL</i>, <b>--override-email=</b><i>TO-EMAIL</i></dt> 
<dd>Rather than send to the user, send to this address. Mostly useful for debugging.</dd> 
<dt><b>-o</b> <i>OUTPUT-DIR</i>, <b>--out-dir=</b><i>OUTPUT-DIR</i></dt> 
<dd>Directory to put signed keys in. [default: <i>/tmp/pius_out</i>]</dd> 
<dt><b>-O</b>, <b>--no-pgp-mime</b></dt> 
<dd>Do not use PGP/Mime when sending email.</dd> 
<dt><b>-P</b> <i>PORT</i>, <b>--mail-port=</b><i>PORT</i></dt> 
<dd><i>Port</i> of SMTP server. [default: 587]</dd> 
<dt><b>-r</b> <i>KEYRING</i>, <b>--keyring=</b><i>KEYRING</i></dt> 
<dd>The keyring to use. Be sure to specify full or relative path. Just a filename will cause GPG to assume relative to <i>~/.gnupg</i>. [default: <i>~/.gnupg/pubring.gpg</i>]</dd> 
<dt><b>-s</b> <i>SIGNER-KEYID</i>, <b>--signer=</b><i>SIGNER-KEYID</i></dt> 
<dd>The keyid to sign with (required).</dd> 
<dt><b>-f</b> <i>KEYID</i>, <b>--force-signer=</b><i>KEYID</i></dt> 
<dd>Force GnuPG to use this exact keyid to sign (do not guess subkey)</dd> 
<dt><b>-S</b>, <b>--no-mail-tls</b></dt> 
<dd>Do not use STARTTLS when talking to the SMTP server.</dd> 
<dt><b>-t</b> <i>TEMP-DIR</i>, <b>--tmp-dir=</b><i>TEMP-DIR</i></dt> 
<dd>Directory to put temporary stuff in. [default: <i>/tmp/pius_tmp</i>]</dd> 
<dt><b>-T</b>, <b>--print-default-email</b></dt> 
<dd>Print the default email.</dd> 
<dt><b>-u</b> <i>USER</i>, <b>--mail-user=</b><i>USER</i></dt> 
<dd>Authenticate to the SMTP server with username <i>USER</i>. You will be prompted for the password.</dd> 
<dt><b>-U</b> <i>POLICY-URL</i>, <b>--policy-url=</b><i>POLICY-URL</i></dt> 
<dd>Policy URL to include in each signature.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more verbose.</dd>
</dl> <h2>AUTHOR</h2>
<p>PIUS was written by Phil Dibowitz &lt;phil@ipom.com&gt;</p>
<p>This manual page was written by Luke Cycon &lt;lcycon@gmail.com&gt; and Felix Lechner &lt;felix.lechner@gmail.com&gt; for the Debian project, but may be used by others.</p>
