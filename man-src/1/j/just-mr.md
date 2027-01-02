---
title: "just-mr(1)"
name: "just-mr"
section: "1"
letter: "j"
url: "/docs/linux/man/1-just-mr/"
description: "just-mr – multi-repository configuration tool and launcher for the build tool"
---

<p>just-mr – multi-repository configuration tool and launcher for the build tool</p> <h2>SYNOPSIS</h2>
<p>just-mr [OPTION]... mrversion</p><p>just-mr [OPTION]... {setup|setup-env} [--all] [main-repo]</p><p>just-mr [OPTION]... fetch [--all] [--backup-to-remote] [-o fetch-dir] [main-repo]</p><p>just-mr [OPTION]... update [repo]...</p><p>just-mr [OPTION]... gc-repo [--drop-only]</p><p>just-mr [OPTION]... do [JUST_ARG]...</p><p>just-mr [OPTION]... {version|describe|analyse|build|install|install-cas|add-to-cas|rebuild|gc} [JUST_ARG]...</p><h2>DESCRIPTION</h2>
<p>Just-MR is a configuration tool for the multi-repository Just build system. It can be used both standalone and as a launcher for <b></b><b>justbuild</b><b></b>(1).</p>
<p>The tool performs specific operations, based on the invoked subcommand, on repositories described in a configuration file. All subcommands operate at the level of <i>workspace roots</i> deduced from the given repository descriptions. See <b></b><b>just-mr-repository-config</b><b></b>(5) for more details on the input format.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<p><b></b><b>-h</b><b></b>, <b></b><b>--help</b><b></b></p>
<p>Output a usage message and exit.</p>
<p><b></b><b>-C</b><b></b>, <b></b><b>--repository-config</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the multi-repository configuration file. See <b></b><b>just-mr-repository-config</b><b></b>(5) for more details. If no configuration file is specified, <b></b><b>just-mr</b><b></b> will look for one in the following order:</p>
<ul> <li><i></i><i>$WORKSPACE_ROOT/repos.json</i><i></i> (workspace of the <b></b><b>just-mr</b><b></b> invocation)</li> <li><i></i><i>$WORKSPACE_ROOT/etc/repos.json</i><i></i> (workspace of the <b></b><b>just-mr</b><b></b> invocation)</li> <li><i></i><i>$HOME/.just-repos.json</i><i></i></li> <li><i></i><i>/etc/just-repos.json</i><i></i></li>
</ul>
<p>The default configuration lookup order can be adjusted in the just-mrrc file. See <b></b><b>just-mrrc</b><b></b>(5) for more details.</p>
<p><b></b><b>--absent</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a file specifying which repositories are to be considered absent, overriding the values set by the <i></i><i>&quot;pragma&quot;</i><i></i> entries in the multi-repository configuration. The file has to contain a JSON array of those repository names to be considered absent.</p>
<p><b></b><b>-D</b><b></b>, <b></b><b>--defines</b><b></b> <i></i><i>JSON</i><i></i></p>
<p>Defines, via an in-line JSON object, an overlay configuration for <b></b><b>justbuild</b><b></b>(1); if used as a launcher for a subcommand known to support <b></b><b>--defines</b><b></b>, this defines value is forwarded, otherwise it is ignored. If <b></b><b>-D</b><b></b> is given several times, the <b></b><b>-D</b><b></b> options overlay (in the sense of <i></i><i>map_union</i><i></i>) in the order they are given on the command line.</p>
<p><b></b><b>--local-build-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Root for local CAS, cache, and build directories. The path will be created if it does not exist already. This option overwrites any values set in the <b></b><b>just-mrrc</b><b></b>(5) file.</p>
<p>Default: path <i></i><i>&quot;.cache/just&quot;</i><i></i> in user’s home directory.</p>
<p><b></b><b>--checkout-locations</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Specification file for checkout locations and additional mirrors. This file contains a JSON object with several known keys:</p>
<dl> 
<dt>•</dt> 
<dd>the key <i></i><i>&quot;&lt;version control&gt;&quot;</i><i></i> of key <i></i><i>&quot;checkouts&quot;</i><i></i> specifies pairs of repository URLs as keys and absolute paths as values. Currently supported version control is Git, therefore the respective key is <i></i><i>&quot;git&quot;</i><i></i>. The paths contained for each repository URL point to existing locations on the filesystem containing the checkout of the respective repository.</dd>
</dl>

