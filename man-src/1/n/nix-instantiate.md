---
title: "nix-instantiate(1)"
name: "nix-instantiate"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-instantiate/"
description: "nix-instantiate – instantiate store derivations from Nix expressions"
---

<p>nix-instantiate - instantiate store derivations from Nix expressions</p> <h2>Synopsis</h2>
<p>nix-instantiate [--parse | --eval [--strict] [--raw | --json | --xml] ] [--read-write-mode] [--arg name value] [{--attr| -A} attrPath] [--add-root path] [--expr | -E] files…</p><p>nix-instantiate --find-file files…</p><h2>Description</h2>
<p>The command nix-instantiate produces <b>store derivation</b>s from (high-level) Nix expressions. It evaluates the Nix expressions in each of <i>files</i> (which defaults to <i>./default.nix</i>). Each top-level expression should evaluate to a derivation, a list of derivations, or a set of derivations. The paths of the resulting store derivations are printed on standard output.</p>
<p>If <i>files</i> is the character -, then a Nix expression will be read from standard input.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd>--add-root <i>path</i></dd>
<dd>See the <b>corresponding option</b> in nix-store.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--parse</dd>
<dd>Just parse the input files, and print their abstract syntax trees on standard output as a Nix expression.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--eval</dd>
<dd>Just parse and evaluate the input files, and print the resulting values on standard output. Store derivations are not serialized and written to the store, but instead just hashed and discarded.</dd><dd><b>Warning</b></dd> 
 
<dd>This option produces output which can be parsed as a Nix expression which will produce a different result than the input expression when evaluated. For example, these two Nix expressions print the same result despite having different meaning:</dd></dl>

<pre>$ nix-instantiate --eval --expr '{ a = {}; }'
{ a = &lt;CODE&gt;; }
$ nix-instantiate --eval --expr '{ a = &lt;CODE&gt;; }'
{ a = &lt;CODE&gt;; }
</pre>
<dl> 
 
<dd>For human-readable output, nix eval (experimental) is more informative:</dd>
</dl>

<pre>$ nix-instantiate --eval --expr 'a: a'
&lt;LAMBDA&gt;
$ nix eval --expr 'a: a'
«lambda @ «string»:1:1»
</pre>
<dl> 
 
<dd>For machine-readable output, the --xml option produces unambiguous output:</dd>
</dl>

<pre>$ nix-instantiate --eval --xml --expr '{ foo = &lt;CODE&gt;; }'
&lt;?xml version='1.0' encoding='utf-8'?&gt;
&lt;expr&gt;
  &lt;attrs&gt;
    &lt;attr column=&quot;3&quot; line=&quot;1&quot; name=&quot;foo&quot;&gt;
      &lt;unevaluated /&gt;
    &lt;/attr&gt;
  &lt;/attrs&gt;
&lt;/expr&gt;
</pre> <dl> 
<dt>•</dt> 
<dd>--find-file</dd>
<dd>Look up the given files in Nix’s search path (as specified by the NIX_PATH environment variable). If found, print the corresponding absolute paths on standard output. For instance, if NIX_PATH is nixpkgs=/home/alice/nixpkgs, then nix-instantiate --find-file nixpkgs/default.nix will print /home/alice/nixpkgs/default.nix.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--strict</dd>
<dd>When used with --eval, recursively evaluate list elements and attributes. Normally, such sub-expressions are left unevaluated (since the Nix language is lazy).</dd><dd><b>Warning</b></dd> 
 
<dd>This option can cause non-termination, because lazy data structures can be infinitely large.</dd></dl> <dl> 
<dt>•</dt> 
<dd>--raw</dd>
<dd>When used with --eval, the evaluation result must be a string, which is printed verbatim, without quoting, escaping or trailing newline.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--json</dd>
<dd>When used with --eval, print the resulting value as an JSON representation of the abstract syntax tree rather than as a Nix expression.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--xml</dd>
<dd>When used with --eval, print the resulting value as an XML representation of the abstract syntax tree rather than as a Nix expression. The schema is the same as that used by the <b></b>toXML built-in.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>--read-write-mode</dd>
<dd>When used with --eval, perform evaluation in read/write mode so nix language features that require it will still work (at the cost of needing to do instantiation of every evaluated derivation). If this option is not enabled, there may be uninstantiated store paths in the final output.</dd></dl> <h2>Common Options</h2>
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
<dd>By default, output written by builders to standard output and standard error is echoed to the Nix command’s standard error. This option suppresses this behaviour. Note that the builder’s standard output and error are always written to a log file in prefix/nix/var/log/nix.</dd></dl>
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
<dd>This variable should be set to daemon if you want to use the Nix daemon to execute Nix operations. This is necessary in <b>multi-user</b> <b>Nix installations</b>. If the Nix daemon’s Unix socket is at some non-standard path, this variable should be set to unix://path/to/socket. Otherwise, it should be left unset.</dd></dl>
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
<p>Instantiate <b>store derivation</b>s from a Nix expression, and build them using nix-store:</p>

<pre>$ nix-instantiate test.nix (instantiate)
/nix/store/cigxbmvy6dzix98dxxh9b6shg7ar5bvs-perl-BerkeleyDB-0.26.drv
$ nix-store --realise $(nix-instantiate test.nix) (build)
...
/nix/store/qhqk4n8ci095g3sdp93x7rgwyh9rdvgk-perl-BerkeleyDB-0.26 (output path)
$ ls -l /nix/store/qhqk4n8ci095g3sdp93x7rgwyh9rdvgk-perl-BerkeleyDB-0.26
dr-xr-xr-x    2 eelco    users        4096 1970-01-01 01:00 lib
...
</pre>
<p>You can also give a Nix expression on the command line:</p>

<pre>$ nix-instantiate --expr 'with import &lt;nixpkgs&gt; { }; hello'
/nix/store/j8s4zyv75a724q38cb0r87rlczaiag4y-hello-2.8.drv
</pre>
<p>This is equivalent to:</p>

<pre>$ nix-instantiate '&lt;nixpkgs&gt;' --attr hello
</pre>
<p>Parsing and evaluating Nix expressions:</p>

<pre>$ nix-instantiate --parse --expr '1 + 2'
1 + 2
</pre>

<pre>$ nix-instantiate --eval --expr '1 + 2'
3
</pre>

<pre>$ nix-instantiate --eval --xml --expr '1 + 2'
&lt;?xml version='1.0' encoding='utf-8'?&gt;
&lt;expr&gt;
  &lt;int value=&quot;3&quot; /&gt;
&lt;/expr&gt;
</pre>
<p>The difference between non-strict and strict evaluation:</p>

<pre>$ nix-instantiate --eval --xml --expr '{ x = {}; }'
&lt;?xml version='1.0' encoding='utf-8'?&gt;
&lt;expr&gt;
  &lt;attrs&gt;
    &lt;attr column=&quot;3&quot; line=&quot;1&quot; name=&quot;x&quot;&gt;
      &lt;unevaluated /&gt;
    &lt;/attr&gt;
  &lt;/attrs&gt;
&lt;/expr&gt;
$ nix-instantiate --eval --xml --strict --expr '{ x = {}; }'
&lt;?xml version='1.0' encoding='utf-8'?&gt;
&lt;expr&gt;
  &lt;attrs&gt;
    &lt;attr column=&quot;3&quot; line=&quot;1&quot; name=&quot;x&quot;&gt;
      &lt;attrs&gt;
      &lt;/attrs&gt;
    &lt;/attr&gt;
  &lt;/attrs&gt;
&lt;/expr&gt;
</pre>
