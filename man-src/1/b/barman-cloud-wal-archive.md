---
title: "barman-cloud-wal-archive(1)"
name: "barman-cloud-wal-archive"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-wal-archive/"
description: "barman-cloud-wal-archive – Barman-cloud Commands"
---

<p>barman-cloud-wal-archive – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-wal-archive
                [ { -V | --version } ]
                [ --help ]
                [ { { -v | --verbose } | { -q | --quiet } } ]
                [ { -t | --test } ]
                [ --cloud-provider { aws-s3 | azure-blob-storage | google-cloud-storage } ]
                [ { { -z | --gzip } | { -j | --bzip2 } | --xz | --snappy | --zstd | --lz4 } ]
                [ --compression-level COMPRESSION_LEVEL ]
                [ --tag KEY,VALUE [ --tag KEY,VALUE ... ] ]
                [ --history-tag KEY,VALUE [ --history-tag KEY,VALUE ... ] ]
                [ --endpoint-url ENDPOINT_URL ]
                [ --addressing-style { auto | virtual | path } ]
                [ { -P | --aws-profile } AWS_PROFILE ]
                [ --profile AWS_PROFILE ]
                [ --read-timeout READ_TIMEOUT ]
                [ { -e | --encryption } ENCRYPTION ]
                [ --sse-kms-key-id SSE_KMS_KEY_ID ]
                [ { --azure-credential | --credential } { azure-cli | managed-identity |
                  default } ]
                [ --encryption-scope ENCRYPTION_SCOPE ]
                [ --max-block-size MAX_BLOCK_SIZE ]
                [ --max-concurrency MAX_CONCURRENCY ]
                [ --max-single-put-size MAX_SINGLE_PUT_SIZE ]
                [ --kms-key-name KMS_KEY_NAME ]
                DESTINATION_URL SERVER_NAME [ WAL_PATH ]
</pre>
<p><b>Description</b></p>
<p>The <b>barman-cloud-wal-archive</b> command is designed to be used in the <b>archive_command</b> of a Postgres server to directly ship WAL files to cloud storage.</p>
<p><b>Note:</b></p> <p>If you are using Python 2 or unsupported versions of Python 3, avoid using the compression options <b>--gzip</b> or <b>--bzip2</b>. The script cannot restore gzip-compressed WALs on Python &lt; 3.2 or bzip2-compressed WALs on Python &lt; 3.3.</p><p>This script enables the direct transfer of WAL files to cloud storage, bypassing the Barman server. Additionally, it can be utilized as a hook script for WAL archiving (pre_archive_retry_script).</p>
<p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server that will have the WALs archived.</dd> 
<dt><b><b>DESTINATION_URL</b></b></dt> 
<dd>URL of the cloud destination, such as a bucket in AWS S3. For example: <b>s3://bucket/path/to/folder</b>.</dd> 
<dt><b><b>WAL_PATH</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>archive_command</b>).</dd> 
<dt><b><b>-V</b> / <b>--version</b></b></dt> 
<dd>Show version and exit.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>show this help message and exit.</dd> 
<dt><b><b>-v</b> / <b>--verbose</b></b></dt> 
<dd>Increase output verbosity (e.g., <b>-vv</b> is more than <b>-v</b>).</dd> 
<dt><b><b>-q</b> / <b>--quiet</b></b></dt> 
<dd>Decrease output verbosity (e.g., <b>-qq</b> is less than <b>-q</b>).</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test cloud connectivity and exit.</dd> 
<dt><b><b>--cloud-provider</b></b></dt> 
<dd>The cloud provider to use as a storage backend. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>aws-s3</b>.</li> <li><b>azure-blob-storage</b>.</li> <li><b>google-cloud-storage</b>.</li>
</ul>
<dl> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>gzip-compress the WAL while uploading to the cloud.</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>bzip2-compress the WAL while uploading to the cloud.</dd> 
<dt><b><b>--xz</b></b></dt> 
<dd>xz-compress the WAL while uploading to the cloud.</dd> 
<dt><b><b>--snappy</b></b></dt> 
<dd>snappy-compress the WAL while uploading to the cloud (requires the <b>python-snappy</b> Python library to be installed).</dd> 
<dt><b><b>--zstd</b></b></dt> 
<dd>zstd-compress the WAL while uploading to the cloud (requires the <b>zstandard</b> Python library to be installed).</dd> 
<dt><b><b>--lz4</b></b></dt> 
<dd>lz4-compress the WAL while uploading to the cloud (requires the <b>lz4</b> Python library to be installed).</dd> 
<dt><b><b>--compression-level</b></b></dt> 
<dd>A compression level to be used by the selected compression algorithm. Valid values are integers within the supported range of the chosen algorithm or one of the predefined labels: <b>low</b>, <b>medium</b>, and <b>high</b>. The range of each algorithm as well as what level each predefined label maps to can be found in compression_level.</dd> 
<dt><b><b>--tag</b></b></dt> 
<dd>Tag to be added to archived WAL files in cloud storage.</dd> 
<dt><b><b>--tags</b></b></dt> 
<dd>Tag to be added to archived WAL files in cloud storage.</dd>
</dl><p><b>Note:</b></p> <p>If you are using <b>--tags</b> before positional arguments, you must insert <b>--</b> after it to indicate the end of optional arguments. This tells the parser to treat everything after <b>--</b> as positional arguments. Without the <b>--</b>, Barman may misinterpret positional arguments as values for the last option.</p><p>Deprecated since version 3.15: <b>--tags</b> is deprecated. Use <b>--tag</b> instead.</p>
 <dl> 
