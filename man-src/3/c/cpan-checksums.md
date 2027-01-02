---
title: "CPAN::Checksums(3)"
name: "cpan-checksums"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-checksums/"
description: "CPAN::Checksums – Write a \"CHECKSUMS\" file for a directory as on CPAN"
---

<p>CPAN::Checksums – Write a &quot;CHECKSUMS&quot; file for a directory as on CPAN</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Checksums qw(updatedir);
  my $success = updatedir($directory, $root);</code></pre><h2>INCOMPATIBILITY ALERT</h2>
<p>Since version 1.0 the generation of the attribute &quot;shortname&quot; is turned off by default. It was too slow and was not used as far as I know, and above all, it could fail on large directories. The shortname feature can still be turned on by setting the global variable $TRY_SHORTNAME to a true value.</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>$success = updatedir($dir[, $root])</dt> 
<dd>$dir is a directory. <b>Updatedir()</b> writes a &quot;CHECKSUMS&quot; file into that directory, unless a previously written &quot;CHECKSUMS&quot; file is there that is still valid. Returns 2 if a new &quot;CHECKSUMS&quot; file has been written, 1 if a valid &quot;CHECKSUMS&quot; file is already there, otherwise dies. <p>If $root is given, the hash entry with the key &quot;cpan_path&quot; is relative to this root directory.</p> <p>Note: since version 2.0 updatedir on empty directories behaves just the same. In older versions it silently did nothing.</p> </dd>
</dl> <h3>Global Variables in package CPAN::Checksums</h3>
<dl> 
<dt>$IGNORE_MATCH</dt> 
<dd>If the global variable $IGNORE_MATCH is set, then all files matching this expression will be completely ignored and will not be included in the CPAN &quot;CHECKSUMS&quot; files. Per default this variable is set to  <pre>    qr{(?i-xsm:readme$)}
    </pre> </dd> 
<dt>$CAUTION</dt> 
<dd>Setting the global variable $CAUTION causes <b>updatedir()</b> to report changes of files in the attributes &quot;size&quot;, &quot;mtime&quot;, &quot;md5&quot;, or &quot;md5-ungz&quot; to STDERR.</dd> 
<dt>$TRY_SHORTNAME</dt> 
<dd>By setting the global variable $TRY_SHORTNAME to a true value, you can tell <b>updatedir()</b> to include an attribute &quot;shortname&quot; in the resulting hash that is 8.3-compatible. Please note, that <b>updatedir()</b> in this case may be slow and may even fail on large directories, because it will always only try 1000 iterations to find a name that is not yet taken and then give up.</dd> 
<dt>$SIGNING_KEY</dt> 
<dd>Setting the global variable $SIGNING_KEY makes the generated &quot;CHECKSUMS&quot; file to be clear-signed by the command specified in $SIGNING_PROGRAM (defaults to &quot;gpg --clearsign --default-key &quot;), passing the signing key as an extra argument. The resulting &quot;CHECKSUMS&quot; file should look like:  <pre>    0&amp;&amp;&lt;&lt;''; # this PGP-signed message is also valid perl
    -----BEGIN PGP SIGNED MESSAGE-----
    Hash: SHA1
    # CHECKSUMS file written on ... by CPAN::Checksums (v...)
    $cksum = {
        ...
    };
    __END__
    -----BEGIN PGP SIGNATURE-----
    ...
    -----END PGP SIGNATURE-----
    </pre> <p>note that the actual data remains intact, but two extra lines are added to make it legal for both OpenPGP and perl syntax.</p> </dd> 
<dt>$MIN_MTIME_CHECKSUMS</dt> 
<dd>If the global variable $MIN_MTIME_CHECKSUMS is set, then updatedir will renew signatures on checksum files that have an older mtime than the given value.</dd>
</dl> <h2>PREREQUISITES</h2>
<p>DirHandle, IO::File, Digest::MD5, Digest::SHA, Compress::Bzip2, Compress::Zlib, File::Spec, Data::Dumper, Data::Compare, File::Temp</p> <h2>BUGS</h2>
<p>If updatedir is interrupted, it may leave a temporary file lying around. These files have the File::Temp template &quot;CHECKSUMS.XXXX&quot; and should be harvested by a cronjob.</p> <h2>AUTHOR</h2>
<p>Andreas Koenig, andreas.koenig@anima.de; GnuPG support by Autrijus Tang</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2002-2008 Andreas Koenig, Audrey Tang, Steve Peters.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
