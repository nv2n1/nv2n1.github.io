---
title: "barman-cloud-backup-delete(1)"
name: "barman-cloud-backup-delete"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-backup-delete/"
description: "barman-cloud-backup-delete – Barman-cloud Commands"
---

<p>barman-cloud-backup-delete – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-backup-delete
                [ { -V | --version } ]
                [ --help ]
                [ { { -v | --verbose } | { -q | --quiet } } ]
                [ { -t | --test } ]
                [ --cloud-provider { aws-s3 | azure-blob-storage | google-cloud-storage } ]
                [ --endpoint-url ENDPOINT_URL ]
                [ --addressing-style { auto | virtual | path } ]
                [ { -r | --retention-policy } RETENTION_POLICY ]
                [ { -m | --minimum-redundancy } MINIMUM_REDUNDANCY ]
                [ { -b | --backup-id } BACKUP_ID]
                [ --dry-run ]
                [ --check-object-lock ]
                [ { -P | --aws-profile } AWS_PROFILE ]
                [ --profile AWS_PROFILE ]
                [ --read-timeout READ_TIMEOUT ]
                [ { --azure-credential | --credential } { azure-cli | managed-identity | default } ]
                [--batch-size DELETE_BATCH_SIZE]
                SOURCE_URL SERVER_NAME
</pre>
<p><b>Description</b></p>
<p>The <b>barman-cloud-backup-delete</b> script is used to delete one or more backups created with the <b>barman-cloud-backup</b> command from cloud storage and to remove the associated WAL files.</p>
<p>Backups can be specified for deletion either by their backup ID (as obtained from <b>barman-cloud-backup-list</b>) or by a retention policy. Retention policies mirror those used by the Barman server, deleting all backups that are not required to meet the specified policy. When a backup is deleted, any unused WAL files associated with that backup are also removed.</p>
<p>WALs are considered unused if:</p> <ul> <li>The WALs predate the begin_wal value of the oldest remaining backup.</li> <li>The WALs are not required by any archival backups stored in the cloud.</li>
</ul><p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Important:</b></p> <p>Each backup deletion involves three separate requests to the cloud provider: one for the backup files, one for the <b>backup.info</b> file, and one for the associated WALs. Deleting by retention policy may result in a high volume of delete requests if a large number of backups are accumulated in cloud storage.</p><p><b>Important:</b></p> <p>Starting with AWS boto3 1.36, the behavior of <b>Data Integrity Protection checks</b> has changed. Some methods used by Barman no longer require the <b>Content-MD5</b> header.</p><p>This means that <b>S3-compatible storage providers that have not updated their</b> <b>server-side code may fail</b> when used with newer boto3 versions. For example, MinIO addressed this change shortly after the boto3 1.36 announcement.</p>
<p>If you are using MinIO, you <b>must upgrade</b> to the latest release (or at least <b>RELEASE.2025-02-03T21-03-04Z</b> or newer) to ensure compatibility and avoid failures.</p>
<p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server that holds the backup to be deleted.</dd> 
<dt><b><b>SOURCE_URL</b></b></dt> 
<dd>URL of the cloud source, such as a bucket in AWS S3. For example: <b>s3://bucket/path/to/folder</b>.</dd> 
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
<dt><b><b>-b</b> / <b>--backup-id</b></b></dt> 
<dd>ID of the backup to be deleted. You can use a shortcut instead of the backup ID.</dd> 
<dt><b><b>-m</b> / <b>--minimum-redundancy</b></b></dt> 
<dd>The minimum number of backups that should always be available.</dd> 
<dt><b><b>-r</b> / <b>--retention-policy</b></b></dt> 
<dd>If specified, delete all backups eligible for deletion according to the supplied retention policy. <p>Syntax: <b>REDUNDANCY value | RECOVERY WINDOW OF value { DAYS | WEEKS | MONTHS }</b></p> </dd> 
<dt><b><b>--batch-size</b></b></dt> 
<dd>The maximum number of objects to be deleted in a single request to the cloud provider. If unset then the maximum allowed batch size for the specified cloud provider will be used (<b>1000</b> for aws-s3, <b>256</b> for azure-blob-storage and <b>100</b> for google-cloud-storage).</dd> 
<dt><b><b>--dry-run</b></b></dt> 
<dd>Find the objects which need to be deleted but do not delete them.</dd>
</dl><p><b>Extra options for the AWS cloud provider</b></p> <dl> 
<dt><b><b>--check-object-lock</b></b></dt> 
<dd>Check whether backup files are protected by S3 Object Lock before attempting deletion. Enable this when your S3 bucket has Object Lock configured and you want to ensure deletion operations respect object-level retention policies. If any base backup file is locked (either by an active retention period or legal hold), the deletion is aborted with an error. <p>For performance reasons, lock checks are only performed for base backup files, since once the base backup is removed, the corresponding WAL files are no longer useful. Note that this check requires one request per file to check the lock status, which may increase deletion time for backups with many files. This feature is only available for AWS S3-compatible object stores and it also requires the <b>s3:GetObjectRetention</b> and <b>s3:GetObjectLegalHold</b> IAM permissions.</p> </dd> 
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
</dl><p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
