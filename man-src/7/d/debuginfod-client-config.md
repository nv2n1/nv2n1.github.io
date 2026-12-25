---
title: "debuginfod-client-config(7)"
name: "debuginfod-client-config"
section: "7"
letter: "d"
url: "/docs/linux/man/7-debuginfod-client-config/"
description: "debuginfod-client-config – debuginfod client environment variables, cache control files and etc."
---

<p>debuginfod-client-config – debuginfod client environment variables, cache control files and etc.</p>
 <h2>SYNOPSIS</h2>
<p>Several environment variables and control files control the behaviour of debuginfod client applications.</p><p>The following information is generic. Some debuginfod clients may internally override defaults listed here.</p><h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>$TMPDIR</b></dt> 
<dd>This environment variable points to a file system to be used for temporary files. The default is /tmp.  </dd> 
<dt><b>$DEBUGINFOD_URLS</b></dt> 
<dd>This environment variable contains a list of URL prefixes for trusted debuginfod instances. Alternate URL prefixes are separated by space. This environment variable may be set by /etc/profile.d scripts reading /etc/debuginfod/*.urls files. <p>This environment variable can also contain policy defining tags which dictate the response policy for verifying per-file IMA signatures in RPMs. As the space seperated list is read left to right, upon encountering a tag, subsequent URLs up to the next tag will be handled using that specified policy. All URLs before the first tag will use the default policy, <i>ima:ignore</i>. For example:</p>  <pre>DEBUGINFOD_URLS=&quot;https://foo.com ima:enforcing https://bar.ca http://localhost:8002/ ima:ignore https://baz.org&quot;
    </pre> <p>Where foo.com and baz.org use the default <i>ignore</i> policy and bar.ca and localhost use an <i>enforcing</i> policy. The policy tag may be one of the following:</p> </dd>
<dd><i>ima:enforcing</i> Every downloaded file requires a valid signature, fully protecting integrity.</dd> 
 
<dd><i>ima:ignore</i> Skips verification altogether, providing no protection.</dd> 
 
<dd> <p>Alerts of validation failure will be directed as specified in $DEBUGINFOD_VERBOSE.</p>  </dd></dl>
<dl> 
<dt><b>$DEBUGINFOD_CACHE_PATH</b></dt> 
<dd>This environment variable governs the location of the cache where downloaded files and cache-control files are kept. The default directory is chosen based on other environment variables, see below.  </dd> 
<dt><b>$DEBUGINFOD_PROGRESS</b></dt> 
<dd>This environment variable governs the default progress function. If set, and if a progressfn is not explicitly set, then the library will configure a default progressfn. This function will append a simple progress message periodically to stderr. The default is no progress function output.  </dd> 
<dt><b>$DEBUGINFOD_VERBOSE</b></dt> 
<dd>This environment variable governs the default file descriptor for verbose output. If set, and if a verbose fd is not explicitly set, then the verbose output will be produced on STDERR_FILENO.  </dd> 
<dt><b>$DEBUGINFOD_RETRY_LIMIT</b></dt> 
<dd>This environment variable governs the default limit of retry attempts. If a query failed with errno other than ENOENT, will initiate several attempts within the limit.  </dd> 
<dt><b>$DEBUGINFOD_TIMEOUT</b></dt> 
<dd>This environment variable governs the download <i>commencing</i> timeout, in seconds, for each debuginfod HTTP connection. A server is skipped if it either fails to establish a connection within the timeout or fails to provide at least 100K of data within the timeout. The default is 90 seconds. (Zero or negative means &quot;no timeout&quot;.)  </dd> 
<dt><b>$DEBUGINFOD_MAXTIME</b></dt> 
<dd>This environment variable dictates how long the client will wait to <i>complete</i> the download a file found on a server in seconds. It is best used to ensure that a file is downloaded quickly or be rejected. The default is 0 (infinite time).  </dd> 
<dt><b>$DEBUGINFOD_MAXSIZE</b></dt> 
<dd>This environment variable dictates the maximum size of a file to download in bytes. This is best used if the user would like to ensure only small files are downloaded. A value of 0 causes no consideration for size, and the client may attempt to download a file of any size. The default is 0 (infinite size).  </dd> 
<dt><b>$DEBUGINFOD_HEADERS_FILE</b></dt> 
<dd>This environment variable points to a file that supplies headers to outbound HTTP requests, one per line. The header lines shouldn't end with CRLF, unless that's the system newline convention. Whitespace-only lines are skipped.  </dd> 
<dt><b>$DEBUGINFOD_IMA_CERT_PATH</b></dt> 
<dd>This environment variable contains a list of absolute directory paths holding X.509 certificates for RPM per-file IMA-verification. Alternate paths are separated by colons.  </dd>
</dl> <h2>CACHE</h2>
<p>Before each query, the debuginfod client library checks for a need to clean the cache. If it's time to clean, the library traverses the cache directory and removes downloaded debuginfo-related artifacts and newly empty directories, if they have not been accessed recently.</p>
<p>Control files are located directly under the cache directory. They contain simple decimal numbers to set cache-related configuration parameters. If the files do not exist, the client library creates the files with the default parameter values as content.</p>
<p>After each query, the debuginfod client library deposits newly received files into a directory &amp; file that is named based on the build-id. A failed query is also cached by a special file. The naming convention used for these artifacts is deliberately <b>undocumented</b>.</p>

<dl> 
<dt><b>$XDG_CACHE_HOME/debuginfod_client/</b></dt> 
<dd>Default cache directory, if $XDG_CACHE_HOME is set.  </dd> 
<dt><b>$HOME/.cache/debuginfod_client/</b></dt> 
<dd>Default cache directory, if $XDG_CACHE_HOME is not set.  </dd> 
<dt><b>$HOME/.debuginfod_client_cache/</b></dt> 
<dd>Deprecated cache directory, used only if preexisting.  </dd> 
<dt><b>cache_clean_interval_s</b></dt> 
<dd>This control file gives the interval between cache cleaning rounds, in seconds. The default is 86400, one day. 0 means &quot;immediately&quot;.  </dd> 
<dt><b>max_unused_age_s</b></dt> 
<dd>This control file sets how long unaccessed debuginfo-related files are retained, in seconds. The default is 604800, one week. 0 means &quot;immediately&quot;.  </dd> 
<dt><b>cache_miss_s</b></dt> 
<dd>This control file sets how long to remember a query failure, in seconds. New queries for the same artifacts within this time window are short-circuited (returning an immediate failure instead of sending a new query to servers). This accelerates queries that probably would still fail. The default is 600, 10 minutes. 0 means &quot;forget immediately&quot;.  </dd> 
<dt><b>metadata_retention_s</b></dt> 
<dd>This control file sets how long to remember the results of a metadata query. New queries for the same artifacts within this time window are short-circuited (repeating the same results). This accelerates queries that probably would probably have the same results. The default is 3600, 1 hour. 0 means &quot;do not retain&quot;.</dd>
</dl>
