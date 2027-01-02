---
title: "nix-store-query(1)"
name: "nix-store-query"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-store-query/"
description: "nix-store --query – display information about store paths"
---

<p>nix-store --query - display information about store paths</p> <h2>Synopsis</h2>
<pre><code>nix-store {--query | -q} {--outputs | --requisites | -R | --references | --referrers | --referrers-closure | --deriver | -d | --valid-derivers | --graph | --tree | --binding name | -b name | --hash | --size | --roots} [--use-output] [-u] [--force-realise] [-f] paths…</code></pre><h2>Description</h2>
<p>The operation --query displays various bits of information about the store paths . The queries are described below. At most one query can be specified. The default query is --outputs.</p>
<p>The paths <i>paths</i> may also be symlinks from outside of the Nix store, to the Nix store. In that case, the query is applied to the target of the symlink.</p> <h2>Common query options</h2>
<dl> 
<dt>•</dt> 
<dd>--use-output / -u</dd>
<dd>For each argument to the query that is a <b>store derivation</b>, apply the query to the output path of the derivation instead.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--force-realise / -f</dd>
<dd>Realise each argument to the query first (see <b></b>nix-store --realise).</dd></dl> <h2>Queries</h2>
<dl> 
<dt>•</dt> 
<dd>--outputs</dd>
<dd>Prints out the <b>output paths</b> of the store derivations <i>paths</i>. These are the paths that will be produced when the derivation is built.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--references</dd>
<dd>Prints the set of <b>references</b> of the store paths <i>paths</i>, that is, their immediate dependencies. (For <i>all</i> dependencies, use --requisites.)</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--requisites / -R</dd>
<dd>Prints out the set of <b></b><i>requisites</i> (better known as the <b>closure</b>) of the store path <i>paths</i>.</dd> 
 
<dd>This query has one option:</dd></dl> <dl> 
<dt>•</dt> 
<dd>--include-outputs Also include the existing output paths of <b>store derivation</b>s, and their closures.</dd>
<dd>This query can be used to implement various kinds of deployment. A <i>source deployment</i> is obtained by distributing the closure of a store derivation. A <i>binary deployment</i> is obtained by distributing the closure of an output path. A <i>cache deployment</i> (combined source/binary deployment, including binaries of build-time-only dependencies) is obtained by distributing the closure of a store derivation and specifying the option --include-outputs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--referrers</dd>
<dd>Prints the set of <b></b><i>referrers</i> of the store paths <i>paths</i>, that is, the store paths currently existing in the Nix store that refer to one of <i>paths</i>. Note that contrary to the references, the set of referrers is not constant; it can change as store paths are added or removed.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--referrers-closure</dd>
<dd>Prints the closure of the set of store paths <i>paths</i> under the <b>referrers relation</b>; that is, all store paths that directly or indirectly refer to one of <i>paths</i>. These are all the path currently in the Nix store that are dependent on <i>paths</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--deriver / -d</dd>
<dd>Prints the <b>deriver</b> that was used to build the store paths <i>paths</i>. If the path has no deriver (e.g., if it is a source file), or if the deriver is not known (e.g., in the case of a binary-only deployment), the string unknown-deriver is printed. The returned deriver is not guaranteed to exist in the local store, for example when <i>paths</i> were substituted from a binary cache. Use --valid-derivers instead to obtain valid paths only.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--valid-derivers</dd>
<dd>Prints a set of derivation files (.drv) which are supposed produce said paths when realized. Might print nothing, for example for source paths or paths substituted from a binary cache.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--graph</dd>
<dd>Prints the references graph of the store paths <i>paths</i> in the format of the dot tool of AT&amp;T's <b>Graphviz</b> <b>package</b>. This can be used to visualise dependency graphs. To obtain a build-time dependency graph, apply this to a store derivation. To obtain a runtime dependency graph, apply it to an output path.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--tree</dd>
<dd>Prints the references graph of the store paths <i>paths</i> as a nested ASCII tree. References are ordered by descending closure size; this tends to flatten the tree, making it more readable. The query only recurses into a store path when it is first encountered; this prevents a blowup of the tree representation of the graph.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--graphml</dd>
<dd>Prints the references graph of the store paths <i>paths</i> in the <b>GraphML</b> file format. This can be used to visualise dependency graphs. To obtain a build-time dependency graph, apply this to a <b>store derivation</b>. To obtain a runtime dependency graph, apply it to an output path.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--binding <i>name</i> / -b <i>name</i></dd>
<dd>Prints the value of the attribute <i>name</i> (i.e., environment variable) of the <b>store derivation</b>s <i>paths</i>. It is an error for a derivation to not have the specified attribute.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--hash</dd>
<dd>Prints the SHA-256 hash of the contents of the store paths <i>paths</i> (that is, the hash of the output of nix-store --dump on the given paths). Since the hash is stored in the Nix database, this is a fast operation.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--size</dd>
<dd>Prints the size in bytes of the contents of the store paths <i>paths</i> — to be precise, the size of the output of nix-store --dump on the given paths. Note that the actual disk space required by the store paths may be higher, especially on filesystems with large cluster sizes.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--roots</dd>
<dd>Prints the garbage collector roots that point, directly or indirectly, at the store paths <i>paths</i>.</dd></dl> <h2>Options</h2>
<p>The following options are allowed for all nix-store operations, but may not always have an effect.</p>
<dl> 
<dt>•</dt> 
<dd><b></b>--add-root <i>path</i></dd>
<dd>Causes the result of a realisation (--realise and --force-realise) to be registered as a root of the garbage collector. <i>path</i> will be created as a symlink to the resulting store path. In addition, a uniquely named symlink to <i>path</i> will be created in /nix/var/nix/gcroots/auto/. For instance,</dd></dl>

