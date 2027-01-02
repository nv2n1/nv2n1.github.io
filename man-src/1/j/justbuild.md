---
title: "justbuild(1)"
name: "justbuild"
section: "1"
letter: "j"
url: "/docs/linux/man/1-justbuild/"
description: "justbuild – a generic build tool"
---

<p>justbuild – a generic build tool</p> <h2>SYNOPSIS</h2>
<p>justbuild version</p><p>justbuild {analyse|build} [OPTION]... [[module] target]</p><p>justbuild install [OPTION]... -o OUTPUT_DIR [[module] target]</p><p>justbuild install-cas [OPTION]... OBJECT_ID</p><p>justbuild add-to-cas [OPTION]... PATH</p><p>justbuild describe [OPTION]... [[module] target]</p><p>justbuild rebuild [OPTION]... [[module] target]</p><p>justbuild traverse [OPTION]... -o OUTPUT_DIR -g GRAPH_FILE</p><p>justbuild gc [OPTION]...</p><p>justbuild execute [OPTION]...</p><p>justbuild serve SERVE_CONFIG_FILE</p><h2>DESCRIPTION</h2>
<p>Just is a generic multi-repository build system; language-specific knowledge is described in separate rule files. For every build action, the relative location of the inputs is independent of their physical location. This staging allows taking sources from different locations (logical repositories), including bare Git repositories. Targets are defined using JSON format, in proper files (by default, named <i></i><i>TARGETS</i><i></i>). Targets are uniquely identified by their name, the repository, and the module they belong to. A module is the relative path from the repository target root directory to a subdirectory containing a target file.</p>
<p>The module’s name of the targets defined at the target root level is the empty string. Specifying the correct repository, target root, module, and target name allows to process that target independently of the current working directory.</p>
<p>If the module is not specified on the command line, <b></b><b>justbuild</b><b></b> sets the module corresponding to the current working directory.</p>
<p>If a target is not specified, the lexicographically-first target, according to native byte order, is used. So, a target named with an empty string will always be the default target for that module.</p>
<p>If a target depends on other targets defined in other modules or repositories, <b></b><b>justbuild</b><b></b> will recursively visit all and only the required modules.</p>
<p>The main repository is the repository containing the target specified on the command line. The main repository can either be read from the multi-repository configuration file if it contains the key <i></i><i>&quot;main&quot;</i><i></i> or through the option <b></b><b>--main</b><b></b>. The command-line option <b></b><b>--main</b><b></b> overrides what is eventually read from the multi-repository configuration file. If neither the multi-repository configuration file contains the <i></i><i>&quot;main&quot;</i><i></i> key nor the <b></b><b>--main</b><b></b> option is provided, the lexicographical first repository from the multi-repository configuration file is used as main.</p>
<p>The <i></i><i>workspace_root</i><i></i> of the main repository is then defined as follows. If the option <b></b><b>--workspace-root</b><b></b> is provided, then <i></i><i>workspace_root</i><i></i> is set accordingly. If the option is not provided, <b></b><b>justbuild</b><b></b> checks if it is specified within the multi-repository configuration file. If it is, then it is set accordingly. If not, <b></b><b>justbuild</b><b></b> starts looking for a marker in the current directory first, then in all the parent directories until it finds one. The supported markers are</p>
<ul> <li><i></i><i>ROOT</i><i></i> file (can be empty, content is ignored)</li> <li><i></i><i>WORKSPACE</i><i></i> (can be empty, content is ignored)</li> <li><i></i><i>.git</i><i></i> (can be either a file - empty or not, content is ignored - or the famous directory)</li>
</ul>
<p>If it fails, <b></b><b>justbuild</b><b></b> errors out.</p>
<p>For non-main repositories, the <i></i><i>workspace_root</i><i></i> entry must be declared in the multi-repository configuration file.</p>
<p>Afterwards, <i></i><i>target_root</i><i></i>, <i></i><i>rule_root</i><i></i>, and <i></i><i>expression_root</i><i></i> directories for the main repository are set using the following strategy. If the corresponding command-line option is specified, then it is honored. Otherwise, it is read from the multi-repo configuration file. If it is not specified there, the default value is used. The default value of <i></i><i>target_root</i><i></i> is <i></i><i>workspace_root</i><i></i>, of <i></i><i>rule_root</i><i></i> is <i></i><i>target_root</i><i></i>, and of <i></i><i>expression_root</i><i></i> is <i></i><i>rule_root</i><i></i>.</p>
<p>Finally, the file names where <i>targets</i>, <i>rules</i>, and <i>expressions</i> are defined for the main repository. If the corresponding key is present in the multi-repository configuration file, it is set accordingly. If the user gives the corresponding command-line option, it overwrites what is eventually read from the configuration file. If they are not explicitly stated neither within the multi-repository configuration file nor on the command line, the default values are used, which are <i></i><i>TARGETS</i><i></i>, <i></i><i>RULES</i><i></i>, and <i></i><i>EXPRESSIONS</i><i></i>, respectively.</p>
<p>For non-main repositories (i.e., repositories defining targets required by the target given on the command line), <i></i><i>target_root</i><i></i>, <i></i><i>rule_root</i><i></i>, <i></i><i>expression_root</i><i></i>, and file names of targets, rules and expressions, if different from the default values, must be declared in the multi-repository configuration file.</p> <h2>SUBCOMMANDS</h2> <h3><b></b><b>version</b><b></b></h3>
<p>Print on stdout a JSON object providing version information about the version of the tool used. This JSON object will contain at least the following keys.</p>
<ul> <li><i></i><i>&quot;version&quot;</i><i></i> The version, as a list of numbers of length at least 3, following the usual convention that version numbers are compared lexicographically.</li> <li><i></i><i>&quot;suffix&quot;</i><i></i> The version suffix as a string. Generally, suffixes starting with a + symbol are positive offsets to the version, while suffixes starting with a <i></i><i>~</i><i></i> symbol are negative offsets.</li> <li><i></i><i>&quot;SOURCE_DATE_EPOCH&quot;</i><i></i> Either a number or <i></i><i>null</i><i></i>. If it is a number, it is the time, in seconds since the epoch, of the last commit that went into this binary. It is <i></i><i>null</i><i></i> if that time is not known (e.g., in development builds).</li>
</ul> <h3><b></b><b>analyse</b><b></b>|<b></b><b>build</b><b></b>|<b></b><b>install</b><b></b></h3>
<p>The subcommands <b></b><b>analyse</b><b></b>, <b></b><b>build</b><b></b>, and <b></b><b>install</b><b></b> are strictly related. In fact, from left to right, one is a subset of the other. <b></b><b>build</b><b></b> performs work on top of <b></b><b>analyse</b><b></b>, and <b></b><b>install</b><b></b> on top of <b></b><b>build</b><b></b>. When a user issues <b></b><b>build</b><b></b>, the <b></b><b>analyse</b><b></b> is called underneath. In particular, there is no need to run these three subcommands sequentially.</p> <h3><b></b><b>analyse</b><b></b></h3>
<p>analyse reads the target graph from <i></i><i>TARGETS</i><i></i> files for the given target, computes the action graph (required by e.g., <b></b><b>build</b><b></b>, <b></b><b>install</b><b></b>, <b></b><b>traverse</b><b></b>), and reports the artifacts, provides, and runfiles of the analysed target.</p>
<p>In short, the <b></b><b>analyse</b><b></b> subcommand identifies all the steps required to <b></b><b>build</b><b></b> a given target without actually performing those steps.</p>
<p>This subcommand, issued with proper flags, can dump in JSON format artifacts, action graph, nodes, actions, (transitive) targets (both named and anonymous), and trees.</p> <h3><b></b><b>build</b><b></b></h3>
<p>This subcommand performs the actions contained in the action graph computed through the <b></b><b>analyse</b><b></b> phase.</p>
<p>If building locally, the building process is performed in temporary separate directories to allow for staging according to the logical path described in the <i></i><i>TARGETS</i><i></i> file. Since artifacts are only stored in the CAS, the user has to use either the <b></b><b>install</b><b></b> or <b></b><b>install-cas</b><b></b> subcommand to get them.</p>
<p><b></b><b>justbuild</b><b></b> allows for both local (i.e., on the same machine where <b></b><b>justbuild</b><b></b> is used) and remote compilation (i.e., by sending requests over a TCP connection, e.g., to a different machine, cluster or cloud infrastructure). In case of a remote compilation, artifacts are compiled remotely and stored in the remote CAS. <b></b><b>install</b><b></b> and <b></b><b>install-cas</b><b></b> subcommands can be used to locally fetch and stage the desired artifacts.</p> <h3><b></b><b>install</b><b></b></h3>
<p>The <b></b><b>install</b><b></b> subcommand determines which (if any) actions need to be (re)done and issues the command to (re)run them. Then, it installs the artifacts (stored in the local or remote CAS) of the processed target under the given <i></i><i>OUTPUT_DIR</i><i></i> (set by option <b></b><b>-o</b><b></b>) honoring the logical path (aka, staging). If the output path does not exist, it will create all the necessary folders and subfolders. If files are already present, they will be overwritten.</p> <h3><b></b><b>rebuild</b><b></b></h3>
<p>This subcommand inspects if builds are fully reproducible or not (e.g., time stamps are used). It simply rebuilds and compares artifacts to the cached build reporting actions with different output. To do so in a meaningful way, it requires that previous build is already in the cache (local or remote).</p> <h3><b></b><b>describe</b><b></b></h3>
<p>The <b></b><b>describe</b><b></b> subcommand allows for describing the rule generating a target. The rule is resolved in precisely the same way as during the analysis. The doc-strings (if any) from the rule definition (if user-defined) are reported, together with a summary of the declared fields and their types. The multi-repository configuration is honored in the same way as during <b></b><b>analyse</b><b></b> and <b></b><b>build</b><b></b>; in particular, the rule definition can also reside in a git-tree root.</p> <h3><b></b><b>install-cas</b><b></b></h3>
<p><b></b><b>install-cas</b><b></b> fetches artifacts from CAS (Content Addressable Storage) by means of their <i></i><i>OBJECT_ID</i><i></i> (object identifier). The canonical format of an object identifier is <i></i><i>[&lt;hash&gt;:&lt;size&gt;:&lt;type&gt;]</i><i></i>; however, when parsing an object identifier, <b></b><b>install-cas</b><b></b> uses the following default rules, to make usage simpler.</p>
<ul> <li>The square brackets are optional.</li> <li>If the size is missing (e.g., because the argument contains no colon), or cannot be parsed as a number, this is not an error, and the value 0 is assumed. While this is almost never the correct size, many CAS implementations, including the local CAS of justbuild itself, ignore the size for lookups.</li> <li>From the type, only the first letter (<i></i><i>f</i><i></i> for non-executable file, <i></i><i>x</i><i></i> for executable file, and <i></i><i>t</i><i></i> for tree) is significant; the rest is ignored. If the type is missing (e.g., because the argument contains less than two colons), or its first letter is not one of the valid ones, <i></i><i>f</i><i></i> is assumed.</li>
</ul>
<p>Depending on whether the output path is set or not, the behavior is different.</p> <h3>Output path is omitted</h3>
<p>If the output path is omitted, it prints the artifact content to stdout and if the artifact is a tree, it will print a human readable description.</p> <h3>Output path is set</h3>
<dl> 
<dt>1.</dt> 
<dd>Output path does not exist</dd>
</dl> <p>The artifact will be staged to that path. If artifact is a file, the installed one will have the name of the output path. If the artifact is a tree, it will create a directory named like the output path, and will stage all the entries (subtrees included) under that directory.</p> <dl> 
<dt>2.</dt> 
<dd>Output path exists and it is a directory</dd>
</dl> <p>If the artifact is a tree, a directory named with the hash of tree itself is created under the output path, and all the entries and subtrees are installed inside the hash-named directory.</p>
<p>If the artifact is a file, it is installed under the output path and named according to the hash of the artifact itself.</p> <dl> 
<dt>3.</dt> 
<dd>Output path exists and it is a file</dd>
</dl> <p>If the artifact is a file, it will replace the existing file. If the artifact is a tree, it will cause an error.</p> <h3><b></b><b>add-to-cas</b><b></b></h3>
<p><b></b><b>add-to-cas</b><b></b> adds a file or directory to the local CAS and reports the hash (without size or type information) on stdout. If a remote endpoint is given, the object is also uploaded there. A main use case of this command is to simplify the setup of &quot;git tree&quot; repositories, where it can also avoid checking out a repository of a foreign version-control system twice.</p> <h3><b></b><b>traverse</b><b></b></h3>
<p>It allows for the building and staging of requested artifacts from a well-defined <i></i><i>GRAPH_FILE</i><i></i>. See <b></b><b>just-graph-file</b><b></b>(5) for more details.</p> <h3><b></b><b>gc</b><b></b></h3>
<p>The <b></b><b>gc</b><b></b> subcommand triggers garbage collection of the local cache. More precisely, it rotates the cache and CAS generations. During a build, upon cache hit, everything related to that cache hit is uplinked to the youngest generation; therefore, upon a call to <b></b><b>gc</b><b></b> everything not referenced since the last call to <b></b><b>gc</b><b></b> is purged and the corresponding disk space reclaimed.</p>
<p>Additionally, and before doing generation rotation, - left-over temporary directories (e.g., from interrupted justbuild invocations) are removed, and - large files are split and only the chunks and the information how to assemble the file from the chunks are kept; in this way disk space is saved without losing information.</p>
<p>As the non-rotating tasks can be useful in their own right, the --no-rotate option can be used to request only the clean-up tasks that do not lose information.</p>
<p>If it is necessary to remove the entire cache, the --all option can be used to skip generation rotation and splitting of large files. In this scenario, all cache generations get removed starting from the oldest generation.</p>
<p>--no-rotate and --all are incompatible options.</p> <h3><b></b><b>execute</b><b></b></h3>
<p>This subcommand starts a single node remote execution service, honoring the just native remote protocol.</p>
<p>If the flag <b></b><b>--compatible</b><b></b> is provided, the execution service will honor the original remote build execution protocol.</p> <h3><b></b><b>serve</b><b></b></h3>
<p>This subcommand starts a service that provides target dependencies needed for a remote execution build. It expects as its only and mandatory argument the path to a configuration file, following the format described in <b></b><b>just-serve-config</b><b></b>(5).</p> <h2>OPTIONS</h2> <h3>Generic program information</h3>
<p><b></b><b>-h</b><b></b>, <b></b><b>--help</b><b></b></p>
<p>Output a usage message and exit.</p>
<p>Supported by: all subcommands.</p> <h3>Compatibility options</h3>
<p><b></b><b>--compatible</b><b></b></p>
<p>At increased computational effort, be compatible with the original remote build execution protocol. As the change affects identifiers, the flag must be used consistently for all related invocations.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse|execute.</p> <h3>Build configuration options</h3>
<p><b></b><b>--action-timeout</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Action timeout in seconds. (Default: 300). The timeout is honored only for the remote build.</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>-c</b><b></b>, <b></b><b>--config</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to configuration file.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>-C</b><b></b>, <b></b><b>--repository-config</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to configuration file for multi-repository builds. See <b></b><b>just-repository-config</b><b></b>(5) for more details.</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p>
<p><b></b><b>-D</b><b></b>, <b></b><b>--defines</b><b></b> <i></i><i>JSON</i><i></i></p>
<p>Defines, via an in-line JSON object a configuration to overlay (in the sense of <i></i><i>map_union</i><i></i>) to the configuration obtained by the <b></b><b>--config</b><b></b> option. If <b></b><b>-D</b><b></b> is given several times, the <b></b><b>-D</b><b></b> options overlay in the order they are given on the command line.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--request-action-input</b><b></b> <i></i><i>ACTION</i><i></i></p>
<p>Modify the request to be, instead of the analysis result of the requested target, the input stage of the specified action as artifacts, with empty runfiles and a provides map providing the remaining information about the action, in particular as <i></i><i>&quot;cmd&quot;</i><i></i> the arguments vector and <i></i><i>&quot;env&quot;</i><i></i> the environment.</p>
<p>An action can be specified in the following ways</p>
<ul> <li>an action identifier prefixed by the <i></i><i>%</i><i></i> character</li> <li>a number prefixed by the <i></i><i>#</i><i></i> character (note that it requires quoting on most shells). This specifies the action with that index of the actions associated directly with that target; the indices start from 0 onwards, and negative indices count from the end of the array of actions.</li> <li>an action identifier or number without prefix, provided the action identifier does not start with either <i></i><i>%</i><i></i> or <i></i><i>#</i><i></i> and the number does not happen to be a valid action identifier.</li>
</ul>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--expression-file-name</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Name of the expressions file.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--expression-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path of the expression files’ root directory. Default: Same as <b></b><b>--rule-root</b><b></b>.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>-L</b><b></b>, <b></b><b>--local-launcher</b><b></b> <i></i><i>JSON_ARRAY</i><i></i></p>
<p>JSON array with the list of strings representing the launcher to prepend actions’ commands before being executed locally. Default value: <i></i><i>[&quot;env&quot;, &quot;--&quot;]</i><i></i></p>
<p>Supported by: analyse|build|install|rebuild|traverse|execute.</p>
<p><b></b><b>--local-build-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Root for local CAS, cache, and build directories. The path will be created if it does not exist already.</p>
<p>Supported by: add-to-cas|build|describe|install-cas|install|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--main</b><b></b> <i></i><i>NAME</i><i></i></p>
<p>The repository to take the target from.</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p>
<p><b></b><b>--rule-file-name</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Name of the rules file.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--rule-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path of the rule files’ root directory. Default: Same as <b></b><b>--target-root</b><b></b></p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--target-file-name</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Name of the targets file.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>--target-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path of the target files’ root directory. Default: Same as <b></b><b>--workspace-root</b><b></b></p>
<p>Supported by: analyse|build|describe|install|rebuild.</p>
<p><b></b><b>-w</b><b></b>, <b></b><b>--workspace-root</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path of the workspace’s root directory.</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p> <h3>General output options</h3>
<p><b></b><b>--dump-artifacts-to-build</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>File path for writing the artifacts to build to. Output format is JSON map with staging path as key, and intentional artifact description as value.</p>
<p>Supported by: analyse|build|install|rebuild.</p>
<p><b></b><b>--dump-artifacts</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump artifacts generated by the given target. Using <i></i><i>-</i><i></i> as PATH, it is interpreted as stdout. Note that, passing <i></i><i>.</i><i></i>/<i></i><i>-</i><i></i> will instead create a file named <i></i><i>-</i><i></i> in the current directory. Output format is JSON map with staging path as key, and object id description (hash, type, size) as value. Each artifact is guaranteed to be <i></i><i>KNOWN</i><i></i> in CAS. Therefore, this option cannot be used with <b></b><b>analyse</b><b></b>.</p>
<p>Supported by: build|install|rebuild|traverse.</p>
<p><b></b><b>--profile</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Write a profile to the specified path. See <b></b><b>just-profile</b><b></b>(5) for details on the format.</p>
<p>Supported by: analyse|build|install|rebuild|describe.</p>
<p><b></b><b>--dump-graph</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>File path for writing the action graph description to. See <b></b><b>just-graph-file</b><b></b>(5) for more details.</p>
<p>Supported by: analyse|build|install|rebuild.</p>
<p><b></b><b>--dump-plain-graph</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>File path for writing the action graph description to, however without the additional &quot;origins&quot; key. See <b></b><b>just-graph-file</b><b></b>(5) for more details.</p>
<p>Supported by: analyse|build|install|rebuild.</p>
<p><b></b><b>-f</b><b></b>, <b></b><b>--log-file</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to local log file. <b></b><b>justbuild</b><b></b> will store the information printed on stderr in the log file along with the thread id and timestamp when the output has been generated.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install|install-cas|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--log-limit</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Log limit (higher is more verbose) in interval [0,6] (Default: 3).</p>
<p>Supported by: add-to-cas|analyse|build|describe|install|install-cas|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--restrict-stderr-log-limit</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Restrict logging on console to the minimum of the specified <b></b><b>--log-limit</b><b></b> and the value specified in this option. The default is to not additionally restrict the log level at the console.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install|install-cas|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--plain-log</b><b></b></p>
<p>Do not use ANSI escape sequences to highlight messages.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install|install-cas|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--log-append</b><b></b></p>
<p>Append messages to log file instead of overwriting existing.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install|install-cas|rebuild|traverse|gc|execute.</p>
<p><b></b><b>--expression-log-limit</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>In error messages, truncate the entries in the enumeration of the active environment, as well as the expression to be evaluated, to the specified number of characters (default: 320).</p>
<p>Supported by: analyse|build|install.</p>
<p><b></b><b>--serve-errors-log</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to local file in which <b></b><b>justbuild</b><b></b> will write, in machine readable form, the references to all errors that occurred on the serve side. More precisely, the value will be a JSON array with one element per failure, where the element is a pair (array of length 2) consisting of the configured target (serialized, as usual, as a pair of qualified target name an configuration) and a string with the hex representation of the blob identifier of the log; the log itself is guaranteed to be available on the remote-execution side.</p>
<p>Supported by: analyse|build|install.</p>
<p><b></b><b>-P</b><b></b>, <b></b><b>--print-to-stdout</b><b></b> <i></i><i>LOGICAL_PATH</i><i></i></p>
<p>After building, print the specified artifact to stdout.</p>
<p>Supported by: build|install|rebuild|traverse.</p>
<p><b></b><b>-p</b><b></b>, <b></b><b>--print-unique-artifact</b><b></b></p>
<p>After building, print the unique artifact to stdout, if any. If the option <b></b><b>-P</b><b></b> is given or the number of artifacts is not precisely one, this option has no effect.</p>
<p>Supported by: build|install|rebuild|traverse.</p>
<p><b></b><b>-s</b><b></b>, <b></b><b>--show-runfiles</b><b></b></p>
<p>Do not omit runfiles in build report.</p>
<p>Supported by: build|install|rebuild|traverse.</p>
<p><b></b><b>--target-cache-write-strategy</b><b></b> <i></i><i>STRATEGY</i><i></i></p>
<p>Strategy for creating target-level cache entries. Supported values are</p>
<ul> <li><i></i><i>sync</i><i></i> Synchronize the artifacts of the export targets and write target-level cache entries. This is the default behaviour.</li> <li><i></i><i>split</i><i></i> Synchronize the artifacts of the export targets, using blob splitting if the remote-execution endpoint supports it, and write target-level cache entries. As opposed to the default strategy, additional entries (the chunks) are created in the CAS, but subsequent syncs of similar blobs might need less traffic.</li> <li><i></i><i>disable</i><i></i> Do not write any target-level cache entries. As no artifacts have to be synced, this can be useful for one-off builds of a project or when the connection to the remote-execution endpoint is behind a very slow network.</li>
</ul>
<p>Supported by: build|install|rebuild.</p> <h3>Output dir and path</h3>
<p><b></b><b>-o</b><b></b>, <b></b><b>--output-dir</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path of the directory where outputs will be copied. If the output path does not exist, it will create all the necessary folders and subfolders. If the artifacts have been already staged, they will be overwritten.</p>
<p>Required by: install|traverse.</p>
<p><b></b><b>-o</b><b></b>, <b></b><b>--output-path</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Install path for the artifact. Refer to <b></b><b>install-cas</b><b></b> section for more details.</p>
<p>Supported by: install-cas.</p>
<p><b></b><b>--archive</b><b></b></p>
<p>Instead of installing the requested tree, install an archive with the content of the tree. It is a user error to specify <b></b><b>--archive</b><b></b> and not request a tree.</p>
<p>Supported by: install-cas.</p>
<p><b></b><b>--raw-tree</b><b></b></p>
<p>When installing a tree to stdout, i.e., when no option <b></b><b>-o</b><b></b> is given, dump the raw tree rather than a pretty-printed version. This option is ignored if <b></b><b>--archive</b><b></b> is given.</p>
<p>Supported by: install-cas.</p>
<p><b></b><b>-P</b><b></b>, <b></b><b>--sub-object-path</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Instead of the specified tree object take the object at the specified logical path inside.</p>
<p>Supported by: install-cas.</p>
<p><b></b><b>--remember</b><b></b></p>
<p>Ensure that all installed artifacts are available in local CAS as well, even when using remote execution.</p>
<p>Supported by: install|traverse|install-cas.</p> <h3>Parallelism options</h3>
<p><b></b><b>-J</b><b></b>, <b></b><b>--build-jobs</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Number of jobs to run during build phase. Default: same as <b></b><b>--jobs</b><b></b>.</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>-j</b><b></b>, <b></b><b>--jobs</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Number of jobs to run. Default: Number of cores.</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p> <h3>Remote execution options</h3>
<p>As remote execution properties shard the target-level cache, they are also available for analysis. In this way, the same action identifiers can be achieved despite the extensional projection inherent to target level caching, e.g., in conjunction with <b></b><b>--request-action-input</b><b></b>.</p>
<p><b></b><b>--remote-execution-property</b><b></b> <i></i><i>KEY</i><i></i>:<i></i><i>VAL</i><i></i></p>
<p>Property for remote execution as key-value pair. Specifying this option multiple times will accumulate pairs. If multiple pairs with the same key are given, the latest wins.</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>-r</b><b></b>, <b></b><b>--remote-execution-address</b><b></b> <i></i><i>NAME</i><i></i>:<i></i><i>PORT</i><i></i></p>
<p>Address of the remote execution service.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse.</p>
<p><b></b><b>--remote-instance-name</b><b></b> <i></i><i>NAME</i><i></i> Value to pass as instance_name in the remote execution API.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse.</p>
<p><b></b><b>--endpoint-configuration</b><b></b> FILE</p>
<p>File containing a description on how to dispatch to different remote-execution endpoints based on the execution properties. The format is a JSON list of pairs (lists of length two) of an object of strings and a string. The first entry describes a condition (the remote-execution properties have to agree on the domain of this object), the second entry is a remote-execution address in the NAME:PORT format as for the <b></b><b>-r</b><b></b> option. The first matching entry (if any) is taken; if none matches, the default execution endpoint is taken (either as specified by <b></b><b>-r</b><b></b>, or local execution if no endpoint is specified).</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>--max-attempts</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>If a remote procedure call (rpc) returns grpc::StatusCode::UNAVAILABLE, that rpc is retried at most <i></i><i>NUM</i><i></i> times. (Default: 1, i.e., no retry).</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p>
<p><b></b><b>--initial-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Before retrying the second time, the client will wait the given amount of seconds plus a jitter, to better distribute the workload. (Default: 1).</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p>
<p><b></b><b>--max-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>From the third attempt (included) on, the backoff time is doubled at each attempt, until it exceeds the max-backoff-seconds parameter. From that point, the waiting time is computed as max-backoff-seconds plus a jitter. (Default: 60)</p>
<p>Supported by: analyse|build|describe|install|rebuild|traverse.</p>
<p><b></b><b>--max-attempts</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>If a remote procedure call (rpc) returns grpc::StatusCode::UNAVAILABLE, that rpc is retried at most <i></i><i>NUM</i><i></i> times. (Default: 1, i.e., no retry).</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>--initial-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>Before retrying the second time, the client will wait the given amount of seconds plus a jitter, to better distribute the workload. (Default: 1).</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p>
<p><b></b><b>--max-backoff-seconds</b><b></b> <i></i><i>NUM</i><i></i></p>
<p>From the third attempt (included) on, the backoff time is doubled at each attempt, until it exceeds the max-backoff-seconds parameter. From that point, the waiting time is computed as max-backoff-seconds plus a jitter. (Default: 60)</p>
<p>Supported by: analyse|build|install|rebuild|traverse.</p> <h3>Remote serve options</h3>
<p><b></b><b>-R</b><b></b>, <b></b><b>--remote-serve-address</b><b></b> <i></i><i>NAME</i><i></i>:<i></i><i>PORT</i><i></i></p>
<p>Address of the remote execution service.</p>
<p>Supported by: analyse|build|describe|install|rebuild.</p> <h3>Authentication options</h3>
<p>Only TLS and mutual TLS (mTLS) are supported.</p>
<p><b></b><b>--tls-ca-cert</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS CA certificate that is trusted to sign the server certificate.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse|execute.</p>
<p><b></b><b>--tls-client-cert</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS client certificate to enable mTLS. It must be passed in conjunction with <b></b><b>--tls-client-key</b><b></b> and <b></b><b>--tls-ca-cert</b><b></b>.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse.</p>
<p><b></b><b>--tls-client-key</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Path to a TLS client key to enable mTLS. It must be passed in conjunction with <b></b><b>--tls-client-cert</b><b></b> and <b></b><b>--tls-ca-cert</b><b></b>.</p>
<p>Supported by: add-to-cas|analyse|build|describe|install-cas|install|rebuild|traverse.</p> <h3><b></b><b>analyse</b><b></b> specific options</h3>
<p><b></b><b>--dump-actions</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump actions to file. <i></i><i>-</i><i></i> is treated as stdout. Output is a list of action descriptions, in JSON format, for the given target.</p>
<p><b></b><b>--dump-anonymous</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump anonymous targets to file. <i></i><i>-</i><i></i> is treated as stdout. Output is a JSON map, for all transitive targets, with two entries: <i></i><i>nodes</i><i></i> and <i></i><i>rule_maps</i><i></i>. The former contains maps between node id and the node description. <i></i><i>rule_maps</i><i></i> states the maps between the <i></i><i>mode_type</i><i></i> and the rule to use in order to make a target out of the node.</p>
<p><b></b><b>--dump-blobs</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump blobs to file. <i></i><i>-</i><i></i> is treated as stdout. The term <i></i><i>blob</i><i></i> identifies a collection of strings that the execution back end should be aware of before traversing the action graph. A blob, will be referred to as a <i></i><i>KNOWN</i><i></i> artifact in the action graph.</p>
<p><b></b><b>--dump-nodes</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump nodes of only the given target to file. <i></i><i>-</i><i></i> is treated as stdout. Output is a JSON map between node id and its description.</p>
<p><b></b><b>--dump-vars</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump configuration variables to file. <i></i><i>-</i><i></i> is treated as stdout. The output is a JSON list of those variable names (in lexicographic order) at which the configuration influenced the analysis of this target. This might contain variables unset in the configuration if the fact that they were unset (and hence treated as the default <i></i><i>null</i><i></i>) was relevant for the analysis of that target.</p>
<p><b></b><b>--dump-targets</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump all transitive targets to file for the given target. <i></i><i>-</i><i></i> is treated as stdout. Output is a JSON map of all targets encoded as tree by their entity name:</p>
<dl> 
 
