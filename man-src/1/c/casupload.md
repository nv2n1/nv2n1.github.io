---
title: "casupload(1)"
name: "casupload"
section: "1"
letter: "c"
url: "/docs/linux/man/1-casupload/"
description: "casupload – casupload"
---

<p>casupload – casupload</p> <h2>SYNOPSIS</h2>
<pre><code>casupload</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--remote</b></dt> 
<dd>URL for the CAS service [optional]</dd> 
<dt><b>--instance</b></dt> 
<dd>Name of the CAS instance [optional]</dd> 
<dt><b>--server-cert</b></dt> 
<dd>Server TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--client-key</b></dt> 
<dd>Client private TLS key for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--client-cert</b></dt> 
<dd>Client TLS certificate for CAS (PEM-encoded) [optional]</dd> 
<dt><b>--access-token</b></dt> 
<dd>Authentication token for CAS (JWT, OAuth token etc), will be included as an HTTP Authorization bearer token [optional]</dd> 
<dt><b>--token-reload-interval</b></dt> 
<dd>Access token refresh timeout for CAS service [optional]</dd> 
<dt><b>--googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth for CAS service [optional]</dd> 
<dt><b>--credential-helper</b></dt> 
<dd>Credential helper executable for CAS service [optional]</dd> 
<dt><b>--retry-limit</b></dt> 
<dd>Retry limit for gRPC errors for CAS service [optional]</dd> 
<dt><b>--retry-delay</b></dt> 
<dd>Retry delay for gRPC errors for CAS service [optional]</dd> 
<dt><b>--retry-on-code</b></dt> 
<dd>gRPC status code(s) as string(s) to retry on for CAS service e.g., 'UNKNOWN', 'INTERNAL' [optional]</dd> 
<dt><b>--request-timeout</b></dt> 
<dd>Timeout for gRPC requests for CAS service (set to 0 to disable timeout) [optional]</dd> 
<dt><b>--min-throughput</b></dt> 
<dd>Minimum throughput for gRPC requests for CAS service, bytes per seconds. The value may be suffixed with K, M, G or T. [optional]</dd> 
<dt><b>--keepalive-time</b></dt> 
<dd>gRPC keepalive pings period for CAS service (set to 0 to disable keepalive pings) [optional]</dd> 
<dt><b>--load-balancing-policy</b></dt> 
<dd>gRPC load balancing policy for CAS service (valid options are 'round_robin' and 'grpclb') [optional]</dd> 
<dt><b>--follow-symlinks</b></dt> 
<dd>Follow symlinks in the inputs [optional]</dd> 
<dt><b>--capture-mtime</b></dt> 
<dd>Capture mtime of files to be uploaded [optional]</dd> 
<dt><b>--capture-unix-mode</b></dt> 
<dd>Capture Unix mode of files to be uploaded [optional]</dd> 
<dt><b>--allow-chmod-to-read</b></dt> 
<dd>Allow temporary chmod to read unreadable files during upload [optional]</dd> 
<dt><b>--file-umask</b></dt> 
<dd>Bit mask in the octal format to turn off bits in captured unix modes of files, e.g. <b>--file-umask</b>=<i>0222</i> makes all files non-writable [optional]</dd> 
<dt><b>--node-property</b></dt> 
<dd>Node property attached to the uploaded path, e.g. <b>--node-property</b> foo=bar [optional]</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Calculate and print digests, do not upload anything [optional]</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set a custom digest function. Default: SHA256 Supported functions: SHA512, SHA384, SHA256, SHA1, MD5 [optional]</dd> 
<dt><b>--output-digest-file</b></dt> 
<dd>Write output root digest to the file in the form &quot;&lt;HASH&gt;/&lt;SIZE_BYTES&gt;&quot; [optional]</dd> 
<dt><b>--output-tree-digest-file</b></dt> 
<dd>Write output tree digest to the file in the form &quot;&lt;HASH&gt;/&lt;SIZE_BYTES&gt;&quot; [optional]</dd> 
<dt><b>--ignore-file</b></dt> 
<dd>Ignore files in the input directories that match the patterns in the specified file. Patterns format is as in .gitignore except ! and ** are not supported. [optional]</dd> 
<dt><b>--directory-format</b></dt> 
<dd>Set the format to upload directories in. '--directory-format=root' will upload individually and return a digest of the root directory. '--directory-format=tree' will upload as a single tree message. '--directory-format=both' will do both. [optional]</dd> 
<dt><b>--num-upload-threads</b></dt> 
<dd>The number of threads to upload blobs to remote CAS. Default=min(hardware-concurrency*2,32) [optional]</dd> 
<dt><b>--num-digest-threads</b></dt> 
<dd>The number of threads to hash files to digests. Default=min(hardware-concurrency,16) [optional]</dd> 
<dt><b>--use-localcas</b></dt> 
<dd>Use the LocalCAS API to capture directories. This requires connecting to buildbox-casd. [optional]</dd> 
<dt><b>--bypass-local-cache</b></dt> 
<dd>Skip caching blobs in the LocalCAS storage when using the LocalCAS API. This has no effect if `--use-localcas` isn't set. [optional]</dd> 
<dt><b>--cas-server</b></dt> 
<dd>[Deprecated] Use <b>--remote</b> [optional]</dd> 
<dt><b>--log-level</b></dt> 
<dd>Log level (debug, error, info, trace, warning) [optional, default = &quot;error&quot;]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to 'debug' [optional] POSITIONAL [required]</dd>
</dl>
<p>Uploads the given files and directories to CAS, then prints the digest hash and size of the corresponding Directory messages.</p>
<p>The files are placed in CAS subdirectories corresponding to their paths. For example, 'casupload file1.txt subdir/file2.txt' would create a CAS directory containing file1.txt and a subdirectory called 'subdir' containing file2.txt.</p>
<p>The directories will be uploaded individually as merkle trees. The merkle tree for a directory will contain all of the content within the directory.</p>
<p>Example usage: casupload <b>--remote</b>=<i>http</i>://localhost:50051 foo.c foo.h</p>
