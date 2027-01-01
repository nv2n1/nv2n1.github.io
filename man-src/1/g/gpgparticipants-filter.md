---
title: "gpgparticipants-filter(1)"
name: "gpgparticipants-filter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgparticipants-filter/"
description: "gpgparticipants-filter – filters a list of key ids as input to gpgparticipants"
---

<p>gpgparticipants-filter – filters a list of key ids as input to gpgparticipants</p> <h2>SYNOPSIS</h2>
<pre><code>gpgparticipants-filter [-h] [-o FILE] [-b GPG_BIN] [-d GPG_HOME] [-a] [--version] FILTER [FILTER ...]</code></pre><h2>DESCRIPTION</h2>
<p>This tool filters a list of key ids from your gpg keyring as input to gpgparticipants. It sorts the alphabetically list by the first uid of each key. Per default it skips over revoked and expired keys. The output can be piped into gpgparticipants or stored in a file.</p>
 <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>FILTER</dt> 
<dd>input query, which will be passed to gpg  </dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit  </dd> 
<dt><b>-o</b> FILE, <b>--output</b> FILE</dt> 
<dd>specifies the file where the output should be written to (per default writes to stdout)  </dd> 
<dt><b>-b</b> GPG_BIN, <b>--gpg-binary</b> GPG_BIN</dt> 
<dd>custom path to gpg (default: &quot;gpg&quot;)  </dd> 
<dt><b>-d</b> GPG_HOME, <b>--homedir</b> GPG_HOME</dt> 
<dd>custom homedir for gpg (see <b>--homedir</b> of gpg)  </dd> 
<dt><b>-a</b>, <b>--all-keys</b></dt> 
<dd>show also revoked and expired keys  </dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gpgparticipants</b>(1),<b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
