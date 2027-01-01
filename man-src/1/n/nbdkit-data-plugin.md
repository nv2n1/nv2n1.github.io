---
title: "nbdkit-data-plugin(1)"
name: "nbdkit-data-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-data-plugin/"
description: "nbdkit-data-plugin – nbdkit plugin for serving data from the command line"
---

<p>nbdkit-data-plugin – nbdkit plugin for serving data from the command line</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit data [data=]'0 1 2 3 @0x1fe 0x55 0xaa'
             [size=SIZE] [allocator=sparse|malloc|zstd]
 nbdkit data base64='aGVsbG8gbmJka2l0IHVzZXI='
             [size=SIZE] [allocator=sparse|malloc|zstd]
 nbdkit data raw='binary_data'
             [size=SIZE] [allocator=sparse|malloc|zstd]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-data-plugin&quot; is a plugin for <b>nbdkit</b>(1) which serves a small amount of data specified directly on the command line. The plugin gets its name from the &quot;data:&quot; URI scheme used by web browsers. This is mainly useful for testing NBD clients.</p>
<p>You can serve data read-only using the <i>-r</i> flag, or read-write. Any writes are thrown away when nbdkit exits.</p>
<p>Most operating systems have command line size limits which are quite a lot smaller than any desirable disk image, so specifying a large, fully populated disk image on the command line would not be possible. However you can specify a small amount of data at the beginning of the image, possibly followed by zeroes (using the &quot;size&quot; parameter to pad the image to the full size), or use the &quot;data&quot; parameter creatively to make mostly sparse disk images.</p>
<p>The &quot;size&quot; parameter can specify any virtual size up to the maximum supported by nbdkit (2⁶³-1 bytes).</p> <h2>EXAMPLES</h2> <h3>Create small disks filled with test patterns</h3>
<pre> nbdkit data ' ( 0x55 0xAA )*2048 '
 nbdkit data ' ( &quot;Hello&quot; )*2000 ' size=8192
</pre>
<p>The first command creates a disk containing 4096 bytes filled with the repeating bytes 0x55 0xAA. The second command repeats &quot;HelloHelloHello...&quot;, truncating the disk to exactly 8192 bytes.</p>
<p>See also <b>nbdkit-pattern-plugin</b>(3).</p> <h3>Create a 1 MB disk with MBR-format partition table</h3>
<pre> nbdkit data '
   @0x1be    # MBR first partition entry
     0           # Partition status
     0 2 0       # CHS start
     0x83        # Partition type (Linux)
     0x20 0x20 0 # CHS last sector
     le32:1      # LBA first sector
     le32:0x7ff  # LBA number of sectors
   @0x1fe    # Boot signature
     0x55 0xaa
   ' size=1M
</pre>
<p>A more flexible way to create partitions is to use <b>nbdkit-partitioning-plugin</b>(1). To create a data string from an existing disk use the &quot;disk2data.pl&quot; script provided in the nbdkit sources (https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/data/disk2data.pl).</p> <h3>Create a disk image with sector-aligned data</h3>
<pre> nbdkit data ' &lt;file1 @^512 &lt;file2 @^512 &lt;file3 @^512 '
</pre>
<p>Local binary files <i>file1</i>, <i>file2</i> and <i>file3</i> are copied into the disk image. Regardless of the size of these files, they will all be aligned to 512-byte sector boundaries. Furthermore because of the final alignment operation (&quot;@^512&quot;) the total size of the disk will also be rounded to a whole number of sectors.</p> <h3>Create a disk with the same random data in each sector</h3>
<pre> nbdkit data ' &lt;/dev/urandom[:512]*16 '
</pre>
<p>The expression &quot;&lt;/dev/urandom[:512]&quot; reads 512 bytes (one sector) of randomness from the system. The same random data is repeated over 16 sectors.</p> <h3>Create a 1 MB disk with some nonsense data at the beginning</h3>
<pre> nbdkit data base64=MTIz size=1M
</pre>
<p>The above command serves the bytes &quot;0x31 0x32 0x33&quot; (which is the base64 decoding of &quot;MTIz&quot;), followed by 1M - 3 bytes of zeroes.</p> <h3>&quot;Hello, world&quot; using this plugin</h3>
<pre> $ nbdkit data raw='Hello, world!' --run 'nbdcopy &quot;$uri&quot; - | cat'
 Hello, world!
