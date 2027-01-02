---
title: "barman-cloud-backup(1)"
name: "barman-cloud-backup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-backup/"
description: "barman-cloud-backup – Barman-cloud Commands"
---

<p>barman-cloud-backup – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-backup
                [ { -V | --version } ]
                [ --help ]
                [ { { -v | --verbose } | { -q | --quiet } } ]
                [ { -t | --test } ]
                [ --cloud-provider { aws-s3 | azure-blob-storage | google-cloud-storage } ]
                [ { { -z | --gzip } | { -j | --bzip2 } | --snappy | --lz4 } ]
                [ { -h | --host } HOST ]
                [ { -p | --port } PORT ]
                [ { -U | --user } USER ]
                [ { -d | --dbname } DBNAME ]
                [ { -n | --name } BACKUP_NAME ]
                [ { -J | --jobs } JOBS ]
                [ { -S | --max-archive-size } MAX_ARCHIVE_SIZE ]
                [ --immediate-checkpoint ]
                [ --min-chunk-size MIN_CHUNK_SIZE ]
                [ --max-bandwidth MAX_BANDWIDTH ]
                [ --snapshot-instance SNAPSHOT_INSTANCE ]
                [ --snapshot-disk NAME [ --snapshot-disk NAME ... ] ]
                [ --snapshot-zone GCP_ZONE ]
                [ -snapshot-gcp-project GCP_PROJECT ]
                [ --tag KEY,VALUE [ --tag KEY,VALUE ... ] ]
                [ --endpoint-url ENDPOINT_URL ]
                [ --addressing-style { auto | virtual | path } ]
                [ { -P | --aws-profile } AWS_PROFILE ]
                [ --profile AWS_PROFILE ]
                [ --read-timeout READ_TIMEOUT ]
                [ { -e | --encryption } { AES256 | aws:kms } ]
                [ --sse-kms-key-id SSE_KMS_KEY_ID ]
                [ --aws-region AWS_REGION ]
                [ --aws-await-snapshots-timeout AWS_AWAIT_SNAPSHOTS_TIMEOUT ]
                [ --aws-snapshot-lock-mode { compliance | governance } ]
                [ --aws-snapshot-lock-duration DAYS ]
                [ --aws-snapshot-lock-cool-off-period HOURS ]
                [ --aws-snapshot-lock-expiration-date DATETIME ]
                [ { --azure-credential | --credential } { azure-cli | managed-identity | default } ]
                [ --encryption-scope ENCRYPTION_SCOPE ]
                [ --azure-subscription-id AZURE_SUBSCRIPTION_ID ]
                [ --azure-resource-group AZURE_RESOURCE_GROUP ]
                [ --gcp-project GCP_PROJECT ]
                [ --kms-key-name KMS_KEY_NAME ]
                [ --gcp-zone GCP_ZONE ]
                DESTINATION_URL SERVER_NAME
