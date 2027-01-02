---
title: "barman-cloud-wal-restore(1)"
name: "barman-cloud-wal-restore"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cloud-wal-restore/"
description: "barman-cloud-wal-restore – Barman-cloud Commands"
---

<p>barman-cloud-wal-restore – Barman-cloud Commands</p>
<p><b>Synopsis</b></p> 
<pre>barman-cloud-wal-restore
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
                [ { --azure-credential | --credential } { azure-cli | managed-identity
                  | default } ]
                [ --no-partial ]
                [ { -p, --parallel } PARALLEL ]
                [ --spool-dir SPOOL_DIR ]
                SOURCE_URL SERVER_NAME WAL_NAME WAL_DEST
</pre>
<p><b>Description</b></p>
<p>The <b>barman-cloud-wal-restore</b> script functions as the <b>restore_command</b> for retrieving WAL files from cloud storage and placing them directly into a Postgres standby server, bypassing the Barman server.</p>
<p>This script is used to download WAL files that were previously archived with the <b>barman-cloud-wal-archive</b> command. Disable automatic download of <b>.partial</b> files by calling <b>--no-partial</b> option.</p>
<p><b>Note:</b></p> <p>Partial WAL files (with a <b>.partial</b> suffix) can appear in the object store when a standby server is archiving WAL segments and is then promoted to primary. At the moment of promotion, the in-progress WAL segment has not been completed yet, so Postgres archives it as a <b>.partial</b> file before switching to a new timeline. These files represent an incomplete segment and are not suitable for crash recovery on their own.</p><p>In most cases, downloading <b>.partial</b> files during WAL restore is harmless, because Postgres knows how to handle them correctly. However, when running <b>barman-cloud-wal-restore</b> on a cluster that has experienced a promotion, the <b>restore_command</b> may retrieve a <b>.partial</b> (after renaming it without the suffix) file where a complete WAL is expected.</p>
<p>Use <b>--no-partial</b> to suppress the download of <b>.partial</b> files in this scenario, which will cause <b>restore_command</b> to signal to Postgres that the WAL is not available, prompting it to switch to the correct timeline via a timeline history file (<b>.history</b>) instead.</p>
<p><b>Important:</b></p> <p>On the target Postgres node, when <b>pg_wal</b> and the spool directory are on the same filesystem, files are moved via renaming, which is faster than copying and deleting. This speeds up serving WAL files significantly. If the directories are on different filesystems, the process still involves copying and deleting, so there's no performance gain in that case.</p><p><b>Note:</b></p> <p>For GCP, only authentication with <b>GOOGLE_APPLICATION_CREDENTIALS</b> env is supported. To use an alternative GCP universe (e.g. S3NS/T-Systems), set the <b>GOOGLE_CLOUD_UNIVERSE_DOMAIN</b> environment variable to the desired universe domain.</p><p><b>Parameters</b></p> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server that will have WALs restored.</dd> 
<dt><b><b>SOURCE_URL</b></b></dt> 
<dd>URL of the cloud source, such as a bucket in AWS S3. For example: <b>s3://bucket/path/to/folder</b>.</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>The value of the '%f' keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>WAL_DEST</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>restore_command</b>).</dd> 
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
<dt><b><b>--no-partial</b></b></dt> 
<dd>Do not download partial WAL files</dd> 
<dt><b><b>-p</b> / <b>--parallel</b></b></dt> 
<dd>Specifies the number of WAL files to fetch in parallel. Default is <b>0</b> (disabled). When set to a value greater than <b>1</b>, fetches the requested WAL file along with the next <b>N - 1</b> files simultaneously. The additional files are staged in a local spool directory (see <b>--spool-dir</b>) so that subsequent restore requests can be served immediately from local storage.</dd> 
<dt><b><b>--spool-dir</b></b></dt> 
<dd>Directory used for staging extra WALs fetched when using <b>--parallel</b>. Default is <b>/var/tmp/walrestore</b>.</dd>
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
</dl><p><b>Extra options for the Azure cloud provider</b></p> <dl> 
<dt><b><b>--azure-credential / --credential</b></b></dt> 
<dd>Optionally specify the type of credential to use when authenticating with Azure. If omitted then Azure Blob Storage credentials will be obtained from the environment and the default Azure authentication flow will be used for authenticating with all other Azure services. If no credentials can be found in the environment then the default Azure authentication flow will also be used for Azure Blob Storage. <p>Allowed options are:</p> </dd>
</dl> <ul> <li><b>azure-cli</b>.</li> <li><b>managed-identity</b>.</li> <li><b>default</b>.</li>
</ul>
<h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