<pre>$ nix-store --add-root /home/eelco/bla/result --realise ...
$ ls -l /nix/var/nix/gcroots/auto
lrwxrwxrwx    1 ... 2005-03-13 21:10 dn54lcypm8f8... -&gt; /home/eelco/bla/result
$ ls -l /home/eelco/bla/result
lrwxrwxrwx    1 ... 2005-03-13 21:10 /home/eelco/bla/result -&gt; /nix/store/1r11343n6qd4...-f-spot-0.0.10
</pre>
<dl> 
 
<dd>Thus, when /home/eelco/bla/result is removed, the GC root in the auto directory becomes a dangling symlink and will be ignored by the collector.</dd>
<dd><b>Warning</b></dd> 
 
<dd>Note that it is not possible to move or rename GC roots, since the symlink in the auto directory will still point to the old location.</dd><dd>If there are multiple results, then multiple symlinks will be created by sequentially numbering symlinks beyond the first one (e.g., foo, foo-2, foo-3, and so on).</dd></dl> <h2>Common Options</h2>
<p>Most Nix commands accept the following command-line options:</p>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Prints out a summary of the command syntax and exits.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Prints out the Nix version number on standard output and exits.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increases the level of verbosity of diagnostic messages printed on standard error. For each Nix operation, the information printed on standard output is well-defined; any diagnostic information is printed on standard error, never on standard output.</dd> 
 
<dd>This option may be specified repeatedly. Currently, the following verbosity levels exist:</dd></dl> <dl> 
<dt>•</dt> 
<dd>0 “Errors only”</dd>
<dd>Only print messages explaining why the Nix invocation failed.</dd></dl> <dl> 
<dt>•</dt> 
<dd>1 “Informational”</dd>
<dd>Print <i>useful</i> messages about what Nix is doing. This is the default.</dd></dl> <dl> 
<dt>•</dt> 
<dd>2 “Talkative”</dd>
<dd>Print more informational messages.</dd></dl> <dl> 
<dt>•</dt> 
<dd>3 “Chatty”</dd>
<dd>Print even more informational messages.</dd></dl> <dl> 
<dt>•</dt> 
<dd>4 “Debug”</dd>
<dd>Print debug information.</dd></dl> <dl> 
<dt>•</dt> 
<dd>5 “Vomit”</dd>
<dd>Print vast amounts of debug information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decreases the level of verbosity of diagnostic messages printed on standard error. This is the inverse option to -v / --verbose.</dd> 
 