</pre>
<p><b>Description</b></p>
<p>The <b>barman-cloud-backup</b> script is used to create a local backup of a Postgres server and transfer it to a supported cloud provider, bypassing the Barman server. It can also be utilized as a hook script for copying Barman backups from the Barman server to one of the supported clouds (post_backup_retry_script).</p>
<p>This script requires read access to PGDATA and tablespaces, typically run as the postgres user. When used on a Barman server, it requires read access to the directory where Barman backups are stored. If <b>--snapshot-</b> arguments are used and snapshots are supported by the selected cloud provider, the backup will be performed using snapshots of the specified disks (<b>--snapshot-disk</b>). The backup label and metadata will also be uploaded to the cloud.</p>
<p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Important:</b></p> <p>The cloud upload may fail if any file larger than the configured <b>--max-archive-size</b> is present in the data directory or tablespaces. However, Postgres files up to <b>1GB</b> are always allowed, regardless of the <b>--max-archive-size</b> setting.</p><p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server to be backed up.</dd> 
<dt><b><b>DESTINATION_URL</b></b></dt> 
<dd>URL of the cloud destination, such as a bucket in AWS S3. For example: <b>s3://bucket/path/to/folder</b>.</dd> 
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
<dd>The cloud provider to use as a storage backend. <p>Allowed options:</p> </dd>
</dl> <ul> <li><b>aws-s3</b>.</li> <li><b>azure-blob-storage</b>.</li> <li><b>google-cloud-storage</b>.</li>
</ul>
<dl> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>gzip-compress the backup while uploading to the cloud (should not be used with python &lt; 3.2).</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>bzip2-compress the backup while uploading to the cloud (should not be used with python &lt; 3.3).</dd> 
<dt><b><b>--snappy</b></b></dt> 
<dd>snappy-compress the backup while uploading to the cloud (requires optional <b>python-snappy</b> library).</dd> 
<dt><b><b>--lz4</b></b></dt> 
<dd>lz4-compress the backup while uploading to the cloud (requires optional <b>lz4</b> Python library).</dd> 
<dt><b><b>-h</b> / <b>--host</b></b></dt> 
<dd>Host or Unix socket for Postgres connection (default: libpq settings).</dd> 
<dt><b><b>-p</b> / <b>--port</b></b></dt> 
<dd>Port for Postgres connection (default: libpq settings).</dd> 
<dt><b><b>-U</b> / <b>--user</b></b></dt> 
<dd>User name for Postgres connection (default: libpq settings).</dd> 
<dt><b><b>-d</b> / <b>--dbname</b></b></dt> 
<dd>Database name or conninfo string for Postgres connection (default: &quot;postgres&quot;).</dd> 
<dt><b><b>-n</b> / <b>--name</b></b></dt> 
<dd>A name which can be used to reference this backup in commands such as <b>barman-cloud-restore</b> and <b>barman-cloud-backup-delete</b>.</dd> 
<dt><b><b>-J</b> / <b>--jobs</b></b></dt> 
<dd>Number of subprocesses to upload data to cloud storage (default: <b>2</b>).</dd> 
<dt><b><b>-S</b> / <b>--max-archive-size</b></b></dt> 
<dd>Maximum size of an archive when uploading to cloud storage (default: <b>100GB</b>).</dd> 
<dt><b><b>--immediate-checkpoint</b></b></dt> 
<dd>Forces the initial checkpoint to be done as quickly as possible.</dd> 
<dt><b><b>--min-chunk-size</b></b></dt> 
<dd>Minimum size of an individual chunk when uploading to cloud storage (default: <b>5MB</b> for <b>aws-s3</b>, <b>64KB</b> for <b>azure-blob-storage</b>, not applicable for <b>google-cloud-storage</b>).</dd> 
<dt><b><b>--max-bandwidth</b></b></dt> 
<dd>The maximum amount of data to be uploaded per second when backing up to object storages (default: <b>0</b> - no limit).</dd> 
<dt><b><b>--snapshot-instance</b></b></dt> 
<dd>Instance where the disks to be backed up as snapshots are attached.</dd> 
<dt><b><b>--snapshot-disk</b></b></dt> 
<dd>Name of a disk from which snapshots should be taken.</dd> 
<dt><b><b>--tag</b></b></dt> 
<dd>Tag to be added to all uploaded files in cloud storage, and/or to snapshots created, if snapshots are used.</dd> 
<dt><b><b>--tags</b></b></dt> 
<dd>Tags to be added to all uploaded files in cloud storage, and/or to snapshots created, if snapshots are used.</dd>
</dl><p><b>Note:</b></p> <p>If you are using <b>--tags</b> before positional arguments, you must insert <b>--</b> after it to indicate the end of optional arguments. This tells the parser to treat everything after <b>--</b> as positional arguments. Without the <b>--</b>, Barman may misinterpret positional arguments as values for the last option.</p><p>Deprecated since version 3.15: <b>--tags</b> is deprecated. Use <b>--tag</b> instead.</p>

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
<dt><b><b>--aws-region</b></b></dt> 
<dd>The name of the AWS region containing the EC2 VM and storage volumes defined by the <b>--snapshot-instance</b> and <b>--snapshot-disk</b> arguments.</dd> 
<dt><b><b>--aws-await-snapshots-timeout</b></b></dt> 
<dd>The length of time in seconds to wait for snapshots to be created in AWS before timing out (default: 3600 seconds).</dd> 
<dt><b><b>--aws-snapshot-lock-mode</b></b></dt> 
<dd>The lock mode for the snapshot. This is only valid if <b>--snapshot-instance</b> and <b>--snapshot-disk</b> are set. <p>Allowed options:</p> </dd>
</dl> <ul> <li><b>compliance</b>.</li> <li><b>governance</b>.</li>
</ul>
<dl> 
<dt><b><b>--aws-snapshot-lock-duration</b></b></dt> 
<dd>The lock duration is the period of time (in days) for which the snapshot is to remain locked, ranging from 1 to 36,500. Set either the lock duration or the expiration date (not both).</dd> 
<dt><b><b>--aws-snapshot-lock-cool-off-period</b></b></dt> 
<dd>The cooling-off period is an optional period of time (in hours) that you can specify when you lock a snapshot in <b>compliance</b> mode, ranging from 1 to 72.</dd> 
<dt><b><b>--aws-snapshot-lock-expiration-date</b></b></dt> 
<dd>The lock duration is determined by an expiration date in the future. It must be at least 1 day after the snapshot creation date and time, using the format <b>YYYY-MM-DDTHH:MM:SS.sssZ</b>. Set either the lock duration or the expiration date (not both).</dd>
</dl><p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<dl> 
<dt><b><b>--encryption-scope</b></b></dt> 
<dd>The name of an encryption scope defined in the Azure Blob Storage service which is to be used to encrypt the data in Azure.</dd> 
<dt><b><b>--azure-subscription-id</b></b></dt> 
<dd>The ID of the Azure subscription which owns the instance and storage volumes defined by the <b>--snapshot-instance</b> and <b>--snapshot-disk</b> arguments.</dd> 
<dt><b><b>--azure-resource-group</b></b></dt> 
<dd>The name of the Azure resource group to which the compute instance and disks defined by the <b>--snapshot-instance</b> and <b>--snapshot-disk</b> arguments belong.</dd>
</dl><p><b>Extra options for GCP cloud provider</b></p> <dl> 
<dt><b><b>--gcp-project</b></b></dt> 
<dd>GCP project under which disk snapshots should be stored.</dd> 
<dt><b><b>--snapshot-gcp-project</b> (deprecated)</b></dt> 
<dd>GCP project under which disk snapshots should be stored - replaced by <b>--gcp-project</b>.</dd> 
<dt><b><b>--kms-key-name</b></b></dt> 
<dd>The name of the GCP KMS key which should be used for encrypting the uploaded data in GCS.</dd> 
<dt><b><b>--gcp-zone</b></b></dt> 
<dd>Zone of the disks from which snapshots should be taken.</dd> 
<dt><b><b>--snapshot-zone</b> (deprecated)</b></dt> 
<dd>Zone of the disks from which snapshots should be taken - replaced by <b>--gcp-zone</b>.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
