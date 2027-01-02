---
title: "pius-keyring-mgr(1)"
name: "pius-keyring-mgr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pius-keyring-mgr/"
description: "pius-keyring-mgr – PIUS (PGP Individual UID Signer) Keyring Manager"
---

<p>pius-keyring-mgr – PIUS (PGP Individual UID Signer) Keyring Manager</p> <h2>SYNOPSIS</h2>
<pre><code>pius-keyring-mgr &lt;mode&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pius-keyring-mgr</b> has several modes to manage keyrings. It was designed for signing parties, but can be used for any PGP keyring. The <i>mode</i> must be the first argument, with options as explained below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>-g</b> <i>PATH</i>, <b>--gpg-path=</b><i>PATH</i></dt> 
<dd>Path to gpg binary. [default: <i>/usr/bin/gpg2</i>]</dd> 
<dt><b>-r</b> <i>KEYRING</i>, <b>--keyring=</b><i>KEYRING</i></dt> 
<dd>Use this keyring.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print summaries.</dd>
</dl> <h2>MODES</h2>
<p>The <b>build</b> mode is used most of the time. It can parse a CSV file, automatically look for keys, and email anyone whose key was not be found. This mode can also import keys from an mbox file. The options are:</p>
<dl> 
<dt><b>-b</b> <i>MBOX-FILE</i>, <b>--mbox-file=</b><i>MBOX-FILE</i></dt> 
<dd>Parse <i>MBOX-FILE</i> and examine each message for PGP fingerprints or ascii-armored keys. Decodes messages as necessary.</dd> 
<dt><b>-c</b> <i>CSV-FILE</i>, <b>--csv-file=</b><i>CSV-FILE</i></dt> 
<dd>Parse <i>MBOX-FILE</i> and import keys. You will almost certainly also want -D, -E, -F and -N.</dd> 
<dt><b>-D</b> <i>DELIMITER</i>, <b>--delimiter=</b><i>DELIMITER</i></dt> 
<dd>Field delimiter to use when parsing CSV. Only meaningful with -c. [default: ',']</dd> 
<dt><b>-E</b> <i>EMAIL-COLUMN</i>, <b>--email-field=</b><i>EMAIL-COLUMN</i></dt> 
<dd>Column number with the email address in the CSV file. Only meaningful with -c. [default: 3]</dd> 
<dt><b>-F</b> <i>FINGERPRINT-COLUMN</i>, <b>--fp-field=</b><i>FINGERPRINT-COLUMN</i></dt> 
<dd>Column number with the GPG fingerprint in the CSV file. Only meaningful with -c. [default: 4]</dd> 
<dt><b>-m</b> <i>FROM-EMAIL</i>, <b>--mail=</b><i>FROM-EMAIL</i></dt> 
<dd>Email people whose keys were not located, using <i>FROM-EMAIL</i> as sender.</dd> 
<dt><b>-M</b> <i>FILE</i>, <b>--mail-text=</b><i>FILE</i></dt> 
<dd>Use the text in FILE as the body of email when sending emails instead of the default text. To see the default text use --print-default-email. Requires -m.</dd> 
<dt><b>-N</b> <i>NAME-COLUMN</i>, <b>--name-field=</b><i>NAME-COLUMN</i></dt> 
<dd>Column number with the name in the CSV file. Only meaningful with -c. [default: 2]</dd> 
<dt><b>-n</b> <i>TO-EMAIL</i>, <b>--override-email=</b><i>TO-EMAIL</i></dt> 
<dd>Rather than send to the user, send to this address. Mostly useful for debugging.</dd> 
<dt><b>-p</b> <i>PARTY-NAME</i>, <b>--party=</b><i>PARTY-NAME</i></dt> 
<dd>The name of the party. Will be printed in the email sent out. Only useful with -m.</dd> 
<dt><b>-s</b> <i>KEY-SERVER</i>, <b>--keyservers=</b><i>KEY-SERVER</i></dt> 
<dd>Try this keyserver. Specify once for each server (-s foo -s bar). [default: pool.sks-keyservers.net, pgp.mit.edu, keys.gnupg.net]</dd> 
<dt><b>-t</b> <i>TEMP-DIR</i>, <b>--tmp-dir=</b><i>TEMP-DIR</i></dt> 
<dd>Directory to put temporary stuff in. [default: <i>/tmp/pius_keyring_mgr_tmp</i>]</dd> 
<dt><b>-T</b>, <b>--print-default-email</b></dt> 
<dd>Print the default email.</dd> 
<dt><b>--ignore-emails=</b><i>IGNORE-EMAILS</i></dt> 
<dd>Comma-separated list of emails to ignore (no spaces).</dd> 
<dt><b>--ignore-fingerprints=</b><i>IGNORE-FINGERPRINTS</i></dt> 
<dd>Comma-separated list of PGP fingerprints to ignore (no spaces).</dd>
</dl>
<p>The <b>prune</b> mode opens a keyring and, for each key, asks to remove it. Useful after a party to trim a keyring of people who didn't show, and before distributing the keyring to those who went. There are no options.</p>
<p>The <b>raw</b> mode passes options directly to gpg. Useful when adding keys by hand. Your options are added to those those necessary to work on the party keyring safely. (It does not load your personal keyring.) Your options must be passed after '--' to prevent pius-keyring-manager from interpreting them as its own.</p> <h2>EXAMPLES</h2>
<p>Scan a CSV file and an MBOX for emails and write to anyone whose key was not found, using you@company.com as sender:</p>

<pre>/usr/bin/pius-keyring-mgr build --csv-file /tmp/report --mbox-file
/tmp/mbox --mail you@company.com</pre>
<p>Download a key and add it to the party keyring:</p>

<pre>pius-keyring-mgr raw -r path/to/keyring.gpg -- --recv-key &lt;keyid&gt;</pre> <h2>AUTHOR</h2>
<p>PIUS was written by Phil Dibowitz &lt;phil@ipom.com&gt;</p>
<p>This manual page was written by Felix Lechner &lt;felix.lechner@gmail.com&gt; for the Debian project, but may be used by others.</p>