<dd>This option may be specified repeatedly. See the previous verbosity levels list.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>This option can be used to change the output of the log format, with <i>format</i> being one of:</dd></dl> <dl> 
<dt>•</dt> 
<dd>raw</dd>
<dd>This is the raw format, as outputted by nix-build.</dd></dl> <dl> 
<dt>•</dt> 
<dd>internal-json</dd>
<dd>Outputs the logs in a structured manner.</dd><dd><b>Warning</b></dd> 
 
<dd>While the schema itself is relatively stable, the format of the error-messages (namely of the msg-field) can change between releases.</dd></dl>  <dl> 
<dt>•</dt> 
<dd>bar</dd>
<dd>Only display a progress bar during the builds.</dd></dl> <dl> 
<dt>•</dt> 
<dd>bar-with-logs</dd>
<dd>Display the raw logs, with the progress bar at the bottom.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-build-output / -Q</dd>
<dd>By default, output written by builders to standard output and standard error is echoed to the Nix command's standard error. This option suppresses this behaviour. Note that the builder's standard output and error are always written to a log file in prefix/nix/var/log/nix.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--max-jobs / -j <i>number</i></dd>
<dd>Sets the maximum number of build jobs that Nix will perform in parallel to the specified number. Specify auto to use the number of CPUs in the system. The default is specified by the max-jobs configuration setting, which itself defaults to 1. A higher value is useful on SMP systems or to exploit I/O latency.</dd> 
 
<dd>Setting it to 0 disallows building on the local machine, which is useful when you want builds to happen only on remote builders.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--cores</dd>
<dd>Sets the value of the NIX_BUILD_CORES environment variable in the invocation of builders. Builders can use this variable at their discretion to control the maximum amount of parallelism. For instance, in Nixpkgs, if the derivation attribute enableParallelBuilding is set to true, the builder passes the -jN flag to GNU Make. It defaults to the value of the cores configuration setting, if set, or 1 otherwise. The value 0 means that the builder should use all available CPU cores in the system.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--max-silent-time</dd>
<dd>Sets the maximum number of seconds that a builder can go without producing any data on standard output or standard error. The default is specified by the max-silent-time configuration setting. 0 means no time-out.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--timeout</dd>
<dd>Sets the maximum number of seconds that a builder can run. The default is specified by the timeout configuration setting. 0 means no timeout.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-going / -k</dd>
<dd>Keep going in case of failed builds, to the greatest extent possible. That is, if building an input of some derivation fails, Nix will still build the other inputs, but not the derivation itself. Without this option, Nix stops if any build fails (except for builds of substitutes), possibly killing builds in progress (in case of parallel or distributed builds).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-failed / -K</dd>
<dd>Specifies that in case of a build failure, the temporary directory (usually in /tmp) in which the build takes place should not be deleted. The path of the build directory is printed as an informational message.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--fallback</dd>
<dd>Whenever Nix attempts to build a derivation for which substitutes are known for each output path, but realising the output paths through the substitutes fails, fall back on building the derivation.</dd> 
 
<dd>The most common scenario in which this is useful is when we have registered substitutes in order to perform binary distribution from, say, a network repository. If the repository is down, the realisation of the derivation will fail. When this option is specified, Nix will build the derivation instead. Thus, installation from binaries falls back on installation from source. This option is not the default since it is generally not desirable for a transient failure in obtaining the substitutes to lead to a full build from source (with the related consumption of resources).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--readonly-mode</dd>
<dd>When this option is used, no attempt is made to open the Nix database. Most Nix operations do need database access, so those operations will fail.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg <i>name</i> <i>value</i></dd>
<dd>This option is accepted by nix-env, nix-instantiate, nix-shell and nix-build. When evaluating Nix expressions, the expression evaluator will automatically try to call functions that it encounters. It can automatically call functions for which every argument has a <b>default value</b> (e.g., { argName ? defaultValue }: ...).</dd> 
 
<dd>With --arg, you can also call functions that have arguments without a default value (or override a default value). That is, if the evaluator encounters a function with an argument named <i>name</i>, it will call it with value <i>value</i>.</dd> 
 
<dd>For instance, the top-level default.nix in Nixpkgs is actually a function:</dd></dl>