<dt><b><b>--history-tag</b></b></dt> 
<dd>Tag to be added to archived history files in cloud storage.</dd> 
<dt><b><b>--history-tags</b></b></dt> 
<dd>Tags to be added to archived history files in cloud storage.</dd>
</dl><p><b>Note:</b></p> <p>If you are using <b>--history-tags</b> before positional arguments, you must insert <b>--</b> after it to indicate the end of optional arguments. This tells the parser to treat everything after <b>--</b> as positional arguments. Without the <b>--</b>, Barman may misinterpret positional arguments as values for the last option.</p><p>Deprecated since version 3.15: <b>--history-tags</b> is deprecated. Use <b>--history-tag</b> instead.</p>

<p><b>Extra options for the AWS cloud provider</b></p> <dl> 
<dt><b><b>--endpoint-url</b></b></dt> 
<dd>Override default S3 endpoint URL with the given one.</dd> 
<dt><b><b>--addressing-style</b></b></dt> 
<dd>The addressing style to use for S3 requests. This is useful when connecting to S3-compatible services that require a specific addressing style. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>auto</b> (default): Uses the addressing style determined by the underlying library.</li> <li><b>virtual</b>: Uses virtual-hosted style addressing (e.g., bucket-name.s3.amazonaws.com).</li> <li><b>path</b>: Uses path-style addressing (e.g., s3.amazonaws.com/bucket-name).</li>
</ul>
<dl> 
<dt><b><b>-P</b> / <b>--aws-profile</b></b></dt> 
<dd>Profile name (e.g. <b>INI</b> section in AWS credentials file).</dd> 
<dt><b><b>--profile</b> (deprecated)</b></dt> 
<dd>Profile name (e.g. <b>INI</b> section in AWS credentials file) - replaced by <b>--aws-profile</b>.</dd> 
<dt><b><b>--read-timeout</b></b></dt> 
<dd>The time in seconds until a timeout is raised when waiting to read from a connection (defaults to <b>60</b> seconds).</dd> 
<dt><b><b>-e</b> / <b>--encryption</b></b></dt> 
<dd>The encryption algorithm used when storing the uploaded data in S3. <p>Allowed options:</p> </dd>
</dl> <ul> <li><b>AES256</b>.</li> <li><b>aws:kms</b>.</li>
</ul>
<dl> 
<dt><b><b>--sse-kms-key-id</b></b></dt> 
<dd>The AWS KMS key ID that should be used for encrypting the uploaded data in S3. Can be specified using the key ID on its own or using the full ARN for the key. Only allowed if <b>-e</b> / <b>--encryption</b> is set to <b>aws:kms</b>.</dd>
</dl><p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<dl> 
<dt><b><b>--encryption-scope</b></b></dt> 
<dd>The name of an encryption scope defined in the Azure Blob Storage service which is to be used to encrypt the data in Azure.</dd> 
<dt><b><b>--max-block-size</b></b></dt> 
<dd>The chunk size to be used when uploading an object via the concurrent chunk method (default: <b>4MB</b>).</dd> 
<dt><b><b>--max-concurrency</b></b></dt> 
<dd>The maximum number of chunks to be uploaded concurrently (default: <b>1</b>).</dd> 
<dt><b><b>--max-single-put-size</b></b></dt> 
<dd>Maximum size for which the Azure client will upload an object in a single request (default: <b>64MB</b>). If this is set lower than the Postgres WAL segment size after any applied compression then the concurrent chunk upload method for WAL archiving will be used.</dd>
</dl><p><b>Extra options for GCP cloud provider</b></p> <dl> 
<dt><b><b>--kms-key-name</b></b></dt> 
<dd>The name of the GCP KMS key which should be used for encrypting the uploaded data in GCS.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
