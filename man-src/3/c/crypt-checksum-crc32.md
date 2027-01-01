---
title: "Crypt::Checksum::CRC32(3)"
name: "crypt-checksum-crc32"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-checksum-crc32/"
description: "Crypt::Checksum::CRC32 – Compute CRC32 checksum"
---

<p>Crypt::Checksum::CRC32 – Compute CRC32 checksum</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Checksum::CRC32 ':all';
   # calculate CRC32 checksum from string/buffer
   my $data = 'data string';
   my $checksum_raw  = crc32_data($data);
   my $checksum_hex  = crc32_data_hex($data);
   my $checksum_int  = crc32_data_int($data);
   # or from file
   my $checksum_file_raw  = crc32_file('filename.dat');
   my $checksum_file_hex  = crc32_file_hex('filename.dat');
   my $checksum_file_int  = crc32_file_int('filename.dat');
   # or from filehandle
   my $filehandle = ...; # existing binary-mode filehandle
   my $checksum_fh_raw  = crc32_file($filehandle);
   my $checksum_fh_hex  = crc32_file_hex($filehandle);
   my $checksum_fh_int  = crc32_file_int($filehandle);
   ### OO interface:
   use Crypt::Checksum::CRC32;
   my $d = Crypt::Checksum::CRC32-&gt;new;
   $d-&gt;add('any data');
   $d-&gt;add('another data');
   my $checksum_raw = $d-&gt;digest;     # raw 4 bytes
   my $checksum_hex = $d-&gt;hexdigest;  # hexadecimal form
   my $checksum_int = $d-&gt;intdigest;  # 32-bit unsigned integer
   # or checksum a file instead
   my $checksum_file_raw = Crypt::Checksum::CRC32-&gt;new-&gt;addfile('filename.dat')-&gt;digest;</code></pre><h2>DESCRIPTION</h2>
<p>Computes CRC-32 checksums using the ISO 3309 / ITU-T V.42 polynomial (0xEDB88320, also known as CRC-32/ISO-HDLC). This is the same variant used by Ethernet (IEEE 802.3), PKZIP, gzip, and PNG.</p>
<p><i>Updated: v0.057</i></p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre> use Crypt::Checksum::CRC32 qw(crc32_data crc32_data_hex crc32_data_int crc32_file crc32_file_hex crc32_file_int);
</pre>
<p>Or all of them at once:</p>

<pre> use Crypt::Checksum::CRC32 ':all';
</pre> <h2>FUNCTIONS</h2> <h3>crc32_data</h3>
<p>Returns the checksum as raw octets.</p>

<pre> my $checksum_raw = crc32_data('data string');
 #or
 my $checksum_raw = crc32_data('any data', 'more data', 'even more data');
</pre> <h3>crc32_data_hex</h3>
<p>Returns checksum as a hexadecimal string.</p>

<pre> my $checksum_hex = crc32_data_hex('data string');
 #or
 my $checksum_hex = crc32_data_hex('any data', 'more data', 'even more data');
</pre> <h3>crc32_data_int</h3>
<p>Returns checksum as unsigned 32-bit integer.</p>

<pre> my $checksum_int = crc32_data_int('data string');
 #or
 my $checksum_int = crc32_data_int('any data', 'more data', 'even more data');
</pre>
<p>Each &quot;crc32_data*&quot; function converts its data arguments to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p> <h3>crc32_file</h3>
<p>Returns the checksum as raw octets.</p>

<pre> my $checksum_raw = crc32_file('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $checksum_raw = crc32_file($filehandle);
</pre> <h3>crc32_file_hex</h3>
<p>Returns checksum as a hexadecimal string.</p>

<pre> my $checksum_hex = crc32_file_hex('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $checksum_hex = crc32_file_hex($filehandle);
</pre> <h3>crc32_file_int</h3>
<p>Returns checksum as unsigned 32-bit integer.</p>

<pre> my $checksum_int = crc32_file_int('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $checksum_int = crc32_file_int($filehandle);
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing checksum object created via &quot;new&quot;.</p> <h3>new</h3>
<p>Constructor, returns a reference to the checksum object.</p>

<pre> my $d = Crypt::Checksum::CRC32-&gt;new;
</pre> <h3>clone</h3>
<p>Creates a copy of the checksum object state and returns a reference to the copy.</p>

<pre> $d-&gt;clone();
</pre> <h3>reset</h3>
<p>Reinitialize the checksum object state and returns a reference to the checksum object.</p>

<pre> $d-&gt;reset();
</pre> <h3>add</h3>
<p>All arguments are appended to the message we calculate checksum for. The return value is the checksum object itself.</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('any data', 'more data', 'even more data');
</pre> <h3>addfile</h3>
<p>The content of the file (or filehandle) is appended to the message we calculate checksum for. The return value is the checksum object itself.</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>digest</h3>
<p>Returns the binary checksum (raw bytes). This method does not alter the object state, so you can call it repeatedly and continue with add() or addfile() afterwards.</p>

<pre> my $result_raw = $d-&gt;digest();
</pre> <h3>hexdigest</h3>
<p>Returns the checksum encoded as a hexadecimal string. Like digest(), this method does not alter the object state.</p>

<pre> my $result_hex = $d-&gt;hexdigest();
</pre> <h3>intdigest</h3>
<p>Returns the checksum encoded as unsigned 32-bit integer. Like digest(), this method does not alter the object state.</p>

<pre> my $result_int = $d-&gt;intdigest();
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX</li> <li>&lt;https://en.wikipedia.org/wiki/Cyclic_redundancy_check&gt;</li>
</ul>
