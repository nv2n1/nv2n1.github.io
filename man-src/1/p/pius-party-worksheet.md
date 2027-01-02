---
title: "pius-party-worksheet(1)"
name: "pius-party-worksheet"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pius-party-worksheet/"
description: "pius-party-worksheet – PIUS (PGP Individual UID Signer) Party Worksheet Generator"
---

<p>pius-party-worksheet – PIUS (PGP Individual UID Signer) Party Worksheet Generator</p> <h2>SYNOPSIS</h2>
<pre><code>pius-party-worksheet [options] &lt;keyring&gt; &gt; outfile.html</code></pre><h2>DESCRIPTION</h2>
<p><b>pius-party-worksheet</b> is a small utility to generate a worksheet for a key signing party. Attendees will find it easier and faster to verify keys and identities using this sheet. They can use it as a guide to sign keys after the party.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--extra-fields</b> [<i>FIELD</i>, ... ]</dt> 
<dd>Comma-separated list of extra columns. Useful if some participants plan to do something extra, such as S/MIME or CA Cert verification.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show program version number and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>PIUS was written by Phil Dibowitz &lt;phil@ipom.com&gt;</p>
<p>This manual page was written by Felix Lechner &lt;felix.lechner@gmail.com&gt; for the Debian project, but may be used by others.</p>
