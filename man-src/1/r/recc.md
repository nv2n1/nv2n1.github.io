---
title: "recc(1)"
name: "recc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recc/"
description: "recc – recc"
---

<p>recc – recc</p> <h2>DESCRIPTION</h2>
<p>USAGE: recc &lt;command&gt;</p>
<p>If the given command is a compile command, runs it on a remote build server. Otherwise, runs it locally.</p>
<p>If the command is to be executed remotely, it must specify either a relative or absolute path to an executable.</p>
<p>The following environment variables can be used to change recc's behavior. To set them in a recc.conf file, omit the &quot;RECC_&quot; prefix.</p>
<p>RECC_SERVER - the URI of the server to use (e.g. http://localhost:8085)</p>
<p>RECC_CAS_SERVER - the URI of the CAS server to use (by default,</p>
<dl> 
 
<dd>uses RECC_ACTION_CACHE_SERVER if set. Else RECC_SERVER)</dd>
</dl>
<p>RECC_ACTION_CACHE_SERVER - the URI of the Action Cache server to use (by default,</p>
<dl> 
 
<dd>uses RECC_CAS_SERVER. Else RECC_SERVER)</dd>
</dl>
<p>RECC_INSTANCE - the instance name to pass to the server (defaults to &quot;&quot;)</p>
<p>RECC_CAS_INSTANCE - the instance name to pass to the cas(by</p>
<dl> 
 
<dd>default, uses RECC_ACTION_CACHE_INSTANCE if set. Else RECC_INSTANCE)</dd>
</dl>
<p>RECC_ACTION_CACHE_INSTANCE - the instance name to pass to the action</p>
<dl> 
 
<dd>cache (by default, uses RECC_CAS_INSTANCE if set. Else RECC_INSTANCE)</dd>
</dl>
<p>RECC_USE_LOCALCAS - use the LocalCAS protocol to off-load hashing to buildbox-casd RECC_CACHE_ONLY - if set to any value, runs recc in cache-only mode. In</p>
<dl> 
 
<dd>this mode, recc will build anything not available in the remote cache locally, rather than failing to build.</dd>
</dl>
<p>RECC_CACHE_UPLOAD_FAILED_BUILD - Upload action results regardless of the exit</p>
<dl> 
<dt>code of the sub-process executing the action.</dt> 
<dd>This setting defaults to true. If set to false only successful action results(exit codes equal to zero) will be uploaded.</dd>
</dl>
<p>RECC_RUNNER_COMMAND - if set, run the specified command to invoke a</p>
<dl> 
 
<dd>BuildBox runner for local execution.</dd>
</dl>
<p>RECC_PROJECT_ROOT - the top-level directory of the project source.</p>
<dl> 
<dt>If the command contains paths inside the root, they</dt> 
<dd>will be rewritten to relative paths (by default, uses the current working directory)</dd>
</dl>
<p>RECC_SERVER_AUTH_GOOGLEAPI - use default google authentication when</p>
<dl> 
<dt>communicating over gRPC, instead of</dt> 
<dd>using an insecure connection</dd>
</dl>
<p>RECC_ACCESS_TOKEN_PATH - path specifying location of access token (JWT, OAuth, etc) to be attached to all secure connections.</p>
<dl> 
 
<dd>Defaults to &quot;&quot;</dd>
</dl>
<p>RECC_SERVER_CERT - path to a PEM-encoded CA certificate used to verify</p>
<dl> 
 
<dd>the server's TLS certificate. Only required for self-signed or non-CA-signed SSL endpoints.</dd>
</dl>
<p>RECC_CLIENT_KEY - path to a PEM-encoded client private key for mTLS.</p>
<dl> 
 
<dd>Must be set together with RECC_CLIENT_CERT.</dd>
</dl>
<p>RECC_CLIENT_CERT - path to a PEM-encoded client certificate for mTLS.</p>
<dl> 
 
<dd>Must be set together with RECC_CLIENT_KEY.</dd>
</dl>
<p>RECC_LOG_LEVEL - logging verbosity level [optional, default = error, supported = trace/debug/info/warning/error] RECC_LOG_DIRECTORY - if set to a directory, output log messages to files in that location</p>
<p>RECC_LOG_STDERR_DIRECTORY - When set recc will log to both stderr and directory specified by RECC_LOG_DIRECTORY. If unset, recc will only log to the directory, if RECC_LOG_DIRECTORY is set. If RECC_LOG_DIRECTORY is not set, recc will log to stderr, irrespective of the value of RECC_LOG_DIRECTORY</p>
<p>RECC_LOG_PROGRESS - if set to any value, log additional progress info requires RECC_VERBOSE</p>
<p>RECC_VERBOSE - if set to any value, equivalent to RECC_LOG_LEVEL=debug</p>
<p>RECC_ENABLE_METRICS - if set to any value, enable metric collection</p>
<p>RECC_METRICS_TAG_[key] - tag added to all published metrics, using format specified by RECC_STATSD_FORMAT.</p>
<p>RECC_STATSD_FORMAT - if set to any value, the format used by statsd publisher, when tagging is set. Supports 'influx', 'graphite' and'dog'.</p>
<p>RECC_METRICS_FILE - write metrics to that file (Default/Empty string ??? stderr). Cannot be used with RECC_METRICS_UDP_SERVER.</p>
<p>RECC_METRICS_UDP_SERVER - write metrics to the specified host:UDP_Port.</p>
<dl> 
 
<dd>Cannot be used with RECC_METRICS_FILE</dd>
</dl>
<p>RECC_COMPILATION_METADATA_UDP_PORT - if set, publish the higher-level compilation metadata to the specified localhost's UDP_Port.</p>
<p>RECC_VERIFY - if set to any value, invoke the command both locally and remotely for verification purposes. Output digests are compared and logged.</p>
<p>RECC_NO_PATH_REWRITE - if set to any value, do not rewrite absolute paths to be relative.</p>
<p>RECC_COMPILE_CACHE_ONLY - equivalent to RECC_CACHE_ONLY but only for compile commands RECC_COMPILE_REMOTE_PLATFORM_[key] - equivalent to RECC_REMOTE_PLATFORM but only for compile commands</p>
<p>RECC_LINK - if set to any value, use remote execution or remote caching</p>
<dl> 
 
<dd>also for link commands</dd>
</dl>
<p>RECC_LINK_METRICS_ONLY - if set to any value, enable metric collection</p>
<dl> 
<dt>for link commands without remote execution or</dt> 
<dd>caching</dd>
</dl>
<p>RECC_LINK_CACHE_ONLY - equivalent to RECC_CACHE_ONLY but only for link commands RECC_LINK_REMOTE_PLATFORM_[key] - equivalent to RECC_REMOTE_PLATFORM but only for link commands</p>
<p>RECC_FORCE_REMOTE - if set to any value, send all commands to the</p>
<dl> 
<dt>build server. (Non-compile commands won't be</dt> 
<dd>executed locally, which can cause some builds to fail.)</dd>
</dl>
<p>RECC_ACTION_UNCACHEABLE - if set to any value, sets `do_not_cache`</p>
<dl> 
<dt>flag to indicate that the build action can</dt> 
<dd>never be cached</dd>
</dl>
<p>RECC_SKIP_CACHE - if set to any value, sets `skip_cache_lookup` flag</p>
<dl> 
 
<dd>to re-run the build action instead of looking it up in the cache</dd>
</dl>
<p>RECC_DONT_SAVE_OUTPUT - if set to any value, prevent build output from</p>
<dl> 
 
<dd>being saved to local disk</dd>
</dl>
<p>RECC_IGNORE_FAILURE_RESULT - if set to any value, ignore action</p>
<dl> 
 
<dd>results in cache with non-zero exit code</dd>
</dl>
<p>RECC_DEPS_GLOBAL_PATHS - if set to any value, report all entries</p>
<dl> 
<dt>returned by the dependency command, even if</dt> 
<dd>they are absolute paths</dd>
</dl>
<p>RECC_DEPS_OVERRIDE - comma-separated list of files to send to the</p>
<dl> 
<dt>build server (by default, run `deps` to</dt> 
<dd>determine this)</dd>
</dl>
<p>RECC_DEPS_DIRECTORY_OVERRIDE - directory to send to the build server</p>
<dl> 
<dt>(if both this and RECC_DEPS_OVERRIDE</dt> 
<dd>are set, this one is used)</dd>
</dl>
<p>RECC_OUTPUT_FILES_OVERRIDE - comma-separated list of files to</p>
<dl> 
<dt>request from the build server (by</dt> 
<dd>default, `deps` guesses)</dd>
</dl>
<p>RECC_OUTPUT_DIRECTORIES_OVERRIDE - comma-separated list of</p>
<dl> 
<dt>directories to request (by</dt> 
<dd>default, `deps` guesses)</dd>
</dl>
<p>RECC_DEPS_EXCLUDE_PATHS - comma-separated list of paths to exclude from</p>
<dl> 
 
<dd>the input root</dd>
</dl>
<p>RECC_DEPS_EXTRA_SYMLINKS - comma-separated list of paths to symlinks to</p>
<dl> 
 
<dd>add to the input root</dd>
</dl>
<p>RECC_DEPS_ENV_[var] - sets [var] for local dependency detection</p>
<dl> 
 
<dd>commands</dd>
</dl>
<p>RECC_COMPILATION_DATABASE - filename of compilation database to use</p>
<dl> 
<dt>with `clang-scan-deps` to determine</dt> 
<dd>dependencies</dd>
</dl>
<p>RECC_SCAN_DEPS_PARALLELISM - maximum number of concurrent</p>
<dl> 
<dt>`clang-scan-deps` invocations</dt> 
<dd>(default 1)</dd>
</dl>
<p>RECC_PRESERVE_ENV - if set to any value, preserve all non-recc</p>
<dl> 
 
<dd>environment variables in the remote</dd>
</dl>
<p>RECC_ENV_TO_READ - comma-separated list of specific environment</p>
<dl> 
<dt>variables to preserve from the local environment</dt> 
<dd>(can be used to preserve RECC_ variables, unlike RECC_PRESERVE_ENV)</dd>
</dl>
<p>RECC_REMOTE_ENV_[var] - sets [var] in the remote build environment</p>
<p>RECC_REMOTE_PLATFORM_[key] - specifies a platform property,</p>
<dl> 
<dt>which the build server uses to select</dt> 
<dd>the build worker</dd>
</dl>
<p>RECC_RETRY_LIMIT - number of times to retry failed requests (default 0).</p>
<p>RECC_RETRY_DELAY - base delay (in ms) between retries</p>
<dl> 
 
<dd>grows exponentially (default 1000ms)</dd>
</dl>
<p>RECC_REQUEST_TIMEOUT - how long to wait for gRPC request responses</p>
<dl> 
 
<dd>in seconds. (default: no timeout))</dd>
</dl>
<p>RECC_MIN_THROUGHPUT - minimum throughput in bytes per second to extend</p>
<dl> 
<dt>the timeout. The value may be suffixed with</dt> 
<dd>K, M, G or T. (default: no dynamic timeout)</dd>
</dl>
<p>RECC_KEEPALIVE_TIME - period for gRPC keepalive pings</p>
<dl> 
 