</pre>
<p>This works by creating a disk containing the string &quot;Hello, world!&quot;. <b>nbdcopy</b>(1) connects to the server using an NBD URI (&quot;$uri&quot;) and copies the disk to stdout (&quot;-&quot;). The extra <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) is needed because nbdcopy refuses to write raw disk data to a terminal.</p> <h2>PARAMETERS</h2>
<p>Exactly one of the &quot;data&quot;, &quot;base64&quot; or &quot;raw&quot; parameters must be supplied.</p>
<dl> 
<dt>[<b>data=</b>]DATA</dt> 
<dd>Specify the disk data using a simple compact format. See &quot;DATA FORMAT&quot; below. <p>&quot;data=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>base64=</b>BASE64</dt> 
<dd>The &quot;base64&quot; parameter can be used to supply binary data encoded in base64 on the command line. <p>This is only supported if nbdkit was compiled with GnuTLS ≥ 3.6.0. You can find out by checking if:</p>  <pre> $ nbdkit data --dump-plugin
    </pre> <p>contains:</p>  <pre> data_base64=yes
    </pre> </dd> 
<dt><b>raw=</b>BINARY</dt> 
<dd>The &quot;raw&quot; parameter can be used to supply raw binary data directly on the command line. <p>It is usually quite difficult to do this unless you are running nbdkit from another program (see <b>nbdkit-captive</b>(1)). One particular problem is that the data must not contain zero bytes (ie. &quot;\0&quot;) since those will be processed in C to mean the end of the string. In almost all cases it is better to use base64 encoding or the custom &quot;data&quot; format.</p> </dd> 
<dt><b>size=</b>SIZE</dt> 
<dd>The data is truncated or extended to the size specified. <p>This parameter is optional: If omitted the size is defined by the size of the &quot;data&quot;, &quot;raw&quot; or &quot;base64&quot; parameter.</p> </dd> 
<dt><b>allocator=sparse</b></dt> 
 
<dt><b>allocator=malloc</b>[,<b>mlock=true</b>]</dt> 
 
<dt><b>allocator=zstd</b></dt> 
<dd>(nbdkit ≥ 1.22) <p>Select the backend allocation strategy. See &quot;ALLOCATORS&quot; in <b>nbdkit-memory-plugin</b>(1). The default is sparse.</p> </dd>
</dl> <h2>DATA FORMAT</h2>
<p>The &quot;data&quot; parameter lets you specify small disk images in a simple, compact format. It is a string containing a list of bytes which are written into the disk image sequentially. You can move the virtual offset where bytes are written using @offset.</p>

<pre> nbdkit data '0 1 2 3 @0x1fe 0x55 0xaa'
</pre>
<p>creates:</p>

<pre>             total size 0x200 = 512 bytes (1 sector)
┌──────┬──────┬──────┬──────┬───────── ── ── ───┬──────┬──────┐
│   0  │   1  │   2  │   3  │  0     0  ...  0  │ 0x55 │ 0xaa │
└──────┴──────┴──────┴──────┴───────── ── ── ───┴──────┴──────┘
                                                  ↑
                                            offset 0x1fe
</pre>
<p>In this example the size is implied by the data. But you could also use the &quot;size&quot; parameter to either truncate or extend (with zeroes) the disk image. Another way to write the same disk would be this, where we align the offset to the end of the sector and move back 2 bytes to write the signature:</p>