<ul> <li>the key <i></i><i>&quot;local mirrors&quot;</i><i></i>, if given, is a JSON object mapping primary URLs to a list of local (non-public) mirrors. These mirrors are always tried first (in the given order) before any other URL is contacted.</li> <li>the key <i></i><i>&quot;preferred hostnames&quot;</i><i></i>, if given, is a list of strings specifying known hostnames. When fetching from a non-local mirror, URLs with hostnames in the given list are preferred (in the order given) over URLs with other hostnames.</li> <li>the key <i></i><i>&quot;extra inherit env&quot;</i><i></i>, if given, is a list of strings specifying additional variable names to be inherited from the environment (besides the ones specified in <i></i><i>&quot;inherit env&quot;</i><i></i> of the respective repository definition). This can be useful, if the local git mirrors use a different protocol (like ssh instead of https) and hence require different variables to pass the credentials.</li>
</ul>
<p>This options overwrites any values set in the <b></b><b>just-mrrc</b><b></b>(5) file.</p>
<p>Default: file path <i></i><i>&quot;.just-local.json&quot;</i><i></i> in user’s home directory.</p>
<p><b></b><b>-L</b><b></b>, <b></b><b>--local-launcher</b><b></b> <i></i><i>JSON_ARRAY</i><i></i></p>
<p>JSON array with the list of strings representing the launcher to prepend actions’ commands before being executed locally.</p>
<p>Default: <i></i><i>[&quot;env&quot;, &quot;--&quot;]</i><i></i>.</p>
<p><b></b><b>--distdir</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Directory to look for distfiles before fetching. If given, this will be the first place distfiles are looked for. This option can be given multiple times to specify a list of distribution directories that are used for lookup in the order they appear on the command line. Directories specified via this option will be appended to the ones set in the <b></b><b>just-mrrc</b><b></b>(5) file.</p>
<p>Default: the single file path <i></i><i>&quot;.distfiles&quot;</i><i></i> in user’s home directory.</p>
<p><b></b><b>--main</b><b></b> <i></i><i>NAME</i><i></i></p>
<p>The repository to take the target from.</p>
<p><b></b><b>-f</b><b></b>, <b></b><b>--log-file</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to local log file. <b></b><b>just-mr</b><b></b> will store the information printed on stderr in the log file along with the thread id and timestamp when the output has been generated.</p>
<p><b></b><b>--log-limit</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Log limit (higher is more verbose) in interval [0,6] (Default: 3).</p>
<p><b></b><b>--restrict-stderr-log-limit</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Restrict logging on console to the minimum of the specified <b></b><b>--log-limit</b><b></b> and the value specified in this option. The default is to not additionally restrict the log level at the console.</p>
<p><b></b><b>--plain-log</b><b></b></p>
<p>Do not use ANSI escape sequences to highlight messages.</p>
<p><b></b><b>--log-append</b><b></b></p>
<p>Append messages to log file instead of overwriting existing.</p>
<p><b></b><b>--no-fetch-ssl-verify</b><b></b></p>
<p>Disable the default peer SSL certificate verification step when fetching archives (for which we verify the hash anyway) from remote.</p>
<p><b></b><b>--fetch-cacert</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the CA certificate bundle containing one or more certificates to be used to peer verify archive fetches from remote.</p>
<p><b></b><b>-r</b><b></b>, <b></b><b>--remote-execution-address</b><b></b> <i></i><i>NAME</i><i></i>:<i></i><i>PORT</i><i></i></p>
<p>Address of a remote execution service. This is used as an intermediary fetch location for archives, between local CAS (or distdirs) and the network.</p>
<p><b></b><b>--remote-instance-name</b><b></b> <i></i><i>NAME</i><i></i> Value to pass as instance_name in the remote execution API.</p>
<p><b></b><b>-R</b><b></b>, <b></b><b>--remote-serve-address</b><b></b> <i></i><i>NAME</i><i></i>:<i></i><i>PORT</i><i></i></p>
<p>Address of a <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b> service. This is used as intermediary fetch location for Git commits, between local CAS and the network.</p>
<p><b></b><b>--max-attempts</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>If a remote procedure call (rpc) returns grpc::StatusCode::UNAVAILABLE, that rpc is retried at most <i></i><i>NUM</i><i></i> times. (Default: 1, i.e., no retry).</p>
<p><b></b><b>--initial-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Before retrying the second time, the client will wait the given amount of seconds plus a jitter, to better distribute the workload. (Default: 1).</p>
<p><b></b><b>--max-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>From the third attempt (included) on, the backoff time is doubled at each attempt, until it exceeds the max-backoff-seconds parameter. From that point, the waiting time is computed as max-backoff-seconds plus a jitter. (Default: 60)</p>
<p><b></b><b>--fetch-absent</b><b></b></p>
<p>Try to make available all repositories, including those marked as absent. This option cannot be set together with <b></b><b>--compatible</b><b></b>.</p>
<p><b></b><b>--compatible</b><b></b></p>
<p>At increased computational effort, be compatible with the original remote build execution protocol. If a remote execution service address is provided, this option can be used to match the artifacts expected by the remote endpoint.</p>
<p><b></b><b>--just</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Name of the justbuild binary in <i></i><i>PATH</i><i></i> or path to the justbuild binary.</p>
<p>Default: <i></i><i>&quot;/usr/bin/justbuild&quot;</i><i></i>.</p>
<p><b></b><b>--rc</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the just-mrrc file to use. See <b></b><b>just-mrrc</b><b></b>(5) for more details.</p>
<p>Default: file path <i></i><i>&quot;.just-mrrc&quot;</i><i></i> in the user’s home directory.</p>
<p><b></b><b>--dump-rc</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump the effective rc, i.e., the rc after overlaying all applicable auxiliary files specified in the &quot;rc files&quot; field, to the specified file. In this way, an rc can be made self-contained in preparation for committing it to a repository.</p>
<p><b></b><b>--git</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to the git binary in <i></i><i>PATH</i><i></i> or path to the git binary. Used in the rare instances when shelling out to git is needed.</p>
<p>Default: <i></i><i>&quot;git&quot;</i><i></i>.</p>
<p><b></b><b>--norc</b><b></b></p>
<p>Option to prevent reading any <b></b><b>just-mrrc</b><b></b>(5) file.</p>
<p><b></b><b>-j</b><b></b>, <b></b><b>--jobs</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Number of jobs to run.</p>
<p>Default: Number of cores.</p> <h3>Authentication options</h3>
<p>Only TLS and mutual TLS (mTLS) are supported. They mirror the <b></b><b>justbuild</b><b></b>(1) options.</p>
<p><b></b><b>--tls-ca-cert</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS CA certificate that is trusted to sign the server certificate.</p>
<p><b></b><b>--tls-client-cert</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS client certificate to enable mTLS. It must be passed in conjunction with <b></b><b>--tls-client-key</b><b></b> and <b></b><b>--tls-ca-cert</b><b></b>.</p>
<p><b></b><b>--tls-client-key</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS client key to enable mTLS. It must be passed in conjunction with <b></b><b>--tls-client-cert</b><b></b> and <b></b><b>--tls-ca-cert</b><b></b>.</p> <h2>SUBCOMMANDS</h2> <h3><b></b><b>mrversion</b><b></b></h3>
<p>Print on stdout a JSON object providing version information for this tool itself; the <b></b><b>version</b><b></b> subcommand calls the <b></b><b>version</b><b></b> subcommand of justbuild. The version information for just-mr is in the same format that also <b></b><b>justbuild</b><b></b> uses.</p> <h3><b></b><b>setup</b><b></b>|<b></b><b>setup-env</b><b></b></h3>
<p>These subcommands fetch all required repositories and generate an appropriate multi-repository <b></b><b>justbuild</b><b></b> configuration file. The resulting file is stored in CAS and its path is printed to stdout. See <b></b><b>just-repository-config</b><b></b>(5) for more details on the resulting configuration file format.</p>
<p>If a main repository is provided in the input configuration or on command line, only it and its dependencies are considered in the generation of the resulting multi-repository configuration file. If no main repository is provided, the lexicographical first repository from the configuration is used. To perform the setup for all repositories from the input configuration file, use the <b></b><b>--all</b><b></b> flag.</p>
<p>The behavior of the two subcommands differs only with respect to the main repository. In the case of <b></b><b>setup-env</b><b></b>, the workspace root of the main repository is left out, such that it can be deduced from the working directory when <b></b><b>justbuild</b><b></b> is invoked. In this way, working on a checkout of that repository is possible, while having all of its dependencies properly set up. In the case of <b></b><b>setup</b><b></b>, the workspace root of the main repository is taken as-is into the output configuration file.</p> <h3>fetch</h3>
<p>This subcommand prepares all archive-type and <b></b><b>&quot;git tree&quot;</b><b></b> workspace roots for an offline build by fetching all their required source files from the specified locations given in the input configuration file or ensuring the specified tree is present in the Git cache, respectively. Any subsequent <b></b><b>just-mr</b><b></b> or <b></b><b>justbuild</b><b></b> invocations containing fetched archive or <b></b><b>&quot;git tree&quot;</b><b></b> workspace roots will thus need no further network connections.</p>
<p>If a main repository is provided in the input configuration or on command line, only it and its dependencies are considered for fetching. If no main repository is provided, the lexicographical first repository from the configuration is used. To perform the fetch for all repositories from the input configuration file, use the <b></b><b>--all</b><b></b> flag.</p>
<p>By default the first existing distribution directory is used as the output directory for writing the fetched archives on disk. If no existing distribution directory can be found an error is produced. To define an output directory that is independent of the given distribution directories, use the <b></b><b>-o</b><b></b> option.</p>
<p>Additionally, and only in <i>native mode</i>, the <b></b><b>--backup-to-remote</b><b></b> option can be used in combination with the <b></b><b>--remote-execution-address</b><b></b> argument to synchronize the locally fetched archives, as well as the <b></b><b>&quot;git tree&quot;</b><b></b> workspace roots, with a remote endpoint.</p> <h3>update</h3>
<p>This subcommand updates the specified repositories (possibly none) and prints the resulting updated configuration file to stdout.</p>
<p>Currently, <b></b><b>just-mr</b><b></b> can only update Git repositories and it will fail if a different repository type is given. The tool also fails if any of the given repository names are not found in the configuration file.</p>
<p>For Git repositories, the subcommand will replace the value for the <i></i><i>&quot;commit&quot;</i><i></i> field with the commit hash (as a string) found in the remote repository in the specified branch. The output configuration file will otherwise remain the same at the JSON level with the input configuration file.</p> <h3>gc-repo</h3>
<p>This subcommand rotates the generations of the repository cache. Every root used is added to the youngest generation. Therefore upon a call to <b></b><b>gc-repo</b><b></b> all roots are cleaned up that were not used since the last <b></b><b>gc-repo</b><b></b>.</p>
<p>If <b></b><b>--drop-only</b><b></b> is given, only the old generations are cleaned up, without rotation. In this way, storage can be reclaimed; this might be necessary as no perfect sharing happens between the repository generations.</p> <h3>do</h3>
<p>This subcommand is used as the canonical way of specifying justbuild arguments and calling <b></b><b>justbuild</b><b></b> via <b></b><b>execvp</b><b></b>(2). Any subsequent argument is unconditionally forwarded to <b></b><b>justbuild</b><b></b>. For <i>known</i> subcommands (<b></b><b>version</b><b></b>, <b></b><b>describe</b><b></b>, <b></b><b>analyse</b><b></b>, <b></b><b>build</b><b></b>, <b></b><b>install</b><b></b>, <b></b><b>install-cas</b><b></b>, <b></b><b>add-to-cas</b><b></b>, <b></b><b>rebuild</b><b></b>, <b></b><b>gc</b><b></b>), the <b></b><b>just-mr setup</b><b></b> step is performed first for those commands accepting a configuration and the produced configuration is prefixed to the provided arguments. The main repository for the <b></b><b>setup</b><b></b> step can be provided in the configuration or on the command line. If no main repository is provided, the lexicographical first repository from the configuration is used.</p>
<p>All logging arguments given to <b></b><b>just-mr</b><b></b> are passed to <b></b><b>justbuild</b><b></b> as early arguments. If log files are provided, an unconditional <b></b><b>--log-append</b><b></b> argument is passed as well, which ensures no log messages will get overwritten.</p>
<p>The <b></b><b>--local-launcher</b><b></b> argument is passed to <b></b><b>justbuild</b><b></b> as early argument for those <i>known</i> subcommands that accept it (build, install, rebuild).</p>
<p>The <b></b><b>--remote-execution-address</b><b></b>, <b></b><b>--remote-instance-name</b><b></b>, <b></b><b>--compatible</b><b></b>, and <b></b><b>--remote-serve-address</b><b></b> arguments are passed to <b></b><b>justbuild</b><b></b> as early arguments for those <i>known</i> subcommands that accept them (analyse, build, install-cas, add-to-cas, install, rebuild, traverse).</p>
<p>The <i>authentication options</i> given to <b></b><b>just-mr</b><b></b> are passed to <b></b><b>justbuild</b><b></b> as early arguments for those <i>known</i> subcommands that accept them, according to <b></b><b>justbuild</b><b></b>(1).</p> <h3><b></b><b>version</b><b></b>|<b></b><b>describe</b><b></b>|<b></b><b>analyse</b><b></b>|<b></b><b>build</b><b></b>|<b></b><b>install</b><b></b>|<b></b><b>install-cas</b><b></b>|<b></b><b>add-to-cas</b><b></b>|<b></b><b>rebuild</b><b></b>|<b></b><b>gc</b><b></b></h3>
<p>This subcommand is the explicit way of specifying <i>known</i> just subcommands and calling <b></b><b>justbuild</b><b></b> via <b></b><b>execvp</b><b></b>(2). The same description as for the <b></b><b>do</b><b></b> subcommand applies.</p> <h3><b></b><b>gc-repo</b><b></b></h3>
<p>Rotate the repository-root generations. In this way, all repository roots not needed since the the last call to <b></b><b>gc-repo</b><b></b> are purged and the corresponding disk space reclaimed.</p> <h2>EXIT STATUS</h2>
<p>The exit status of <b></b><b>just-mr</b><b></b> is one of the following values:</p>
<ul> <li>0: the command completed successfully</li> <li>64: setup succeeded, but exec failed</li> <li>65: any unspecified error occurred in just-mr</li> <li>66: unknown subcommand (internal implementation error of <b></b><b>just-mr</b><b></b>)</li> <li>67: error parsing the command-line arguments</li> <li>68: error parsing the configuration</li> <li>69: error during fetch</li> <li>70: error during update</li> <li>71: error during setup</li>
</ul>
<p>Any other exit code that does not have bit 64 set is a status value from <b></b><b>justbuild</b><b></b>, if <b></b><b>just-mr</b><b></b> is used as a launcher. See <b></b><b>justbuild</b><b></b>(1) for more details.</p> <h2>See also</h2>
<p><b></b><b>just-mrrc</b><b></b>(5), <b></b><b>just-mr-repository-config</b><b></b>(5), <b></b><b>just-repository-config</b><b></b>(5), <b></b><b>justbuild</b><b></b>(1)</p>