<dd>in seconds. (default: no keepalive pings))</dd>
</dl>
<p>RECC_PREFIX_MAP - specify path mappings to replace. The source and destination must both be absolute paths. Supports multiple paths, separated by colon(:). Ex. RECC_PREFIX_MAP=/usr/bin=/usr/local/bin)</p>
<p>RECC_CAS_DIGEST_FUNCTION - specify what hash function to use to calculate digests.</p>
<dl> 
<dt>(Default: &quot;SHA256&quot;)</dt> 
<dd>Supported values: SHA512, SHA384, SHA256, SHA1, MD5</dd>
</dl>
<p>RECC_WORKING_DIR_PREFIX - directory to prefix the command's working</p>
<dl> 
 
<dd>directory, and input paths relative to it</dd>
</dl>
<p>RECC_MAX_THREADS - Allow some operations to utilize multiple cores.Default: 4</p>
<dl> 
 
<dd>A value of <b>-1</b> specifies use all available cores.</dd>
</dl>
<p>RECC_USE_JOBSERVER - Return job slot to GNU Make-compatible jobserver during remote execution, if available (disabled by default) RECC_REAPI_VERSION - Version of the Remote Execution API to use. (Default: &quot;2.12&quot;)</p>
<dl> 
 
<dd>Supported values: &quot;2.1&quot;, &quot;2.10&quot;, &quot;2.11&quot;, &quot;2.12&quot;, &quot;2.2&quot;, &quot;2.3&quot;, &quot;2.4&quot;, &quot;2.5&quot;, &quot;2.6&quot;, &quot;2.7&quot;, &quot;2.8&quot;, &quot;2.9&quot;</dd>
</dl>
<p>RECC_PASSTHROUGH - If set, recc will execute the command locally without caching or remote execution irrespective of other configurations RECC_NO_EXECUTE - If set, only attempt to build an Action and calculate its digest,</p>
<dl> 
 
<dd>without running the command</dd>
</dl>
<p>RECC_INVALID_INPUT_PATHS_REGEX - A comma-separated list of regex, if the command includes input paths that match with this regex, it will be executed locally without caching or remote execution RECC_FALLBACK_TO_LOCAL - If set, execute the command locally without</p>
<dl> 
 
<dd>recc, if execution via recc fails</dd>
</dl>
