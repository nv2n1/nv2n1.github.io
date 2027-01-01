---
title: "nbdkit-S3-plugin(1)"
name: "nbdkit-s3-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-s3-plugin/"
description: "nbdkit-S3-plugin – expose data in Amazon S3 or Ceph buckets as block device"
---

<p>nbdkit-S3-plugin – expose data in Amazon S3 or Ceph buckets as block device</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit S3 [access-key=...] [secret-key=...] [session-token=...]
           [endpoint-url=...]
           [size=NN object-size=NN]
           bucket=BUCKET key=STRING</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-S3-plugin&quot; is a plugin for <b>nbdkit</b>(1) which lets you open objects stored in Amazon S3 or Ceph as disk images.</p>
<p>This plugin uses the Python Amazon Web Services SDK called Boto3.</p> <h2>EXAMPLES</h2>
<pre> nbdkit S3 endpoint-url=https://ceph.example.com \
           bucket=MY-BUCKET key=disk.img
</pre>
<p>Provides read only block device holding the data contained in the &quot;disk.img&quot; object.</p>

<pre> nbdkit S3 endpoint-url=https://ceph.example.com \
           size=50G object-size=128k \
           bucket=MY-BUCKET key=disk
</pre>
<p>Provides a read-write block device with size 50G, whose contents are stored multiple in objects of size 128k, prefixed with <i>disk/</i></p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>access-key=</b>ACCESS_KEY</dt> 
 
<dt><b>access-key=+</b>FILENAME</dt> 
 
<dt><b>access-key=-</b></dt> 
 
<dt><b>access-key=-</b>FD</dt> 
 
<dt><b>secret-key=</b>SECRET_KEY</dt> 
 
<dt><b>secret-key=+</b>FILENAME</dt> 
 
<dt><b>secret-key=-</b></dt> 
 
<dt><b>secret-key=-</b>FD</dt> 
 
<dt><b>session-token=</b>SESSION_TOKEN</dt> 
 
<dt><b>session-token=+</b>FILENAME</dt> 
 
<dt><b>session-token=-</b></dt> 
 
<dt><b>session-token=-</b>FD</dt> 
<dd>Pass AWS credentials. See &quot;CREDENTIALS&quot;.</dd> 
<dt><b>endpoint-url=</b>ENDPOINT</dt> 
<dd>If accessing Ceph or another compatible S3 service, provide the endpoint URL through this parameter.</dd> 
<dt><b>bucket=</b>BUCKET</dt> 
<dd>The bucket containing the object(s). This parameter is required.</dd> 
<dt><b>key=</b>STRING</dt> 
<dd>The object name (if &quot;size&quot; is not specified) or object prefix (if &quot;size&quot; is specified) to use within the bucket. This parameter is required.</dd> 
<dt><b>size=</b>SIZE</dt> 
 
<dt><b>object-size=</b>SIZE</dt> 
<dd>These two parameters must always be specified together. If set, data will be split into blocks of &quot;object-size&quot; and stored as separate objects. The block device will report a total size of &quot;size&quot; and be writeable and trim-able. <p>Object names will have the form <i>key/%16x</i>, where %16x is the 16-digit hexadecimal block number. If there are existing objects under such name that do not have the expected size, the plugin will crash.</p> </dd>
</dl> <h2>PERFORMANCE CONSIDERATIONS</h2>
<p>It is highly recommended that clients do their utmost to issue requests that exactly match the object size: Smaller write requests will incur a performance penalty due to the need for read-modify-write cycles (thus also incurring latency from two network round-trips). Larger read and write requests will incur a performance penalty because of sequential execution.</p>
<p>The <b>nbdkit-blocksize-filter</b>(1) can be used to alleviate the impact of requests larger than the object size, but does not help if the client issues requests smaller than the block size.</p>
<p>The <b>nbdkit-stats-filter</b>(1) can be used to investigate what block sizes and alignments are used by the client.</p>
<p>When connecting through the Linux kernel's NBD module, consider setting &quot;/sys/block/nbd&lt;X&gt;/queue/max_sectors_kb&quot; to match the object size.</p> <h2>CREDENTIALS</h2>
<p>You can pass AWS credentials in several ways:</p>
<dl> 
<dt>In plaintext on the nbdkit command line</dt> 
<dd>For example:  <pre> nbdkit S3 access-key=ABC secret-key=SECRET session-token=123
    </pre> <p>This is <b>not secure</b> since a user on the same machine could read them using <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).</p> </dd> 