<pre> nbdkit data '0 1 2 3 @^0x200 @-2 le16:0xaa55'
</pre>
<p>Fields in the string can be:</p>
<dl> 
<dt>BYTE</dt> 
<dd>Write a byte at the current offset and advance the offset by 1. The byte may be specified as either decimal, octal (prefixed by 0) or hexadecimal (prefixed by &quot;0x&quot;). To add repeated bytes use the &quot;*&quot; operator (eg. &quot;0xFF*16&quot;).</dd> 
<dt><b>le16:</b>WORD</dt> 
 
<dt><b>be16:</b>WORD</dt> 
 
<dt><b>le32:</b>WORD</dt> 
 
<dt><b>be32:</b>WORD</dt> 
 
<dt><b>le64:</b>WORD</dt> 
 
<dt><b>be64:</b>WORD</dt> 
<dd>(nbdkit ≥ 1.28) <p>Write a word expressed in little endian (le) or big endian (be) of length 16/32/64 bits and advance the offset by 2/4/8. The word may be specified in decimal, octal or hexadecimal. For example:</p>  <pre> nbdkit data ' be32:0x1 '
    </pre> <p>generates the 4 byte sequence &quot;0 0 0 1&quot;.</p> </dd> 
<dt><b>base64:</b>BASE64</dt> 
<dd>(nbdkit ≥ 1.46) <p>Decode the BASE64 string into bytes and write these into the image. The offset is advanced by the number of decoded bytes. The BASE64 string cannot contain any whitespace.</p> <p>This is only supported if nbdkit was compiled with GnuTLS ≥ 3.6.0. The output of &quot;nbdkit data --dump-plugin&quot; will contain &quot;data_base64=yes&quot;.</p> </dd> 
<dt><b>@</b>OFFSET</dt> 
<dd>Moves the current offset to &quot;OFFSET&quot;. The offset may be specified as either decimal, octal (prefixed by 0) or hexadecimal (prefixed by &quot;0x&quot;); when using decimal, it is also possible to supply a scaling suffix such as &quot;k&quot; or &quot;M&quot;. Offset @0 is the first byte of the disk.</dd> 
<dt><b>@+</b>N</dt> 
 
<dt><b>@-</b>N</dt> 
<dd>(nbdkit ≥ 1.22) <p>Add or subtract &quot;N&quot; from the current offset.</p> </dd> 
<dt><b>@^</b>ALIGNMENT</dt> 
<dd>(nbdkit ≥ 1.22) <p>If the current offset is not a multiple of &quot;ALIGNMENT&quot; then the offset is moved forward to the next multiple. The next byte written will be aligned to &quot;ALIGNMENT&quot;.</p> </dd> 
<dt><b>&lt;</b>FILE</dt> 
<dd>(nbdkit ≥ 1.8) <p>Read the contents of binary <i>FILE</i> into the disk image at the current offset. The offset is incremented by the size of the file. The filename can be a relative or absolute path, but cannot contain whitespace in the name.</p> </dd> 
<dt><b>&lt;(</b>SCRIPT<b>)</b></dt> 
<dd>(nbdkit ≥ 1.24, not Windows) <p>Substitute the output of the shell script or external program as a binary blob and advance the offset by the length in bytes of the output. You can use this to create more complex test patterns. For example this produces a 32K disk image with an incrementing test pattern in groups of 4 bytes:</p>  <pre> nbdkit data ' &lt;( i=0
                  while :; do
                      printf &quot;%04d&quot; $i; i=$((i+1))
                  done )[:32768] '
    </pre> <p>The script may contain &quot;(&quot; and &quot;)&quot; characters, but they must be in matching pairs. A script can produce a finite amount of output; or (as in the example) an infinite amount which must be truncated using the &quot;[:len]&quot; slice operator.</p> <p>Scripts must be idempotent, producing the same output each time they are run. This is because optimizations might change the order of evaluation or number of times the script is called and you could get different output in a future version of nbdkit.</p> <p>Note that the script is passed to <i>/bin/sh</i>. On some platforms like Debian this might not be a full-featured shell.</p> </dd> 
