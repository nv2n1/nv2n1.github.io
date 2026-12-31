---

title: "s3fs(1)"
name: "s3fs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3fs/"
description: "S3FS – FUSE-based file system backed by Amazon S3"
---

<p>S3FS – FUSE-based file system backed by Amazon S3</p> <h2>SYNOPSIS</h2>
<h3>mounting</h3><dl> 
<dt><b>s3fs bucket[:/path] mountpoint </b> [options]</dt> 
 
<dt><b>s3fs mountpoint </b> [options (must specify bucket= option)]</dt> 

</dl><h3>unmounting</h3><dl> 
<dt><b>umount mountpoint</b></dt> 
<dd>For root.</dd> 
<dt><b>fusermount -u mountpoint</b></dt> 
<dd>For unprivileged user.</dd>
</dl><h3>utility mode (remove interrupted multipart uploading objects)</h3><dl> 
<dt><b>s3fs --incomplete-mpu-list (-u) bucket</b></dt> 
 
<dt><b>s3fs --incomplete-mpu-abort[=all | =&lt;expire date format&gt;] bucket</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>s3fs is a FUSE filesystem that allows you to mount an Amazon S3 bucket as a local filesystem. It stores files natively and transparently in S3 (i.e., you can use other programs to access the same files).</p> <h2>AUTHENTICATION</h2>
<p>s3fs supports the standard AWS credentials file (https://docs.aws.amazon.com/cli/latest/userguide/cli-config-files.html) stored in `${HOME}/.aws/credentials`. Alternatively, s3fs supports a custom passwd file. Only AWS credentials file format can be used when AWS session token is required. The s3fs password file has this format (use this format if you have only one set of credentials):</p>
<p><b>accessKeyId</b>:<b>secretAccessKey</b></p>
<p>If you have more than one set of credentials, this syntax is also recognized:</p>
<p><b>bucketName</b>:<b>accessKeyId</b>:<b>secretAccessKey</b></p>
<p>Password files can be stored in two locations:</p>
<p><br/> <b>/etc/passwd-s3fs</b> [0640]
<br/> <b>$HOME/.passwd-s3fs</b> [0600]</p>
<p>s3fs also recognizes the <b>AWS_ACCESS_KEY_ID</b> and <b>AWS_SECRET_ACCESS_KEY</b> environment variables.</p> <h2>OPTIONS</h2> <h3>general options</h3>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>print help</dd> 
<dt><b>  </b> <b>--version</b></dt> 
<dd>print version</dd> 
<dt><b>-f</b></dt> 
<dd>FUSE foreground option - do not run as daemon.</dd> 
<dt><b>-s</b></dt> 
<dd>FUSE single-threaded option (disables multi-threaded operation)</dd>
</dl> <h3>mount options</h3>
<dl> 
<dt>All s3fs options must given in the form where &quot;opt&quot; is:</dt> 
<dd>&lt;option_name&gt;=&lt;option_value&gt;</dd> 
<dt><b>-o</b> bucket</dt> 
<dd>if it is not specified bucket name (and path) in command line, must specify this option after -o option for bucket name.</dd> 
<dt><b>-o</b> default_acl (default=&quot;private&quot;)</dt> 
<dd>the default canned acl to apply to all written s3 objects, e.g., &quot;private&quot;, &quot;public-read&quot;. see https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl for the full list of canned ACLs.</dd> 
<dt><b>-o</b> retries (default=&quot;5&quot;)</dt> 
<dd>number of times to retry a failed S3 transaction.</dd> 
<dt><b>-o</b> tmpdir (default=&quot;/tmp&quot;)</dt> 
<dd>local folder for temporary files.</dd> 
<dt><b>-o</b> use_cache (default=&quot;&quot; which means disabled)</dt> 
<dd>local folder to use for local file cache.</dd> 
<dt><b>-o</b> check_cache_dir_exist (default is disable)</dt> 
<dd>If use_cache is set, check if the cache directory exists. If this option is not specified, it will be created at runtime when the cache directory does not exist.</dd> 
<dt><b>-o</b> del_cache - delete local file cache</dt> 
<dd>delete local file cache when s3fs starts and exits.</dd> 
<dt><b>-o</b> storage_class (default=&quot;standard&quot;)</dt> 
<dd>store object with specified storage class. Possible values: standard, standard_ia, onezone_ia, reduced_redundancy, intelligent_tiering, glacier, glacier_ir, and deep_archive.</dd> 
<dt><b>-o</b> use_rrs (default is disable)</dt> 
<dd>use Amazon's Reduced Redundancy Storage. this option can not be specified with use_sse. (can specify use_rrs=1 for old version) this option has been replaced by new storage_class option.</dd> 
<dt><b>-o</b> use_sse (default is disable)</dt> 
<dd>Specify three type Amazon's Server-Site Encryption: SSE-S3, SSE-C or SSE-KMS. SSE-S3 uses Amazon S3-managed encryption keys, SSE-C uses customer-provided encryption keys, and SSE-KMS uses the master key which you manage in AWS KMS. You can specify &quot;use_sse&quot; or &quot;use_sse=1&quot; enables SSE-S3 type (use_sse=1 is old type parameter). Case of setting SSE-C, you can specify &quot;use_sse=custom&quot;, &quot;use_sse=custom:&lt;custom key file path&gt;&quot; or &quot;use_sse=&lt;custom key file path&gt;&quot; (only &lt;custom key file path&gt; specified is old type parameter). You can use &quot;c&quot; for short &quot;custom&quot;. The custom key file must be 600 permission. The file can have some lines, each line is one SSE-C key. The first line in file is used as Customer-Provided Encryption Keys for uploading and changing headers etc. If there are some keys after first line, those are used downloading object which are encrypted by not first key. So that, you can keep all SSE-C keys in file, that is SSE-C key history. If you specify &quot;custom&quot; (&quot;c&quot;) without file path, you need to set custom key by load_sse_c option or AWSSSECKEYS environment. (AWSSSECKEYS environment has some SSE-C keys with &quot;:&quot; separator.) This option is used to decide the SSE type. So that if you do not want to encrypt a object at uploading, but you need to decrypt encrypted object at downloading, you can use load_sse_c option instead of this option. For setting SSE-KMS, specify &quot;use_sse=kmsid&quot; or &quot;use_sse=kmsid:&lt;kms id&gt;&quot;. You can use &quot;k&quot; for short &quot;kmsid&quot;. If you san specify SSE-KMS type with your &lt;kms id&gt; in AWS KMS, you can set it after &quot;kmsid:&quot; (or &quot;k:&quot;). If you specify only &quot;kmsid&quot; (&quot;k&quot;), you need to set AWSSSEKMSID environment which value is &lt;kms id&gt;. You must be careful about that you can not use the KMS id which is not same EC2 region. Additionally, if you specify SSE-KMS, your endpoints must use Secure Sockets Layer(SSL) or Transport Layer Security(TLS).</dd> 
<dt><b>-o</b> load_sse_c - specify SSE-C keys</dt> 
<dd>Specify the custom-provided encryption keys file path for decrypting at downloading. If you use the custom-provided encryption key at uploading, you specify with &quot;use_sse=custom&quot;. The file has many lines, one line means one custom key. So that you can keep all SSE-C keys in file, that is SSE-C key history. AWSSSECKEYS environment is as same as this file contents.</dd> 
<dt><b>-o</b> passwd_file (default=&quot;&quot;)</dt> 
<dd>specify the path to the password file, which which takes precedence over the password in $HOME/.passwd-s3fs and /etc/passwd-s3fs</dd> 
<dt><b>-o</b> ahbe_conf (default=&quot;&quot; which means disabled)</dt> 
<dd>This option specifies the configuration file path which file is the additional HTTP header by file (object) extension. <br/> The configuration file format is below: <br/> ----------- <br/> line = [file suffix or regex] HTTP-header [HTTP-values] <br/> file suffix = file (object) suffix, if this field is empty, it means &quot;reg:(.*)&quot;.(=all object). <br/> regex = regular expression to match the file (object) path. this type starts with &quot;reg:&quot; prefix. <br/> HTTP-header = additional HTTP header name <br/> HTTP-values = additional HTTP header value <br/> ----------- <br/> Sample: <br/> ----------- <br/> .gz Content-Encoding gzip <br/> .Z Content-Encoding compress <br/> reg:^/MYDIR/(.*)[.]t2$ Content-Encoding text2 <br/> ----------- <br/> A sample configuration file is uploaded in &quot;test&quot; directory. If you specify this option for set &quot;Content-Encoding&quot; HTTP header, please take care for RFC 2616.</dd> 
<dt><b>-o</b> profile (default=&quot;default&quot;)</dt> 
<dd>Choose a profile from ${HOME}/.aws/credentials to authenticate against S3. Note that this format matches the AWS CLI format and differs from the s3fs passwd format.</dd> 
<dt><b>-o</b> public_bucket (default=&quot;&quot; which means disabled)</dt> 
<dd>anonymously mount a public bucket when set to 1, ignores the $HOME/.passwd-s3fs and /etc/passwd-s3fs files. S3 does not allow copy object api for anonymous users, then s3fs sets nocopyapi option automatically when public_bucket=1 option is specified.</dd> 
<dt><b>-o</b> connect_timeout (default=&quot;300&quot; seconds)</dt> 
<dd>time to wait for connection before giving up.</dd> 
<dt><b>-o</b> readwrite_timeout (default=&quot;120&quot; seconds)</dt> 
<dd>time to wait between read/write activity before giving up.</dd> 
<dt><b>-o</b> list_object_max_keys (default=&quot;1000&quot;)</dt> 
<dd>specify the maximum number of keys returned by S3 list object API. The default is 1000. you can set this value to 1000 or more.</dd> 
<dt><b>-o</b> max_stat_cache_size (default=&quot;100,000&quot; entries (about 40MB))</dt> 
<dd>maximum number of entries in the stat cache and symbolic link cache.</dd> 
<dt><b>-o</b> stat_cache_expire (default is 900)</dt> 
<dd>specify expire time (seconds) for entries in the stat cache and symbolic link cache. This expire time indicates the time since cached.</dd> 
<dt><b>-o</b> stat_cache_interval_expire (default is 900)</dt> 
<dd>specify expire time (seconds) for entries in the stat cache and symbolic link cache. This expire time is based on the time from the last access time of those cache. This option is exclusive with stat_cache_expire, and is left for compatibility with older versions.</dd> 
<dt><b>-o</b> enable_negative_cache (default is enabled negative cache)</dt> 
<dd>This option will keep non-existence of objects in a stat cache. When this negative cache is enabled, it will not process extra HeadObject requests to search for non-existent objects, improving performance. This feature is enabled by default, so there is no need to specify it.</dd> 
<dt><b>-o</b> disable_negative_cache (default is enabled negative cache)</dt> 
<dd>By default, s3fs keeps non-existent objects in the stat cache. This option disables this negative caching. This prevents delays in updates due to cache retention. However, it may increase the number of HeadObject requests to check if an object exists, which may decrease performance.</dd> 
<dt><b>-o</b> no_check_certificate (by default this option is disabled)</dt> 
<dd>server certificate won't be checked against the available certificate authorities.</dd> 
<dt><b>-o</b> ssl_verify_hostname (default=&quot;2&quot;)</dt> 
<dd>When 0, do not verify the SSL certificate against the hostname.</dd> 
<dt><b>-o</b> ssl_client_cert (default=&quot;&quot;)</dt> 
<dd>Specify an SSL client certificate. Specify this optional parameter in the following format: <br/> &quot;&lt;SSL Cert&gt;[:&lt;Cert Type&gt;[:&lt;Private Key&gt;[:&lt;Key Type&gt; <br/> [:&lt;Password&gt;]]]]&quot; <br/> &lt;SSL Cert&gt;: Client certificate. <br/> Specify the file path or NickName(for NSS, etc.). <br/> &lt;Cert Type&gt;: Type of certificate, default is &quot;PEM&quot;(optional). <br/> &lt;Private Key&gt;: Certificate's private key file(optional). <br/> &lt;Key Type&gt;: Type of private key, default is &quot;PEM&quot;(optional). <br/> &lt;Password&gt;: Passphrase of the private key(optional). It is also possible to omit this value and specify it using the environment variable &quot;S3FS_SSL_PRIVKEY_PASSWORD&quot;.</dd> 
<dt><b>-o</b> nodnscache - disable DNS cache.</dt> 
<dd>s3fs is always using DNS cache, this option make DNS cache disable.</dd> 
<dt><b>-o</b> nosscache - disable SSL session cache.</dt> 
<dd>s3fs is always using SSL session cache, this option make SSL session cache disable.</dd> 
<dt><b>-o</b> multipart_size (default=&quot;10&quot;)</dt> 
<dd>part size, in MB, for each multipart request. The minimum value is 5 MB and the maximum value is 5 GB.</dd> 
<dt><b>-o</b> multipart_copy_size (default=&quot;512&quot;)</dt> 
<dd>part size, in MB, for each multipart copy request, used for renames and mixupload. The minimum value is 5 MB and the maximum value is 5 GB. Must be at least 512 MB to copy the maximum 5 TB object size but lower values may improve performance.</dd> 
<dt><b>-o</b> max_dirty_data (default=&quot;5120&quot;)</dt> 
<dd>Flush dirty data to S3 after a certain number of MB written. The minimum value is 50 MB. -1 value means disable. Cannot be used with nomixupload.</dd> 
<dt><b>-o</b> bucket_size (default=maximum long unsigned integer value)</dt> 
<dd>The size of the bucket with which the corresponding elements of the statvfs structure will be filled. The option argument is an integer optionally followed by a multiplicative suffix (GB, GiB, TB, TiB, PB, PiB, EB, EiB) (no spaces in between). If no suffix is supplied, bytes are assumed; eg: 20000000, 30GB, 45TiB. Note that s3fs does not compute the actual volume size (too expensive): by default it will assume the maximum possible size; however, since this may confuse other software which uses s3fs, the advertised bucket size can be set with this option.</dd> 
<dt><b>-o</b> ensure_diskfree (default 0)</dt> 
<dd>sets MB to ensure disk free space. This option means the threshold of free space size on disk which is used for the cache file by s3fs. s3fs makes file for downloading, uploading and caching files. If the disk free space is smaller than this value, s3fs do not use disk space as possible in exchange for the performance.</dd> 
<dt><b>-o</b> free_space_ratio (default=&quot;10&quot;)</dt> 
<dd>sets min free space ratio of the disk. The value of this option can be between 0 and 100. It will control the size of the cache according to this ratio to ensure that the idle ratio of the disk is greater than this value. For example, when the disk space is 50GB, the default value will ensure that the disk will reserve at least 50GB * 10%% = 5GB of remaining space.</dd> 
<dt><b>-o</b> multipart_threshold (default=&quot;25&quot;)</dt> 
<dd>threshold, in MB, to use multipart upload instead of single-part. Must be at least 5 MB.</dd> 
<dt><b>-o</b> singlepart_copy_limit (default=&quot;512&quot;)</dt> 
<dd>maximum size, in MB, of a single-part copy before trying multipart copy.</dd> 
<dt><b>-o</b> host (default=&quot;https://s3.amazonaws.com&quot;)</dt> 
<dd>Set a non-Amazon host, e.g., https://example.com.</dd> 
<dt><b>-o</b> servicepath (default=&quot;/&quot;)</dt> 
<dd>Set a service path when the non-Amazon host requires a prefix.</dd> 
<dt><b>-o</b> url (default=&quot;https://s3.amazonaws.com&quot;)</dt> 
<dd>sets the url to use to access Amazon S3. If you want to use HTTP, then you can set &quot;url=http://s3.amazonaws.com&quot;. If you do not use https, please specify the URL with the url option.</dd> 
<dt><b>-o</b> region (default=&quot;us-east-1&quot;)</dt> 
<dd>sets the region to use on signature version 4. If this option is not specified, s3fs uses &quot;us-east-1&quot; region as the default. If the s3fs could not connect to the region specified by this option, s3fs could not run. But if you do not specify this option, and if you can not connect with the default region, s3fs will retry to automatically connect to the other region. So s3fs can know the correct region name, because s3fs can find it in an error from the S3 server. You can also specify the legacy -o endpoint which means the same thing.</dd> 
<dt><b>-o</b> sigv2 (default is signature version 4 falling back to version 2)</dt> 
<dd>sets signing AWS requests by using only signature version 2.</dd> 
<dt><b>-o</b> sigv4 (default is signature version 4 falling back to version 2)</dt> 
<dd>sets signing AWS requests by using only signature version 4.</dd> 
<dt><b>-o</b> mp_umask (default is &quot;0000&quot;)</dt> 
<dd>sets umask for the mount point directory. If allow_other option is not set, s3fs allows access to the mount point only to the owner. In the opposite case s3fs allows access to all users as the default. But if you set the allow_other with this option, you can control the permissions of the mount point by this option like umask.</dd> 
<dt><b>-o</b> umask (default is &quot;0000&quot;)</dt> 
<dd>sets umask for files under the mountpoint. This can allow users other than the mounting user to read and write to files that they did not create.</dd> 
<dt><b>-o</b> nomultipart - disable multipart uploads</dt> 
 
<dt><b>-o</b> streamupload (default is disable)</dt> 
<dd>Enable stream upload. If this option is enabled, a sequential upload will be performed in parallel with the write from the part that has been written during a multipart upload. This is expected to give better performance than other upload functions. Note that this option is still experimental and may change in the future.</dd> 
<dt><b>-o</b> max_thread_count (default is &quot;10&quot;)</dt> 
<dd>This value is the maximum number of parallel requests to be sent, and the number of parallel processes for head requests, multipart uploads and stream uploads. Worker threads will be started to process requests according to this value.</dd> 
<dt><b>-o</b> enable_content_md5 (default is disable)</dt> 
<dd>Allow S3 server to check data integrity of uploads via the Content-MD5 header. This can add CPU overhead to transfers.</dd> 
<dt><b>-o</b> enable_unsigned_payload (default is disable)</dt> 
<dd>Do not calculate Content-SHA256 for PutObject and UploadPart payloads. This can reduce CPU overhead to transfers.</dd> 
<dt><b>-o</b> ecs (default is disable)</dt> 
<dd>This option instructs s3fs to query the ECS container credential metadata address instead of the instance metadata address.</dd> 
<dt><b>-o</b> iam_role (default is no IAM role)</dt> 
<dd>This option requires the IAM role name or &quot;auto&quot;. If you specify &quot;auto&quot;, s3fs will automatically use the IAM role names that are set to an instance. If you specify this option without any argument, it is the same as that you have specified the &quot;auto&quot;.</dd> 
<dt><b>-o</b> imdsv1only (default is to use IMDSv2 with fallback to v1)</dt> 
<dd>AWS instance metadata service, used with IAM role authentication, supports the use of an API token. If you're using an IAM role in an environment that does not support IMDSv2, setting this flag will skip retrieval and usage of the API token when retrieving IAM credentials.</dd> 
<dt><b>-o</b> ibm_iam_auth (default is not using IBM IAM authentication)</dt> 
<dd>This option instructs s3fs to use IBM IAM authentication. In this mode, the AWSAccessKey and AWSSecretKey will be used as IBM's Service-Instance-ID and APIKey, respectively.</dd> 
<dt><b>-o</b> ibm_iam_endpoint (default is https://iam.cloud.ibm.com)</dt> 
<dd>Sets the URL to use for IBM IAM authentication.</dd> 
<dt><b>-o</b> credlib (default=</dt> 
<dd>Specifies the shared library that handles the credentials containing the authentication token. If this option is specified, the specified credential and token processing provided by the shared library ant will be performed instead of the built-in credential processing. This option cannot be specified with passwd_file, profile, use_session_token, ecs, ibm_iam_auth, ibm_iam_endpoint, imdsv1only and iam_role option.</dd> 
<dt><b>-o</b> credlib_opts (default=</dt> 
<dd>Specifies the options to pass when the shared library specified in credlib is loaded and then initialized. For the string specified in this option, specify the string defined by the shared library.</dd> 
<dt><b>-o</b> use_xattr (default is not handling the extended attribute)</dt> 
<dd>Enable to handle the extended attribute (xattrs). If you set this option, you can use the extended attribute. For example, encfs and ecryptfs need to support the extended attribute. Notice: if s3fs handles the extended attribute, s3fs can not work to copy command with preserve=mode.</dd> 
<dt><b>-o</b> noxmlns - disable registering xml name space.</dt> 
<dd>disable registering xml name space for response of ListBucketResult and ListVersionsResult etc. Default name space is looked up from &quot;http://s3.amazonaws.com/doc/2006-03-01&quot;. This option should not be specified now, because s3fs looks up xmlns automatically after v1.66.</dd> 
<dt><b>-o</b> nomixupload - disable copy in multipart uploads.</dt> 
<dd>Disable to use PUT (copy api) when multipart uploading large size objects. By default, when doing multipart upload, the range of unchanged data will use PUT (copy api) whenever possible. When nocopyapi or norenameapi is specified, use of PUT (copy api) is invalidated even if this option is not specified.</dd> 
<dt><b>-o</b> nocopyapi - for other incomplete compatibility object storage.</dt> 
<dd>For a distributed object storage which is compatibility S3 API without PUT (copy api). If you set this option, s3fs do not use PUT with &quot;x-amz-copy-source&quot; (copy api). Because traffic is increased 2-3 times by this option, we do not recommend this.</dd> 
<dt><b>-o</b> norenameapi - for other incomplete compatibility object storage.</dt> 
<dd>For a distributed object storage which is compatibility S3 API without PUT (copy api). This option is a subset of nocopyapi option. The nocopyapi option does not use copy-api for all command (ex. chmod, chown, touch, mv, etc), but this option does not use copy-api for only rename command (ex. mv). If this option is specified with nocopyapi, then s3fs ignores it.</dd> 
<dt><b>-o</b> use_path_request_style (use legacy API calling style)</dt> 
<dd>Enable compatibility with S3-like APIs which do not support the virtual-host request style, by using the older path request style.</dd> 
<dt><b>-o</b> listobjectsv2 (use ListObjectsV2)</dt> 
<dd>Issue ListObjectsV2 instead of ListObjects, useful on object stores without ListObjects support.</dd> 
<dt><b>-o</b> noua (suppress User-Agent header)</dt> 
<dd>Usually s3fs outputs of the User-Agent in &quot;s3fs/&lt;version&gt; (commit hash &lt;hash&gt;; &lt;using ssl library name&gt;)&quot; format. If this option is specified, s3fs suppresses the output of the User-Agent.</dd> 
<dt><b>-o</b> cipher_suites</dt> 
<dd>Customize the list of TLS cipher suites. Expects a colon separated list of cipher suite names. A list of available cipher suites, depending on your TLS engine, can be found on the CURL library documentation: https://curl.haxx.se/docs/ssl-ciphers.html</dd> 
<dt><b>-o</b> instance_name</dt> 
<dd>The instance name of the current s3fs mountpoint. This name will be added to logging messages and user agent headers sent by s3fs.</dd> 
<dt><b>-o</b> complement_stat (complement lack of file/directory mode)</dt> 
<dd>s3fs complements lack of information about file/directory mode if a file or a directory object does not have x-amz-meta-mode header. As default, s3fs does not complements stat information for a object, then the object will not be able to be allowed to list/modify.</dd> 
<dt><b>-o</b> compat_dir (enable support of alternative directory names)</dt> 

</dl>
<p>s3fs supports two different naming schemas &quot;dir/&quot; and &quot;dir&quot; to map directory names to S3 objects and vice versa by default. As a third variant, directories can be determined indirectly if there is a file object with a path (e.g. &quot;/dir/file&quot;) but without the parent directory. This option enables a fourth variant, &quot;dir_$folder$&quot;, created by older applications.</p><dl> 
<dt>S3fs uses only the first schema &quot;dir/&quot; to create S3 objects for directories.</dt> 
 
<dt>The support for these different naming schemas causes an increased communication effort.</dt> 
 
<dt>If you do not have access permissions to the bucket and specify a directory path created by a client other than s3fs for the mount point, you cannot start because the mount point directory cannot be found by s3fs. But by specifying this option, you can avoid this error.</dt> 

</dl> <dl> 
<dt><b>-o</b> use_wtf8 - support arbitrary file system encoding.</dt> 
<dd>S3 requires all object names to be valid UTF-8. But some clients, notably Windows NFS clients, use their own encoding. This option re-encodes invalid UTF-8 object names into valid UTF-8 by mapping offending codes into a 'private' codepage of the Unicode set. Useful on clients not using UTF-8 as their file system encoding.</dd> 
<dt><b>-o</b> use_session_token - indicate that session token should be provided.</dt> 
<dd>If credentials are provided by environment variables this switch forces presence check of AWS_SESSION_TOKEN variable. Otherwise an error is returned.</dd> 
<dt><b>-o</b> requester_pays (default is disable)</dt> 
<dd>This option instructs s3fs to enable requests involving Requester Pays buckets (It includes the 'x-amz-request-payer=requester' entry in the request header).</dd> 
<dt><b>-o</b> mime (default is &quot;/etc/mime.types&quot;)</dt> 
<dd>Specify the path of the mime.types file. If this option is not specified, the existence of &quot;/etc/mime.types&quot; is checked, and that file is loaded as mime information. If this file does not exist on macOS, then &quot;/etc/apache2/mime.types&quot; is checked as well.</dd> 
<dt><b>-o</b> proxy (default=&quot;&quot;)</dt> 
<dd>This option specifies a proxy to S3 server. Specify the proxy with '[&lt;scheme://]hostname(fqdn)[:&lt;port&gt;]' formatted. Also, ':&lt;port&gt;' can also be omitted. If omitted, port 443 is used for HTTPS schema, and port 1080 is used otherwise. This option is the same as the curl command's '--proxy(-x)' option and libcurl's 'CURLOPT_PROXY' flag. This option is equivalent to and takes precedence over the environment variables 'http_proxy', 'all_proxy', etc.</dd> 
<dt><b>-o</b> proxy_cred_file (default=&quot;&quot;)</dt> 
<dd>This option specifies the file that describes the username and passphrase for authentication of the proxy when the HTTP schema proxy is specified by the 'proxy' option. Username and passphrase are valid only for HTTP schema. If the HTTP proxy does not require authentication, this option is not required. Separate the username and passphrase with a ':' character and specify each as a URL-encoded string.</dd> 
<dt><b>-o</b> ipresolve (default=&quot;whatever&quot;)</dt> 
<dd>Select what type of IP addresses to use when establishing a connection. Default('whatever') can use addresses of all IP versions(IPv4 and IPv6) that your system allows. If you specify 'IPv4', only IPv4 addresses are used. And when 'IPv6' is specified, only IPv6 addresses will be used.</dd> 
<dt><b>-o</b> logfile - specify the log output file.</dt> 
<dd>s3fs outputs the log file to syslog. Alternatively, if s3fs is started with the &quot;-f&quot; option specified, the log will be output to the stdout/stderr. You can use this option to specify the log file that s3fs outputs. If you specify a log file with this option, it will reopen the log file when s3fs receives a SIGHUP signal. You can use the SIGHUP signal for log rotation.</dd> 
<dt><b>-o</b> dbglevel (default=&quot;crit&quot;)</dt> 
<dd>Set the debug message level. set value as crit (critical), err (error), warn (warning), info (information) to debug level. default debug level is critical. If s3fs run with &quot;-d&quot; option, the debug level is set information. When s3fs catch the signal SIGUSR2, the debug level is bump up.</dd> 
<dt><b>-o</b> curldbg - put curl debug message</dt> 
<dd>Put the debug message from libcurl when this option is specified. Specify &quot;normal&quot; or &quot;body&quot; for the parameter. If the parameter is omitted, it is the same as &quot;normal&quot;. If &quot;body&quot; is specified, some API communication body data will be output in addition to the debug message output as &quot;normal&quot;.</dd> 
<dt><b>-o</b> no_time_stamp_msg - no time stamp in debug message</dt> 
<dd>The time stamp is output to the debug message by default. If this option is specified, the time stamp will not be output in the debug message. It is the same even if the environment variable &quot;S3FS_MSGTIMESTAMP&quot; is set to &quot;no&quot;.</dd> 
<dt><b>-o</b> set_check_cache_sigusr1 (default is stdout)</dt> 
<dd>If the cache is enabled, you can check the integrity of the cache file and the cache file's stats info file. This option is specified and when sending the SIGUSR1 signal to the s3fs process checks the cache status at that time. This option can take a file path as parameter to output the check result to that file. The file path parameter can be omitted. If omitted, the result will be output to stdout or syslog.</dd> 
<dt><b>-o</b> update_parent_dir_stat (default is disable)</dt> 
<dd>The parent directory's mtime and ctime are updated when a file or directory is created or deleted (when the parent directory's inode is updated). By default, parent directory statistics are not updated.</dd>
</dl> <h3>utility mode options</h3>
<dl> 
<dt><b>-u</b> or <b>--incomplete-mpu-list</b></dt> 
<dd>Lists multipart incomplete objects uploaded to the specified bucket.</dd> 
<dt><b>--incomplete-mpu-abort</b> all or date format (default=&quot;24H&quot;)</dt> 
<dd>Delete the multipart incomplete object uploaded to the specified bucket. If &quot;all&quot; is specified for this option, all multipart incomplete objects will be deleted. If you specify no argument as an option, objects older than 24 hours (24H) will be deleted (This is the default value). You can specify an optional date format. It can be specified as year, month, day, hour, minute, second, and it is expressed as &quot;Y&quot;, &quot;M&quot;, &quot;D&quot;, &quot;h&quot;, &quot;m&quot;, &quot;s&quot; respectively. For example, &quot;1Y6M10D12h30m30s&quot;.</dd>
</dl> <h2>FUSE/MOUNT OPTIONS</h2>
<dl> 
<dt>Most of the generic mount options described in 'man mount' are supported (ro, rw, suid, nosuid, dev, nodev, exec, noexec, atime, noatime, sync, async, dirsync). Filesystems are mounted with '-onodev,nosuid' by default, which can only be overridden by a privileged user.</dt> 
 
<dt>There are many FUSE specific mount options that can be specified. e.g. allow_other. See the FUSE README for the full set.</dt> 

</dl> <h2>SERVER URL/REQUEST STYLE</h2>
<p>Be careful when specifying the server endpoint(URL).</p>
<dl> 
<dt>If your bucket name contains dots(&quot;.&quot;), you should use the path request style(using &quot;use_path_request_style&quot; option).</dt> 
 
<dt>Also, if you are using a server other than Amazon S3, you need to specify the endpoint with the &quot;url&quot; option. At that time, depending on the server you are using, you may have to specify the path request style(&quot;use_path_request_style&quot; option).</dt> 

</dl> <h2>LOCAL STORAGE CONSUMPTION</h2>
<dl> 
<dt>s3fs requires local caching for operation. You can enable a local cache with &quot;-o use_cache&quot; or s3fs uses temporary files to cache pending requests to s3.</dt> 
 
<dt>Apart from the requirements discussed below, it is recommended to keep enough cache resp. temporary storage to allow one copy each of all files open for reading and writing at any one time.</dt> 

</dl> <h3>Local cache with &quot;-o use_cache&quot;</h3>
<dl> 
<dt>s3fs automatically maintains a local cache of files. The cache folder is specified by the parameter of &quot;-o use_cache&quot;. It is only a local cache that can be deleted at any time. s3fs rebuilds it if necessary.</dt> 
 
<dt>Whenever s3fs needs to read or write a file on S3, it first creates the file in the cache directory and operates on it.</dt> 
 
<dt>The amount of local cache storage used can be indirectly controlled with &quot;-o ensure_diskfree&quot;.</dt> 

</dl> <h3>Without local cache</h3>
<dl> 
<dt>Since s3fs always requires some storage space for operation, it creates temporary files to store incoming write requests until the required s3 request size is reached and the segment has been uploaded. After that, this data is truncated in the temporary file to free up storage space.</dt> 
 
<dt>Per file you need at least twice the part size (default 5MB or &quot;-o multipart_size&quot;) for writing multipart requests or space for the whole file if single requests are enabled (&quot;-o nomultipart&quot;).</dt> 

</dl> <h2>PERFORMANCE CONSIDERATIONS</h2>
<dl> 
<dt>This section discusses settings to improve s3fs performance.</dt> 
 
<dt>In most cases, backend performance cannot be controlled and is therefore not part of this discussion.</dt> 
 
<dt>Details of the local storage usage is discussed in &quot;LOCAL STORAGE CONSUMPTION&quot;.</dt> 

</dl> <h3>CPU and Memory Consumption</h3>
<dl> 
<dt>s3fs is a multi-threaded application. Depending on the workload it may use multiple CPUs and a certain amount of memory. You can monitor the CPU and memory consumption with the &quot;top&quot; utility.</dt> 

</dl> <h3>Performance of S3 requests</h3>
<dl> 
<dt>s3fs provides several options (e.g. &quot;max_thread_count&quot; option) to control behaviour and thus indirectly the performance. The possible combinations of these options in conjunction with the various S3 backends are so varied that there is no individual recommendation other than the default values. Improved individual settings can be found by testing and measuring.</dt> 
 
<dt>The two options &quot;Enable negative cache&quot; (&quot;-o enable_negative_cache&quot;) and &quot;Disable support of alternative directory names&quot; (&quot;-o notsup_compat_dir&quot;) can be used to control shared access to the same bucket by different applications:</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>Enable negative cache (&quot;-o enable_negative_cache&quot;)</dd>
</dl> <dl> 
<dt>If a bucket is used exclusively by an s3fs instance, you can enable the cache for non-existent files and directories with &quot;-o enable_negative_cache&quot;. This eliminates repeated requests to check the existence of an object, saving time and possibly money.</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Enable support of alternative directory names (&quot;-o compat_dir&quot;)</dd>
</dl> <dl> 
<dt>s3fs recognizes &quot;dir/&quot; objects as directories. Clients other than s3fs may use &quot;dir&quot;, &quot;dir_$folder$&quot; objects as directories, or directory objects may not exist. In order for s3fs to recognize these as directories, you can specify the &quot;compat_dir&quot; option.</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Completion of file and directory information (&quot;-o complement_stat&quot;)</dd>
</dl> <dl> 
<dt>s3fs uses the &quot;x-amz-meta-mode header&quot; to determine if an object is a file or a directory. For this reason, objects that do not have the &quot;x-amz-meta-mode header&quot; may not produce the expected results(The directory cannot be displayed, etc.). By specifying the &quot;complement_stat&quot; option, s3fs can automatically complete this missing attribute information, and you can get the expected results.</dt> 

</dl> <h2>NOTES</h2>
<dl> 
<dt>The maximum size of objects that s3fs can handle depends on Amazon S3. For example, up to 5 GB when using single PUT API. And up to 5 TB is supported when Multipart Upload API is used.</dt> 
 
<dt>s3fs leverages /etc/mime.types to &quot;guess&quot; the &quot;correct&quot; content-type based on file name extension. This means that you can copy a website to S3 and serve it up directly from S3 with correct content-types!</dt> 

</dl> <h2>SEE ALSO</h2>
<p>fuse(8), <a href="/docs/linux/man/8-mount/">mount</a>(8), <a href="/docs/linux/man/1-fusermount/">fusermount</a>(1), <a href="/docs/linux/man/5-fstab/">fstab</a>(5)</p> <h2>BUGS</h2>
<p>Due to S3's &quot;eventual consistency&quot; limitations, file creation can and will occasionally fail. Even after a successful create, subsequent reads can fail for an indeterminate time, even after one or more successful reads. Create and read enough files and you will eventually encounter this failure. This is not a flaw in s3fs and it is not something a FUSE wrapper like s3fs can work around. The retries option does not address this issue. Your application must either tolerate or compensate for these failures, for example by retrying creates or reads.</p> <h2>AUTHOR</h2>
<p>s3fs has been written by Randy Rizun &lt;rrizun@gmail.com&gt;.</p>
