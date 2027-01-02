---
title: "barman-cloud-restore(1)"
name: "barman-cloud-restore"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-restore/"
description: "barman-cloud-restore – Barman-cloud Commands"
---

<p>barman-cloud-restore – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-restore
                [ { -V | --version } ]
                [ --help ]
                [ { { -v | --verbose } | { -q | --quiet } } ]
                [ { -t | --test } ]
                [ --cloud-provider { aws-s3 | azure-blob-storage | google-cloud-storage } ]
                [ --endpoint-url ENDPOINT_URL ]
                [ --addressing-style { auto | virtual | path } ]
                [ { -P | --aws-profile } AWS_PROFILE ]
                [ --profile AWS_PROFILE ]
                [ --read-timeout READ_TIMEOUT ]
                [ { --azure-credential | --credential } { azure-cli | managed-identity | default } ]
                [ --snapshot-recovery-instance SNAPSHOT_RECOVERY_INSTANCE ]
                [ --snapshot-recovery-zone GCP_ZONE ]
                [ --aws-region AWS_REGION ]
                [ --gcp-zone GCP_ZONE ]
                [ --azure-resource-group AZURE_RESOURCE_GROUP ]
                [ --tablespace NAME:LOCATION [ --tablespace NAME:LOCATION ... ] ]
                [ --target-lsn LSN ]
                [ --target-time TIMESTAMP ]
                [ --target-tli TLI ]
                SOURCE_URL SERVER_NAME BACKUP_ID RECOVERY_DESTINATION
</pre>
<p><b>Description</b></p>
<p>Use this script to restore a backup directly from cloud storage that was created with the <b>barman-cloud-backup</b> command. Additionally, this script can prepare for recovery from a snapshot backup by verifying that attached disks were cloned from the correct snapshots and by downloading the backup label from object storage.</p>
<p>This command does not automatically prepare Postgres for recovery. You must manually manage any PITR options, custom <b>restore_command</b> values, signal files, or required WAL files to ensure Postgres starts, either manually or using external tools.</p>
<p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server that holds the backup to be restored.</dd> 
<dt><b><b>SOURCE_URL</b></b></dt> 
<dd>URL of the cloud source, such as a bucket in AWS S3. For example: <b>s3://bucket/path/to/folder</b>.</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>The ID of the backup to be restored. You can use a shortcut instead of the backup ID. Besides that, you can use <b>auto</b> to have Barman automatically find the most suitable backup for the restore operation.</dd> 
<dt><b><b>RECOVERY_DESTINATION</b></b></dt> 
<dd>The path to a directory for recovery.</dd> 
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
<dt><b><b>--snapshot-recovery-instance</b></b></dt> 
<dd>Instance where the disks recovered from the snapshots are attached.</dd> 
<dt><b><b>--tablespace</b></b></dt> 
<dd>Tablespace relocation rule.</dd> 
<dt><b><b>--target-lsn</b></b></dt> 
<dd>The recovery target lsn, e.g., <b>3/64000000</b>.</dd> 
<dt><b><b>--target-time</b></b></dt> 
<dd>The recovery target timestamp with or without timezone, in the format <b>%Y-%m-%d %H:%M:%S</b>.</dd> 
<dt><b><b>--target-tli</b></b></dt> 
<dd>The recovery target timeline.</dd>
</dl><p><b>Extra options for the AWS cloud provider</b></p> <dl> 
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
<dt><b><b>--aws-region</b></b></dt> 
<dd>The name of the AWS region containing the EC2 VM and storage volumes defined by the <b>--snapshot-instance</b> and <b>--snapshot-disk</b> arguments.</dd>
</dl><p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<dl> 
<dt><b><b>--azure-resource-group</b></b></dt> 
<dd>The name of the Azure resource group to which the compute instance and disks defined by the <b>--snapshot-instance</b> and <b>--snapshot-disk</b> arguments belong.</dd>
</dl><p><b>Extra options for GCP cloud provider</b></p> <dl> 
<dt><b><b>--gcp-zone</b></b></dt> 
<dd>Zone of the disks from which snapshots should be taken.</dd> 
<dt><b><b>--snapshot-recovery-zone</b> (deprecated)</b></dt> 
<dd>Zone containing the instance and disks for the snapshot recovery - replaced by <b>--gcp-zone</b>.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