<pre>{ # The system (e.g., `i686-linux') for which to build the packages.
system ? builtins.currentSystem
...
}: ...
</pre>
<dl> 
 
<dd>So if you call this Nix expression (e.g., when you do nix-env --install --attr pkgname), the function will be called automatically using the value <b></b>builtins.currentSystem for the system argument. You can override this using --arg, e.g., nix-env --install --attr pkgname --arg system \&quot;i686-freebsd\&quot;. (Note that since the argument is a Nix string literal, you have to escape the quotes.)</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-file <i>name</i> <i>path</i></dd>
<dd>Pass the contents of file <i>path</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-stdin <i>name</i></dd>
<dd>Pass the contents of stdin as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--argstr <i>name</i> <i>value</i></dd>
<dd>This option is like --arg, only the value is not a Nix expression but a string. So instead of --arg system \&quot;i686-linux\&quot; (the outer quotes are to keep the shell happy) you can say --argstr system i686-linux.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--attr / -A <i>attrPath</i></dd>
<dd>Select an attribute from the top-level Nix expression being evaluated. (nix-env, nix-instantiate, nix-build and nix-shell only.) The <i>attribute path</i> <i>attrPath</i> is a sequence of attribute names separated by dots. For instance, given a top-level Nix expression <i>e</i>, the attribute path xorg.xorgserver would cause the expression e.xorg.xorgserver to be used. See <b></b>nix-env --install for some concrete examples.</dd> 
 
<dd>In addition to attribute names, you can also specify array indices. For instance, the attribute path foo.3.bar selects the bar attribute of the fourth element of the array in the foo attribute of the top-level expression.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--eval-store <i>store-url</i></dd>
<dd>The <b>URL to the Nix store</b> to use for evaluation, i.e. where to store derivations (.drv files) and inputs referenced by them.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--expr / -E</dd>
<dd>Interpret the command line arguments as a list of Nix expressions to be parsed and evaluated, rather than as a list of file names of Nix expressions. (nix-instantiate, nix-build and nix-shell only.)</dd> 
 
<dd>For nix-shell, this option is commonly used to give you a shell in which you can build the packages returned by the expression. If you want to get a shell which contain the <i>built</i> packages ready for use, give your expression to the nix-shell --packages convenience flag instead.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>-I / --include <i>path</i></dd>
<dd>Add an entry to the list of search paths used to resolve <b>lookup paths</b>. This option may be given multiple times.</dd> 
 
<dd>Paths added through -I take precedence over the <b></b>nix-path configuration setting and the <b></b>NIX_PATH environment variable.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--impure</dd>
<dd>Allow access to mutable paths and repositories.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration option <i>name</i> to <i>value</i>. This overrides settings in the Nix configuration file (see nix.conf5).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--repair</dd>
<dd>Fix corrupted or missing store paths by redownloading or rebuilding them. Note that this is slow because it requires computing a cryptographic hash of the contents of every path in the closure of the build. Also note the warning under nix-store --repair-path.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p> <h2>Common Environment Variables</h2>
<p>Most Nix commands interpret the following environment variables:</p>
<dl> 
<dt>•</dt> 
<dd><b></b>IN_NIX_SHELL</dd>
<dd>Indicator that tells if the current environment was set up by nix-shell. It can have the values pure or impure.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_PATH</dd>
<dd>A colon-separated list of search path entries used to resolve <b>lookup paths</b>.</dd> 
 
<dd>This environment variable overrides the value of the <b></b>nix-path configuration setting.</dd> 
 
<dd>It can be extended using the <b></b>-I option.</dd><dd><b>Example</b></dd></dl>