<dt><b>&quot;</b>STRING<b>&quot;</b></dt> 
<dd>(nbdkit ≥ 1.22) <p>Write a string into the image at the current offset and advance the offset by the length of the string. To include special characters in the string you can escape them in the same way as C strings (eg. a double quote character within the string should be written &quot;\&quot;&quot;). Be careful with shell quoting around the whole data parameter.</p> </dd> 
<dt><b>(</b> ... <b>)</b></dt> 
<dd>(nbdkit ≥ 1.24) <p>Group a set of expressions into a single expression.</p> <p>&quot;( ... )&quot; recursively creates a new data parser so any expression can appear inside, including nested &quot;( ... )&quot;. Note that offsets and alignments within the subpattern are relative to the start of the subpattern, not relative to the final disk image.</p> </dd> 
<dt>expression <b>*</b> N</dt> 
<dd>(nbdkit ≥ 1.24) <p>Repeat the expression &quot;N&quot; times. The offset is incremented by the length of the expression × N. For example to create a repeating pattern of 0x55, 0xAA for 512 (2×256) bytes do:</p>  <pre> nbdkit data '( 0x55 0xAA ) * 256'
    </pre> </dd> 
<dt>expression <b>[</b>N<b>:</b>M<b>]</b></dt> 
 
<dt>expression <b>[</b>start<b>:]</b></dt> 
 
<dt>expression <b>[:</b>len<b>]</b></dt> 
<dd>(nbdkit ≥ 1.24) <p>Take a slice of the expression. Slices are <b>[</b>start<b>:</b>end+1<b>]</b> where <i>start</i> and <i>end</i> are the first and last byte offsets of the expression desired. Either or both may be omitted.</p> <p><b>[</b>start<b>:]</b> means to take bytes from offset <i>start</i> to the end of the expression. <b>[:</b>len<b>]</b> means truncate the expression to <i>len</i> bytes.</p> </dd> 
<dt>expression <b>-&gt; \</b>NAME</dt> 
 
<dt><b>\</b>NAME</dt> 
<dd>(nbdkit ≥ 1.24) <p>Assign an expression to a name which can be used later. Names can be used in the current scope (or any scopes nested within the current scope), but disappear at the end of the current scope. Names start with a backslash character followed by one or more alphanumeric, dash and underscore. For example this makes two identical sectors both containing a boot signature at the end:</p>  <pre> nbdkit data ' ( 0x55 0xAA ) -&gt; \boot-signature
               ( @0x1fe \boot-signature ) -&gt; \sector
               \sector \sector '
    </pre> </dd> 
<dt><b>$</b>VAR</dt> 
<dd>(nbdkit ≥ 1.24) <p>Substitute command line parameters or environment variables. The variable is written in the same language as the &quot;data&quot; parameter, and when substituted it creates a nested scope like &quot;( ... )&quot; expressions. These three commands do the same thing:</p>  <pre> nbdkit data '$pattern*16' pattern='0x55 0xAA'
    </pre>  <pre> export pattern='0x55 0xAA' ; nbdkit data '$pattern*16'
    </pre>  <pre> nbdkit data '( 0x55 0xAA )*16'
    </pre> </dd> 
<dt><b>#</b> COMMENT</dt> 
<dd>(nbdkit ≥ 1.24) <p>&quot;#&quot; begins a comment stretching to the end of the current line.</p> </dd>
</dl> <h3>disk2data.pl script</h3>
<p>This script can convert from small disk images into the data format described above.</p>
<p>It is provided in the nbdkit sources. See https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/data/disk2data.pl</p> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-data-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-data-plugin&quot; first appeared in nbdkit 1.6.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-captive</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-info-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-partitioning-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1), https://gitlab.com/nbdkit/nbdkit/blob/master/plugins/data/disk2data.pl, https://en.wikipedia.org/wiki/Base64.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
