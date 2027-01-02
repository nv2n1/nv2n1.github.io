---
title: "buildbox-run-bubblewrap(1)"
name: "buildbox-run-bubblewrap"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbox-run-bubblewrap/"
description: "buildbox-run-bubblewrap – buildbox-run-bubblewrap"
---

<p>buildbox-run-bubblewrap – buildbox-run-bubblewrap</p> <h2>DESCRIPTION</h2>
<p>usage: debian/buildbox/usr/bin/buildbox-run-bubblewrap [OPTIONS]</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit</dd> 
<dt><b>--action</b>=<i>PATH</i></dt> 
<dd>Path to read input Action from</dd> 
<dt><b>--action-result</b>=<i>PATH</i></dt> 
<dd>Path to write output ActionResult to</dd> 
<dt><b>--log-level</b>=<i>LEVEL</i></dt> 
<dd>(default: info) Log verbosity: trace/debug/info/warning/error</dd> 
<dt><b>--verbose</b></dt> 
<dd>Set log level to debug</dd> 
<dt><b>--digest-function</b></dt> 
<dd>Set digest function</dd> 
<dt><b>--log-directory</b>=<i>DIR</i></dt> 
<dd>Write logs to this directory with filenames: debian/buildbox/usr/bin/buildbox-run-bubblewrap.&lt;hostname&gt;.&lt;user name&gt;.log.&lt;severity level&gt;.&lt;date&gt;.&lt;time&gt;.&lt;pid&gt;</dd> 
<dt><b>--disable-localcas</b></dt> 
<dd>Do not use LocalCAS protocol methods</dd> 
<dt><b>--workspace-path</b>=<i>PATH</i></dt> 
<dd>Location on disk which runner will use as root when executing jobs</dd> 
<dt><b>--stdout-file</b>=<i>FILE</i></dt> 
<dd>File to redirect the command's stdout to</dd> 
<dt><b>--stderr-file</b>=<i>FILE</i></dt> 
<dd>File to redirect the command's stderr to</dd> 
<dt><b>--no-logs-capture</b></dt> 
<dd>Do not capture and upload the contents written to stdout and stderr</dd> 
<dt><b>--collect-execution-stats</b></dt> 
<dd>Gather `execution_stats.proto` metrics and attach the digest of the message in CAS to `ActionResult.execution_metadata.auxiliary_metadata`</dd> 
<dt><b>--validate-parameters</b></dt> 
<dd>Only check whether all the required parameters are being passed and that no unknown options are given. Exits with a status code containing the result (0 if successful).</dd> 
<dt><b>--post-action-command</b>=<i>COMMAND</i></dt> 
<dd>Command to run after the action is done. It can take one parameter which is the path to the staged directory. These commands are blocking if <b>--disable-localcas</b> is set.</dd> 
<dt><b>--output-bypass-local-cache</b></dt> 
<dd>Skip caching output blobs in the LocalCAS storage when using the LocalCAS API. This has no effect if `--disable-localcas` is set.</dd> 
<dt><b>--staging-mode</b>=<i>MODE</i></dt> 
<dd>Specify how to stage directories and files when handling StageTreeRequest. Valid values are: [fuse, copy-or-link, default], where `default` would favor `fuse` if it is available.</dd> 
<dt><b>--graceful-shutdown-seconds</b>=<i>SECONDS</i></dt> 
<dd>How long to wait after sending a SIGTERM to the executed command due to a timeout or runner shutdown. By default a SIGKILL is sent immediately</dd> 
<dt><b>--remote</b>=<i>URL</i></dt> 
<dd>URL for CAS service</dd> 
<dt><b>--instance</b>=<i>NAME</i></dt> 
<dd>Name of the CAS instance</dd> 
<dt><b>--server-cert</b>=<i>PATH</i></dt> 
<dd>Public server certificate for TLS (PEM-encoded)</dd> 
<dt><b>--client-key</b>=<i>PATH</i></dt> 
<dd>Private client key for TLS (PEM-encoded)</dd> 
<dt><b>--client-cert</b>=<i>PATH</i></dt> 
<dd>Public client certificate for TLS (PEM-encoded)</dd> 
<dt><b>--access-token</b>=<i>PATH</i></dt> 
<dd>Access Token for authentication (e.g. JWT, OAuth access token, etc), will be included as an HTTP Authorization bearer token.</dd>
</dl>
<p><b>--token-reload-interval</b>=<i>MINUTES</i> Time to wait before refreshing access token from disk again. The following suffixes can be optionally specified: M (minutes), H (hours). Value defaults to minutes if suffix not specified.</p>
<dl> 
<dt><b>--googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth when this flag is set.</dd> 
<dt><b>--credential-helper</b>=<i>PATH</i></dt> 
<dd>Path to credential helper executable for dynamic authentication. Example: <b>--credential-helper=</b>/usr/bin/helper</dd> 
<dt><b>--retry-limit</b>=<i>INT</i></dt> 
<dd>Number of times to retry on grpc errors</dd> 
<dt><b>--retry-delay</b>=<i>MILLISECONDS</i></dt> 
<dd>How long to wait before the first grpc retry</dd> 
<dt><b>--retry-on-code</b></dt> 
<dd>Which gRPC status code(s) to retry on</dd> 
<dt><b>--request-timeout</b>=<i>SECONDS</i></dt> 
<dd>How long to wait for gRPC request responses</dd> 
<dt><b>--min-throughput</b>=<i>BPS</i></dt> 
<dd>Minimum throughput in bytes per second. The value may be suffixed with K, M, G or T.</dd> 
<dt><b>--keepalive-time</b>=<i>SECONDS</i></dt> 
<dd>The period after which a keepalive ping is sent</dd> 
<dt><b>--load-balancing-policy</b></dt> 
<dd>Which grpc load balancing policy to use. Valid options are 'round_robin' and 'grpclb'</dd> 
<dt><b>--ra-remote</b>=<i>URL</i></dt> 
<dd>URL for Asset service</dd> 
<dt><b>--ra-instance</b>=<i>NAME</i></dt> 
<dd>Name of the Asset instance</dd> 
<dt><b>--ra-server-cert</b>=<i>PATH</i></dt> 
<dd>Public server certificate for TLS (PEM-encoded)</dd> 
<dt><b>--ra-client-key</b>=<i>PATH</i></dt> 
<dd>Private client key for TLS (PEM-encoded)</dd> 
<dt><b>--ra-client-cert</b>=<i>PATH</i></dt> 
<dd>Public client certificate for TLS (PEM-encoded)</dd> 
<dt><b>--ra-access-token</b>=<i>PATH</i></dt> 
<dd>Access Token for authentication (e.g. JWT, OAuth access token, etc), will be included as an HTTP Authorization bearer token.</dd>
</dl>
<p><b>--ra-token-reload-interval</b>=<i>MINUTES</i> Time to wait before refreshing access token from disk again. The following suffixes can be optionally specified: M (minutes), H (hours). Value defaults to minutes if suffix not specified.</p>
<dl> 
<dt><b>--ra-googleapi-auth</b></dt> 
<dd>Use GoogleAPIAuth when this flag is set.</dd> 
<dt><b>--ra-credential-helper</b>=<i>PATH</i> Path to credential helper executable for dynamic authentication.</dt> 
<dd>Example: <b>--credential-helper=</b>/usr/bin/helper</dd> 
<dt><b>--ra-retry-limit</b>=<i>INT</i></dt> 
<dd>Number of times to retry on grpc errors</dd>
</dl>
<p><b>--ra-retry-delay</b>=<i>MILLISECONDS</i> How long to wait before the first grpc retry</p>
<dl> 
<dt><b>--ra-retry-on-code</b></dt> 
<dd>Which gRPC status code(s) to retry on</dd>
</dl>
<p><b>--ra-request-timeout</b>=<i>SECONDS</i> How long to wait for gRPC request responses</p>
<dl> 
<dt><b>--ra-min-throughput</b>=<i>BPS</i></dt> 
<dd>Minimum throughput in bytes per second. The value may be suffixed with K, M, G or T.</dd>
</dl>
<p><b>--ra-keepalive-time</b>=<i>SECONDS</i> The period after which a keepalive ping is sent</p>
<dl> 
<dt><b>--ra-load-balancing-policy</b></dt> 
<dd>Which grpc load balancing policy to use. Valid options are 'round_robin' and 'grpclb'</dd> 
<dt><b>--nested-instance</b>=<i>NAME</i></dt> 
<dd>Instance to use for nested remote execution</dd> 
<dt><b>--nested-ac-enable-update</b></dt> 
<dd>Allow action cache updates for nested remote execution</dd> 
<dt><b>--bind-mount</b>=<i>HOSTPATH</i>:PATH</dt> 
<dd>Bind mount file or directory from host into sandbox</dd> 
<dt><b>--enable-tmp-outputs</b></dt> 
<dd>Allow capturing outputs under <i>/tmp</i> directory in the sandbox</dd> 
<dt><b>--ro-bind-mount</b>=<i>[CONTENT</i>:]HOST_PATH:CHROOT_PATH</dt> 
<dd>Bind a *read-only* path from HOST_PATH on the host filesystem to CHROOT_PATH inside the constructed chroot. If CONTENT is set, the bind only happens if the action has a property `inject=CONTENT`</dd> 
<dt><b>--oci-auth-token</b>=<i>PATH</i></dt> 
<dd>Path to authentication token file for private registries</dd> 
<dt><b>--num-parallel-layer-threads</b>=<i>N</i></dt> 
<dd>Set the number of parallel threads for OCI layer processing. Default: min(hardware-concurrency, 8)</dd>
</dl>