<dt>Via files on the nbdkit command line</dt> 
<dd>(nbdkit ≥ 1.38) <p>For example:</p>  <pre> nbdkit S3 access-key=+/tmp/access [...]
    </pre> <p>Be careful with the permissions on these files to ensure that no one else can read the sensitive information.</p> </dd> 
<dt>Interactively when nbdkit starts up</dt> 
<dd>(nbdkit ≥ 1.38) <p>For example:</p>  <pre> nbdkit S3 access-key=- [...]
    </pre> <p>nbdkit will ask for each key to be entered interactively.</p> </dd> 
<dt>Inherited through a file descriptor</dt> 
<dd>(nbdkit ≥ 1.38) <p>For example:</p>  <pre> nbdkit S3 access-key=-3 [...]
    </pre> <p>The parent process must set up the file descriptor (FD 3 in the example) so that nbdkit can read the key from it.</p> </dd> 
<dt>Using <i>~/.aws/credentials</i> file</dt> 
<dd>This file takes the form:  <pre> [default]
 aws_access_key_id = XXX
 aws_secret_access_key = YYY
 [profile]
 aws_access_key_id = XXX
 aws_secret_access_key = YYY
    </pre> <p>Different profiles from the file can be selected by setting the &quot;AWS_PROFILE&quot; environment variable.</p> </dd> 
<dt>Through environment variables</dt> 
<dd>Use the environment variables &quot;AWS_ACCESS_KEY_ID&quot;, &quot;AWS_SECRET_ACCESS_KEY&quot; and &quot;AWS_SESSION_TOKEN&quot;.</dd>
</dl>
<p>There is much more information about credentials in the Boto3 documentation.</p> <h2>COMPARISON TO S3FS-FUSE AND S3BACKER</h2>
<p>s3fs-fuse (https://github.com/s3fs-fuse/s3fs-fuse) and s3backer (https://github.com/archiecobbs/s3backer) provide similar functionality but are based on FUSE (rather than NBD). They provide a regular file (backed by S3) which can then be loopback-mounted to provide a block device. s3backer also supports to optionally encrypt and compress objects.</p>
<p>In theory, NBD should provide better performance than FUSE, because:</p>
<ul> <li>The kernel no longer serializes write and read requests but issues them concurrently.</li> <li>Read and write request size can exceed 128 kB</li> <li>The system can still be reliably hibernated (a running FUSE daemon may prevent this)</li> <li>Requests pass through the VFS only once, not twice</li> <li>Data is present in the page cache only once, not twice</li>
</ul>
<p>However, for high-bandwidth network connections s3backer and s3fs-fuse may be faster because they are written in C rather than Python.</p> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-S3-plugin</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd> 
<dt><i>$HOME</i><i>/.aws/credentials</i></dt> 
<dd>AWS credentials can be passed to boto3 using this file.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;AWS_*&quot;</dt> 
<dd>Boto3 reads some credential information from &quot;AWS_*&quot; environment variables.</dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-S3-plugin&quot; first appeared in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-python-plugin</b>(3), <b>nbdkit-gcs-plugin</b>(1), https://pypi.org/project/boto3/, https://boto3.amazonaws.com/v1/documentation/api/latest/index.html, https://boto3.amazonaws.com/v1/documentation/api/latest/guide/credentials.html.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p>
<p>Nikolaus Rath</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
