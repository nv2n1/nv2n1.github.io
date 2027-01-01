---
title: "gdal-vsi-sync(1)"
name: "gdal-vsi-sync"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vsi-sync/"
description: "gdal-vsi-sync – Synchronize source and target file/directory located on GDAL Virtual System Interface (VSI)"
---

<p>gdal-vsi-sync – Synchronize source and target file/directory located on GDAL Virtual System Interface (VSI)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vsi sync [OPTIONS] &lt;SOURCE&gt; &lt;DESTINATION&gt;
Synchronize source and target file/directory located on GDAL Virtual System Interface (VSI).
Positional arguments:
  --source &lt;SOURCE&gt;                Source file or directory name [required]
  --destination &lt;DESTINATION&gt;      Destination file or directory name [required]
Common Options:
  -h, --help                       Display help message and exit
  --json-usage                     Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;           Configuration option [may be repeated]
  -q, --quiet                      Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -r, --recursive                  Synchronize recursively
  --strategy &lt;STRATEGY&gt;            Synchronization strategy. STRATEGY=timestamp|ETag|overwrite (default: timestamp)
  -j, --num-threads &lt;NUM-THREADS&gt;  Number of jobs (or ALL_CPUS)</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vsi sync</b> synchronize files and directories located on <i>GDAL Virtual File Systems (compressed, network hosted, etc...): /vsimem, /vsizip, /vsitar, /vsicurl, ...</i>.</p>
<p>This is an analog to the UNIX <b>rsync</b> command. In the current implementation, <b>rsync</b> would be more efficient for local file copying, but <b>gdal vsi sync</b> main interest is when the source or target is a remote file system like /vsis3/ or /vsigs/, in which case it can take into account the timestamps of the files (or optionally the ETag/MD5Sum) to avoid unneeded copy operations.</p>
<p>This is implemented efficiently for:</p> <ul> <li>local filesystem &lt;--&gt; remote filesystem.</li> <li>remote filesystem &lt;--&gt; remote filesystem, where the source and target remote filesystems are the same and one of /vsis3/, /vsigs/ or /vsiaz/. Or when the target is /vsiaz/ and the source is /vsis3/, /vsigs/, /vsiadls/ or /vsicurl/</li>
</ul><p>Similarly to <b>rsync</b> behavior, if the source filename ends with a slash, it means that the content of the directory must be copied, but not the directory name. For example, assuming <b>/home/even/foo</b> contains a file <b>bar</b>, <b>gdal vsi sync -r /home/even/foo/ /mnt/media</b> will create a <b>/mnt/media/bar</b> file. Whereas <b>gdal vsi sync -r /home/even/foo /mnt/media</b> will create a <b>/mnt/media/foo</b> directory which contains a <b>bar</b> file.</p>
<p>This is implemented by <i>VSISync()</i>.</p> <h3>Options</h3> <dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Synchronize recursively.</dd>
</dl><dl> 
<dt><b>--strategy timestamp|ETag|overwrite</b></dt> 
<dd>Determines which criterion is used to determine if a target file must be replaced when it already exists and has the same file size as the source. Only applies for a source or target being a network filesystem. <p>The default is <b>timestamp</b> (similarly to how <b>aws s3 sync</b> works). For an upload operation, a remote file is replaced if it has a different size or if it is older than the source. For a download operation, a local file is replaced if it has a different size or if it is newer than the remote file.</p> <p>The <b>ETag</b> strategy assumes that the ETag metadata of the remote file is the MD5Sum of the file content, which is only true in the case of /vsis3/ for files not using KMS server side encryption and uploaded in a single PUT operation (so smaller than 50 MB given the default used by GDAL). Only to be used for /vsis3/, /vsigs/ or other filesystems using a MD5Sum as ETAG.</p> <p>The <b>overwrite</b> strategy will always overwrite the target file with the source one.</p> </dd>
</dl><dl> 
<dt><b>-j, --num-threads &lt;value&gt;</b></dt> 
<dd>Number of jobs to run at once</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Synchronize a local directory onto a S3 bucket</h3> 
<pre>$ gdal vsi sync -r my_directory/ /vsis3/bucket/my_directory
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
