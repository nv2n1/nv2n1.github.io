---
title: "Net::SFTP::Foreign::Attributes(3)"
name: "net-sftp-foreign-attributes"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign-attributes/"
description: "Net::SFTP::Foreign::Attributes – File/directory attribute container"
---

<p>Net::SFTP::Foreign::Attributes – File/directory attribute container</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SFTP::Foreign;
    my $a1 = Net::SFTP::Foreign::Attributes-&gt;new();
    $a1-&gt;set_size($size);
    $a1-&gt;set_ugid($uid, $gid);
    my $a2 = $sftp-&gt;stat($file)
        or die "remote stat command failed: ".$sftp-&gt;status;
    my $size = $a2-&gt;size;
    my $mtime = $a2-&gt;mtime;</code></pre><h2>DESCRIPTION</h2>
<p><i>Net::SFTP::Foreign::Attributes</i> encapsulates file/directory attributes for <i>Net::SFTP::Foreign</i>. It also provides serialization and deserialization methods to encode/decode attributes into <i>Net::SFTP::Foreign::Buffer</i> objects.</p> <h2>USAGE</h2>
<dl> 
<dt>Net::SFTP::Foreign::Attributes-&gt;<b>new()</b></dt> 
<dd>Returns a new &quot;Net::SFTP::Foreign::Attributes&quot; object.</dd> 
<dt>Net::SFTP::Foreign::Attributes-&gt;new_from_buffer($buffer)</dt> 
<dd>Creates a new attributes object and populates it with information read from $buffer.</dd> 
<dt>$attrs-&gt;as_buffer</dt> 
<dd>Serializes the <i>Attributes</i> object <i></i><i>$attrs</i><i></i> into a buffer object.</dd> 
<dt>$attrs-&gt;flags</dt> 
<dd>returns the value of the flags field.</dd> 
<dt>$attrs-&gt;size</dt> 
<dd>returns the values of the size field or undef if it is not set.</dd> 
<dt>$attrs-&gt;uid</dt> 
<dd>returns the value of the uid field or undef if it is not set.</dd> 
<dt>$attrs-&gt;gid</dt> 
<dd>returns the value of the gid field or undef if it is not set.</dd> 
<dt>$attrs-&gt;perm</dt> 
<dd>returns the value of the permissions field or undef if it is not set. <p>See also &quot;stat&quot; in perlfunc for instructions on how to process the returned value with the Fcntl module.</p> <p>For instance, the following code checks if some attributes object corresponds to a directory:</p>  <pre>  use Fcntl qw(S_ISDIR);
  ...
  if (S_ISDIR($attr-&gt;perm)) {
    # it is a directory!
  }
    </pre> </dd> 
<dt>$attrs-&gt;atime</dt> 
<dd>returns the value of the atime field or undef if it is not set.</dd> 
<dt>$attrs-&gt;mtime</dt> 
<dd>returns the value of the mtime field or undef if it is not set.</dd> 
<dt>%extended = $attr-&gt;extended</dt> 
<dd>returns the vendor-dependent extended attributes</dd> 
<dt>$attrs-&gt;set_size($size)</dt> 
<dd>sets the value of the size field, or if $size is undef removes the field. The flags field is adjusted accordingly.</dd> 
<dt>$attrs-&gt;set_perm($perm)</dt> 
<dd>sets the value of the permissions field or removes it if the value is undefined. The flags field is also adjusted.</dd> 
<dt>$attr-&gt;set_ugid($uid, $gid)</dt> 
<dd>sets the values of the uid and gid fields, or removes them if they are undefined values. The flags field is adjusted. <p>This pair of fields can not be set separately because they share the same bit on the flags field and so both have to be set or not.</p> </dd> 
<dt>$attr-&gt;set_amtime($atime, $mtime)</dt> 
<dd>sets the values of the atime and mtime fields or remove them if they are undefined values. The flags field is also adjusted.</dd> 
<dt>$attr-&gt;set_extended(%extended)</dt> 
<dd>sets the vendor-dependent extended attributes</dd> 
<dt>$attr-&gt;append_extended(%more_extended)</dt> 
<dd>adds more pairs to the list of vendor-dependent extended attributes</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2008 Salvador Fandiño.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