<pre>$ export NIX_PATH=`/home/eelco/Dev:nixos-config=/etc/nixos
</pre> <dl> 
 
<dd>If NIX_PATH is set to an empty string, resolving search paths will always fail.</dd>
<dd><b>Example</b></dd></dl>

<pre>$ NIX_PATH= nix-instantiate --eval '&lt;nixpkgs&gt;'
error: file 'nixpkgs' was not found in the Nix search path (add it using $NIX_PATH or -I)
</pre> <dl> 
<dt>•</dt> 
<dd><b></b>NIX_IGNORE_SYMLINK_STORE</dd>
<dd>Normally, the Nix store directory (typically /nix/store) is not allowed to contain any symlink components. This is to prevent “impure” builds. Builders sometimes “canonicalise” paths by resolving all symlink components. Thus, builds on different machines (with /nix/store resolving to different locations) could yield different results. This is generally not a problem, except when builds are deployed to machines where /nix/store resolves differently. If you are sure that you’re not going to do that, you can set NIX_IGNORE_SYMLINK_STORE to 1.</dd> 
 
<dd>Note that if you’re symlinking the Nix store so that you can put it on another file system than the root file system, on Linux you’re better off using bind mount points, e.g.,</dd></dl>

<pre>$ mkdir /nix
$ mount -o bind /mnt/otherdisk/nix /nix
</pre>
<dl> 
 
<dd>Consult the mount 8 manual page for details.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_STORE_DIR</dd>
<dd>Overrides the location of the Nix store (default prefix/store).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_LOG_DIR</dd>
<dd>Overrides the location of the Nix log directory (default prefix/var/log/nix).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_STATE_DIR</dd>
<dd>Overrides the location of the Nix state directory (default prefix/var/nix).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_CONF_DIR</dd>
<dd>Overrides the location of the system Nix configuration directory (default sysconfdir/nix, i.e. /etc/nix on most systems).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_CONFIG</dd>
<dd>Applies settings from Nix configuration from the environment. The content is treated as if it was read from a Nix configuration file. Settings are separated by the newline character.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_USER_CONF_FILES</dd>
<dd>Overrides the location of the Nix user configuration files to load from.</dd> 
 
<dd>The default are the locations according to the <b>XDG Base Directory Specification</b>. See the <b>XDG Base Directories</b> sub-section for details.</dd> 
 
<dd>The variable is treated as a list separated by the : token.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>TMPDIR</dd>
<dd>Use the specified directory to store temporary files. In particular, this includes temporary build directories; these can take up substantial amounts of disk space. The default is /tmp.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_REMOTE</dd>
<dd>This variable should be set to daemon if you want to use the Nix daemon to execute Nix operations. This is necessary in <b>multi-user</b> <b>Nix installations</b>. If the Nix daemon's Unix socket is at some non-standard path, this variable should be set to unix://path/to/socket. Otherwise, it should be left unset.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_SHOW_STATS</dd>
<dd>If set to 1, Nix will print some evaluation statistics, such as the number of values allocated.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>NIX_COUNT_CALLS</dd>
<dd>If set to 1, Nix will print how often functions were called during Nix expression evaluation. This is useful for profiling your Nix expressions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>GC_INITIAL_HEAP_SIZE</dd>
<dd>If Nix has been configured to use the Boehm garbage collector, this variable sets the initial size of the heap in bytes. It defaults to 384 MiB. Setting it to a low value reduces memory consumption, but will increase runtime due to the overhead of garbage collection.</dd></dl> <h3>XDG Base Directories</h3>
<p>Nix follows the <b>XDG Base Directory Specification</b>.</p>
<p>For backwards compatibility, Nix commands will follow the standard only when <b></b>use-xdg-base-directories is enabled. <b>New Nix commands</b> (experimental) conform to the standard by default.</p>
<p>The following environment variables are used to determine locations of various state and configuration files:</p>
<ul> <li>[XDG_CONFIG_HOME]{#env-XDG<i>CONFIG</i>HOME} (default ~/.config)  </li> <li>[XDG_STATE_HOME]{#env-XDG<i>STATE</i>HOME} (default ~/.local/state)  </li> <li>[XDG_CACHE_HOME]{#env-XDG<i>CACHE</i>HOME} (default ~/.cache)</li>
</ul>
<p>In addition, setting the following environment variables overrides the XDG base directories:</p>
<ul> <li>[NIX_CONFIG_HOME]{#env-NIX<i>CONFIG</i>HOME} (default $XDG_CONFIG_HOME/nix)  </li> <li>[NIX_STATE_HOME]{#env-NIX<i>STATE</i>HOME} (default $XDG_STATE_HOME/nix)  </li> <li>[NIX_CACHE_HOME]{#env-NIX<i>CACHE</i>HOME} (default $XDG_CACHE_HOME/nix)</li>
</ul>
<p>When <b></b>use-xdg-base-directories is enabled, the configuration directory is:</p>
<dl> 
<dt>1.</dt> 
<dd>$NIX_CONFIG_HOME, if it is defined  </dd> 
<dt>2.</dt> 
<dd>Otherwise, $XDG_CONFIG_HOME/nix, if XDG_CONFIG_HOME is defined  </dd> 
<dt>3.</dt> 
<dd>Otherwise, ~/.config/nix.</dd>
</dl>
<p>Likewise for the state and cache directories.</p> <h2>Examples</h2>
<p>Print the closure (runtime dependencies) of the svn program in the current user environment:</p>

<pre>$ nix-store --query --requisites $(which svn)
/nix/store/5mbglq5ldqld8sj57273aljwkfvj22mc-subversion-1.1.4
/nix/store/9lz9yc6zgmc0vlqmn2ipcpkjlmbi51vv-glibc-2.3.4
...
</pre>
<p>Print the build-time dependencies of svn:</p>

<pre>$ nix-store --query --requisites $(nix-store --query --deriver $(which svn))
/nix/store/y6qa66l9h0pw161crnlk6y16rdrcljx4-grep-2.5.1.tar.bz2.drv
/nix/store/z716h753s97jhnzvfank2srqbljswpgm-gcc-wrapper.sh
/nix/store/f39x0q73rjdyvzm93y9wrkfr6x39lb7f-glibc-2.3.4.drv
... lots of other paths ...
</pre>
<p>The difference with the previous example is that we ask the closure of the derivation (-qd), not the closure of the output path that contains svn.</p>
<p>Show the build-time dependencies as a tree:</p>

<pre>$ nix-store --query --tree $(nix-store --query --deriver $(which svn))
/nix/store/7i5082kfb6yjbqdbiwdhhza0am2xvh6c-subversion-1.1.4.drv
+---/nix/store/vxnmkc8l8d2ijjha4xwhkfgx9vvc3q4c-builder.sh
+---/nix/store/rn9776dy82n5qrgz7xbcl1iw4vfkcrkk-bash-3.0.drv
|   +---/nix/store/x9j20hz6bln1crzn55qifk0bbsm8v5ac-bash
|   +---/nix/store/ajnn1mcm45wjvn0rlc22gvx2cwhjnazx-builder.sh
...
</pre>
<p>Show all paths that depend on the same OpenSSL library as svn:</p>

<pre>$ nix-store --query --referrers $(nix-store --query --binding openssl $(nix-store --query --deriver $(which svn)))
/nix/store/23ny9l9wixx21632y2wi4p585qhva1q8-sylpheed-1.0.0
/nix/store/5mbglq5ldqld8sj57273aljwkfvj22mc-subversion-1.1.4
/nix/store/dpmvp969yhdqs7lm2r1a3gng7pyq6vy4-subversion-1.1.3
/nix/store/l51240xqsgg8a7yrbqdx1rfzyv6l26fx-lynx-2.8.5
</pre>
<p>Show all paths that directly or indirectly depend on the Glibc (C library) used by svn:</p>

<pre>$ nix-store --query --referrers-closure $(ldd $(which svn) | grep /libc.so | awk '{print $3}')
/nix/store/034a6h4vpz9kds5r6kzb9lhh81mscw43-libgnomeprintui-2.8.2
/nix/store/15l3yi0d45prm7a82pcrknxdh6nzmxza-gawk-3.1.4
...
</pre>
<p>Note that ldd is a command that prints out the dynamic libraries used by an ELF executable.</p>
<p>Make a picture of the runtime dependency graph of the current user environment:</p>

<pre>$ nix-store --query --graph ~/.nix-profile | dot -Tps &gt; graph.ps
$ gv graph.ps
</pre>
<p>Show every garbage collector root that points to a store path that depends on svn:</p>

<pre>$ nix-store --query --roots $(which svn)
/nix/var/nix/profiles/default-81-link
/nix/var/nix/profiles/default-82-link
/home/eelco/.local/state/nix/profiles/profile-97-link
</pre>
