---
title: "nbdkit-gcs-plugin(1)"
name: "nbdkit-gcs-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-gcs-plugin/"
description: "nbdkit-gcs-plugin – expose data in Google Cloud Storage (GCS) buckets as block device"
---

<p>nbdkit-gcs-plugin – expose data in Google Cloud Storage (GCS) buckets as block device</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit gcs [json-credentials=FILE]
            [size=NN object-size=NN]
            bucket=BUCKET key=STRING</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-gcs-plugin&quot; is a plugin for <b>nbdkit</b>(1) which lets you open objects stored in Google Cloud Storage (GCS) as disk images.</p>
<p>This plugin uses the Python Google Cloud Storage client library (google-cloud-storage). It requires Python ≥ 3.7.</p> <h2>EXAMPLES</h2>
<pre> nbdkit gcs json-credentials=/path/to-my-json-credentials.json \
            bucket=MY-BUCKET key=disk.img
</pre>
<p>Provides a read only block device holding the data contained in the <i>disk.img</i> object.</p>

<pre> nbdkit gcs json-credentials=/path/to-my-json-credentials.json \
            size=50G object-size=128k \
            bucket=MY-BUCKET key=disk
</pre>
<p>Provides a read-write block device with size 50G, whose contents are stored across multiple in objects of size 128k, prefixed with <i>disk/</i></p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>json-credentials=</b>FILE</dt> 
<dd>Path to a JSON file with Google Service account keys. Application Default Credentials will be used if &quot;json-credentials&quot; is not specified (see &quot;CREDENTIALS&quot; below).</dd> 
<dt><b>bucket=</b>BUCKET</dt> 
<dd>The bucket containing the object(s). This parameter is required.</dd> 
<dt><b>key=</b>STRING</dt> 
<dd>The object name (if &quot;size&quot; is not specified) or object prefix (if &quot;size&quot; is specified) to use within the bucket. This parameter is required.</dd> 
<dt><b>size=</b>SIZE</dt> 
 
<dt><b>object-size=</b>SIZE</dt> 
<dd>These two parameters must always be specified together. If set, data will be split into blocks of &quot;object-size&quot; and stored as separate objects. The block device will report a total size of &quot;size&quot; and be writeable and trim-able. <p>Object names will have the form <i>key/%16x</i>, where %16x is the 16-digit hexadecimal block number. If there are existing objects under the prefix that do not have the expected size, the plugin will crash.</p> </dd>
</dl> <h2>PERFORMANCE CONSIDERATIONS</h2>
<p>It is highly recommended that clients do their utmost to issue requests that exactly match the object size: Smaller write requests will incur a performance penalty due to the need for read-modify-write cycles (thus also incurring latency from two network round-trips). Larger read and write requests will incur a performance penalty because of sequential execution.</p>
<p>The <b>nbdkit-blocksize-filter</b>(1) can be used to alleviate the impact of requests larger than the object size, but does not help if the client issues requests smaller than the block size.</p>
<p>The <b>nbdkit-stats-filter</b>(1) can be used to investigate what block sizes and alignments are used by the client.</p>
<p>When connecting through the Linux kernel's NBD module, consider setting &quot;/sys/block/nbd&lt;X&gt;/queue/max_sectors_kb&quot; to match the object size.</p> <h2>CREDENTIALS</h2>
<p>Refer to the following web pages:</p>
<dl> 
<dt>Google Service account keys</dt> 
<dd>https://developers.google.com/workspace/guides/create-credentials#service-account</dd> 
<dt>Application Default Credentials</dt> 
<dd>https://cloud.google.com/docs/authentication/application-default-credentials</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-gcs-plugin</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd> 
<dt><i>$HOME</i><i>/.config/gcloud/application_default_credentials.json</i></dt> 
<dd>Application Default Credentials.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;GOOGLE_APPLICATION_CREDENTIALS&quot;</dt> 
<dd>You can use the &quot;GOOGLE_APPLICATION_CREDENTIALS&quot; environment variable to provide the location of a credential JSON file.</dd>
</dl> <h2>COMPARISON TO S3 PLUGIN</h2>
<p>You can use the &quot;S3&quot; plugin to access Google Cloud Storage in interoperability mode. &quot;read&quot; and &quot;write&quot; work perfectly fine, while &quot;trim&quot; and &quot;zero&quot; operations don't work in the general case: trimmed or zeroed-out blocks cannot be deleted from the storage using the &quot;S3&quot; plugin.</p> <h2>VERSION</h2>
<p>&quot;nbdkit-gcs-plugin&quot; first appeared in nbdkit 1.38.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-python-plugin</b>(3), <b>nbdkit-S3-plugin</b>(3), https://pypi.org/project/google-cloud-storage/, https://developers.google.com/workspace/guides/create-credentials#service-account, https://cloud.google.com/docs/authentication/application-default-credentials.</p> <h2>AUTHORS</h2>
<p>Mykola Ivanets</p> <h2>COPYRIGHT</h2>
<p>Copyright Infrascale Inc.</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