<dd> <pre>{ &quot;#&quot;: // anonymous targets
  { &quot;&lt;rule_map_id&gt;&quot;:
    { &quot;&lt;node_id&gt;&quot;: [&quot;&lt;serialized config1&gt;&quot;, ...] } // all configs this target is configured with
  }
, &quot;@&quot;: // &quot;normal&quot; targets
  { &quot;&lt;repo&gt;&quot;:
    { &quot;&lt;module&gt;&quot;:
      { &quot;&lt;target&gt;&quot;: [&quot;&lt;serialized config1&gt;&quot;, ...] } // all configs this target is configured with
    }
  }
}
    </pre> </dd>
</dl>
<p><b></b><b>--dump-export-targets</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump all transitive targets to file for the given target that are export targets. <i></i><i>-</i><i></i> is treated as stdout. The output format is the same as for <b></b><b>--dump-targets</b><b></b>.</p>
<p><b></b><b>--dump-targets-graph</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump the graph of configured targets to a file (even if it is called <i></i><i>-</i><i></i>). In this graph, only non-source targets are reported. The graph is represented as a JSON object. The keys are the nodes of the graph, and for each node, the value is a JSON object containing the different kind of dependencies (each represented as a list of nodes).</p>
<ul> <li><i></i><i>&quot;declared&quot;</i><i></i> are the dependencies coming from the target fields in the definition of the target</li> <li><i></i><i>&quot;implicit&quot;</i><i></i> are the dependencies implicit from the rule definition</li> <li><i></i><i>&quot;anonymous&quot;</i><i></i> are the dependencies on anonymous targets implicitly referenced during the evaluation of that rule</li>
</ul>
<p>While the node names are strings (so that they can be keys in a JSON object), they can themselves be decoded as JSON and in this way precisely name the configured target. More precisely, the JSON decoding of a node name is a list of length two, with the first entry being the target name (as <i></i><i>[&quot;@&quot;, repo, module, target]</i><i></i> or <i></i><i>[&quot;#&quot;, rule_map_id, node_id]</i><i></i>) and the second entry the effective configuration.</p>
<p><b></b><b>--dump-trees</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump trees and all subtrees of the given target to file. <i></i><i>-</i><i></i> is treated as stdout. Output is a JSON map between tree ids and the corresponding artifact map, which maps the path to the artifact description.</p>
<p><b></b><b>--dump-provides</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump the provides map of the given target to file. <i></i><i>-</i><i></i> is treated as stdout. The output is a JSON object mapping the providers to their values, serialized as JSON; in particular, artifacts are replaced by a JSON object with their intensional description. Therefore, the dumped JSON is not uniquely readable, but requires an out-of-band understanding where artifacts are to be expected.</p>
<p><b></b><b>--dump-result</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump the result of the analysis for the requested target to file. <i></i><i>-</i><i></i> is treated as stdout. The output is a JSON object with the keys <i></i><i>&quot;artifacts&quot;</i><i></i>, <i></i><i>&quot;provides&quot;</i><i></i>, and <i></i><i>&quot;runfiles&quot;</i><i></i>.</p>
<p><b></b><b>--dump-provides</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump the provides map of the given target to file. <i></i><i>-</i><i></i> is treated as stdout. The output is a JSON object mapping the providers to their values, serialized as JSON; in particular, artifacts are replaced by a JSON object with their intensional description. Therefore, the dumped JSON is not uniquely readable, but requires an out-of-band understanding where artifacts are to be expected.</p> <h3><b></b><b>rebuild</b><b></b> specific options</h3>
<p><b></b><b>--vs</b><b></b> <i></i><i>NAME</i><i></i>:<i></i><i>PORT</i><i></i>|<i></i><i>&quot;local&quot;</i><i></i></p>
<p>Cache endpoint to compare against (use <i></i><i>&quot;local&quot;</i><i></i> for local cache).</p>
<p><b></b><b>--dump-flaky</b><b></b> <i></i><i>PATH</i><i></i></p>
<p>Dump flaky actions to file.</p> <h3><b></b><b>add-to-cas</b><b></b> specific options</h3>
<p><b></b><b>--follow-symlinks</b><b></b></p>
<p>Resolve the positional argument to not be a symbolic link by following symbolic links. The default is to add the link itself, i.e., the string obtained by <b></b><b>readlink</b><b></b>(2), as blob.</p>
<p><b></b><b>--resolve-special</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>When adding a directory to CAS, resolve any special filesystem entries based on the strategy denoted by the string value specified. Special entries are all those which are neither file, executables, or directories. If option is missing or a non-supported value is provided, the default behavior is used, in which only non-upwards symlinks are accepted and stored unresolved.</p>
<p>Currently accepted values: - <i></i><i>&quot;ignore&quot;</i><i></i>: all special entries are ignored - <i></i><i>&quot;tree-upwards&quot;</i><i></i>: accept only symlinks with a target path pointing inside the location directory and resolve the ones that are upwards - <i></i><i>&quot;tree-all&quot;</i><i></i>: accept only symlinks with a target path pointing inside the location directory and resolve all of them - <i></i><i>&quot;all&quot;</i><i></i>: unconditionally accept and resolve all symlinks</p> <h3><b></b><b>traverse</b><b></b> specific options</h3>
<p><b></b><b>-a</b><b></b>, <b></b><b>--artifacts</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>JSON maps between relative path where to copy the artifact and its description (as JSON object as well).</p>
<p><b></b><b>-g</b><b></b>, <b></b><b>--graph-file</b><b></b> <i></i><i>TEXT</i><i></i> <i></i><i>[[REQUIRED]]</i><i></i></p>
<p>Path of the file containing the description of the actions. See <b></b><b>just-graph-file</b><b></b>(5) for more details.</p>
<p><b></b><b>--git-cas</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Path to a Git repository, containing blobs of potentially missing <i></i><i>KNOWN</i><i></i> artifacts.</p> <h3><b></b><b>describe</b><b></b> specific options</h3>
<p><b></b><b>--json</b><b></b></p>
<p>Omit pretty-printing and describe rule in JSON format.</p>
<p><b></b><b>--rule</b><b></b></p>
<p>Module and target arguments refer to a rule instead of a target.</p> <h3><b></b><b>execute</b><b></b> specific options</h3>
<p><b></b><b>-p</b><b></b>, <b></b><b>--port</b><b></b> <i></i><i>INT</i><i></i></p>
<p>Execution service will listen to this port. If unset, the service will listen to the first available one.</p>
<p><b></b><b>--info-file</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Write the used port, interface, and pid to this file in JSON format. If the file exists, it will be overwritten.</p>
<p><b></b><b>-i</b><b></b>, <b></b><b>--interface</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Interface to use. If unset, the loopback device is used.</p>
<p><b></b><b>--pid-file</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Write pid to this file in plain txt. If the file exists, it will be overwritten.</p>
<p><b></b><b>--tls-server-cert</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Path to the TLS server certificate.</p>
<p><b></b><b>--tls-server-key</b><b></b> <i></i><i>TEXT</i><i></i></p>
<p>Path to the TLS server key.</p>
<p><b></b><b>--log-operations-threshold</b><b></b> <i></i><i>INT</i><i></i></p>
<p>Once the number of operations stored exceeds twice <i></i><i>2^n</i><i></i>, where <i></i><i>n</i><i></i> is given by the option <b></b><b>--log-operations-threshold</b><b></b>, at most <i></i><i>2^n</i><i></i> operations will be removed, in a FIFO scheme. If unset, defaults to 14. Must be in the range [0,63].</p> <h3><b></b><b>gc</b><b></b> specific options</h3>
<p><b></b><b>--no-rotate</b><b></b></p>
<p>Do not rotate garbage-collection generations. Instead, only carry out clean up tasks that do not affect what is stored in the cache. Incompatible with --all.</p>
<p><b></b><b>--all</b><b></b> Do not rotate garbage-collection generations and do not split large files. Instead, remove all cache generations at once. Incompatible with --no-rotate.</p> <h2>EXIT STATUS</h2>
<p>The exit status of <b></b><b>justbuild</b><b></b> is one of the following values:</p>
<ul> <li>0: the command completed successfully</li> <li>1: the command failed due to a failing build action</li> <li>2: the command successfully parsed all the needed files (e.g., <i></i><i>TARGETS</i><i></i>), successfully compiled the eventually required objects, but the generation of some artifacts failed (e.g., a test failed).</li> <li>8: the command failed due to an error during analysis (e.g., missing or malformed <i></i><i>TARGETS</i><i></i> files, assertion errors during analysis, cyclic dependencies)</li> <li>16: the command failed due to some problems related to the build environment (e.g., local build root inaccessible, credentials for remote endpoint not accessible)</li> <li>32: the tool was invoked in a syntactically malformed way (e.g., failure parsing the command line)</li>
</ul> <h2>See also</h2>
<p><b></b><b>just-repository-config</b><b></b>(5), <b></b><b>just-serve-config</b><b></b>(5), <b></b><b>just-graph-file</b><b></b>(5), <b></b><b>just-profile</b><b></b>(5), <b></b><b>just-mr</b><b></b>(1)</p>
