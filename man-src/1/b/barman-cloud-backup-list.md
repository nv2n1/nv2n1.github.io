---
title: "barman-cloud-backup-list(1)"
name: "barman-cloud-backup-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-backup-list/"
description: "barman-cloud-backup-list – Barman-cloud Commands"
---

<p>barman-cloud-backup-list – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-backup-list
                [ { -V | --version } ]
                [ --help ]
                [ { { -v | --verbose } | { -q | --quiet } } ]
                [ { -t | --test } ]
                [ --cloud-provider { aws-s3 | azure-blob-storage | google-cloud-storage } ]
                [ --endpoint-url ENDPOINT_URL ]
                [ { -P | --aws-profile } AWS_PROFILE ]
                [ --profile AWS_PROFILE ]
                [ --read-timeout READ_TIMEOUT ]
                [ --addressing-style { auto | virtual | path } ]
                [ { --azure-credential | --credential } { azure-cli | managed-identity | default } ]
                [ --format FORMAT ]
                SOURCE_URL SERVER_NAME
</pre>
<p><b>Description</b></p>
<p>This script lists backups stored in the cloud that were created using the <b>barman-cloud-backup</b> command.</p>
<p>Backups in any state are included in the listing. Completed backups (status <b>DONE</b>) show their end time and, where applicable, their archival keep target (e.g. <b>KEEP:FULL</b>). In-progress or failed backups show their status (e.g. <b>STARTED</b>) in the <i>Archival Status</i> column and an empty <i>End Time</i>.</p>
<p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server that holds the backup to be listed.</dd> 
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
<dt><b><b>--format</b></b></dt> 
<dd>Output format (<b>console</b> or <b>json</b>). Default <b>console</b>.</dd>
</dl><p><b>Extra options for the AWS cloud provider</b></p> <dl> 
<dt><b><b>--endpoint-url</b></b></dt> 
<dd>Override default S3 endpoint URL with the given one.</dd> 
<dt><b><b>-P</b> / <b>--aws-profile</b></b></dt> 
<dd>Profile name (e.g. <b>INI</b> section in AWS credentials file).</dd> 
<dt><b><b>--profile</b> (deprecated)</b></dt> 
<dd>Profile name (e.g. <b>INI</b> section in AWS credentials file) - replaced by <b>--aws-profile</b>.</dd> 
<dt><b><b>--read-timeout</b></b></dt> 
<dd>The time in seconds until a timeout is raised when waiting to read from a connection (defaults to <b>60</b> seconds).</dd> 
<dt><b><b>--addressing-style</b></b></dt> 
<dd>The S3 addressing style to use when connecting to S3-compatible cloud storage. This option is useful when using custom S3 endpoints (such as MinIO) that may require a specific addressing style. <p>Allowed options:</p> </dd>
</dl> <ul> <li><b>auto</b> (default): Uses the addressing style determined by the boto3 library.</li> <li><b>virtual</b>: Uses virtual-hosted-style addressing (bucket-name.s3.amazonaws.com).</li> <li><b>path</b>: Uses path-style addressing (s3.amazonaws.com/bucket-name).</li>
</ul>
<p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
