---
title: "cpan-upload(1)"
name: "cpan-upload"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpan-upload/"
description: "cpan-upload – upload a distribution to the CPAN"
---

<p>cpan-upload – upload a distribution to the CPAN</p> <h2>VERSION</h2>
<p>version 0.103019</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>USAGE</h2>
<pre>  usage: cpan-upload [options] file-to-upload-1 [ file-to-upload-2 ... ]
    -v --verbose       enable verbose logging
    -h --help          display this help message
    --dry-run          do not actually upload anything
    -u --user          your PAUSE username
    -p --password      the password to your PAUSE account
    -d --directory     a dir in your CPAN space in which to put the file
    --http-proxy       URL of the http proxy to use in uploading
    --ignore-errors    instead of aborting, continue to next file on error
    -c --config        config file to use; defaults to ~/.pause
    --md5              compute MD5 checksums of the files
    --retries          number of retries to perform on upload failure
    --retry-delay      number of seconds to wait between retries
</pre> <h2>CONFIGURATION</h2>
<p>If you have a &quot;.pause&quot; file in your home directory, it will be checked for a username and password. It should look like this:</p>

<pre>  user EXAMPLE
  password your-secret-password
</pre>
<p>You can GnuPG-encrypt this file if you wish, but you must install Config::Identity and configure your gpg-agent as Config::Identity currently doesn't prompt for a password at decryption time:</p>

<pre>    # Follow the prompts, setting your key as the &quot;recipient&quot;
    # Use ^D once you've finished typing out your authentication information
    gpg -ea &gt; $HOME/.pause
    # OR, encrypt a file you already created:
    gpg -ea $HOME/.pause &amp;&amp; mv $HOME/.pause{.asc,}
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>CPAN::Uploader</dt> 
 
<dt>Config::Identity</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
