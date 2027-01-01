---
title: "gpgparticipants(1)"
name: "gpgparticipants"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgparticipants/"
description: "gpgparticipants – generate paper list for keysigning party"
---

<p>gpgparticipants – generate paper list for keysigning party</p> <h2>SYNOPSIS</h2>
<pre><code>gpgparticipants [OPTIONS] {input|-} {output|-} datestring organizer title</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgparticipants</b> is targeted at organisers of a keysigning party that uses the Zimmermann-Sassaman key-signing protocol.</p>
<p>It creates a file with all the keys from a list of participators in your keysigning party. You give it a list with key ID's and some general variables, and it will generate a file you can publish. You publish this list; participants will download and print this file to take with them to the party.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i><i>HASHES</i>, <b>--algorithm=</b><i>HASHES</i></i></dt> 
<dd> <p>For each algorithm in <i>HASHES</i>, a comma-separated list of digest algorithms supported by <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), add a placeholder for the digest value (to be filled by the participants) to the output file. Default: SHA256,RIPEMD160.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>Set the default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>Set the gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>Set the default working directory for gpg. Default: &quot;~/.gnupg&quot;.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a KSP file with all keys present in the keyring:</p>
<p> <br/> gpg --with-colons --fingerprint | sed -n &quot;/^pub:/ {n; /^fpr:/p}&quot; | cut -sd: -f10 | \ <br/> gpgparticipants - ksp-file.txt &quot;20080222 1100&quot; &quot;My Name &lt;my.name@my.mail&gt;&quot; &quot;my party 08&quot;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1),<b>gpgsigs</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thijs Kinkhorst &lt;thijs@debian.org&gt;.</p>
