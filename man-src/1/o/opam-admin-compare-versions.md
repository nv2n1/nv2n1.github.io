---
title: "opam-admin-compare-versions(1)"
name: "opam-admin-compare-versions"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opam-admin-compare-versions/"
description: "opam admin-compare-versions – Compare two package versions"
---

<p>opam admin-compare-versions – Compare two package versions</p> <h2>SYNOPSIS</h2>
<pre><code>opam admin compare-versions [OPTION]… V0 V1</code></pre><h2>DESCRIPTION</h2>
<p>This command compares 2 package versions. By default it outputs 'V0 OP V1' to the console with OP in {&lt;,&gt;,=} such that the equation holds. When an operator is supplied, the output is suppressed and the result of the comparison is checked against the provided operator: the command exits 0 if the comparison holds, and 1 otherwise. For example:</p>

<pre>$ opam admin compare-versions 0.0.9 0.0.10
0.0.9 &lt; 0.0.10
$ opam admin compare-versions 0.0.9 --lt 0.0.10
[0]
$ opam admin compare-versions 0.0.9 --eq 0.0.10
[1]</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>V0</i> (required)</dt> 
<dd>Package version to compare</dd> 
<dt><i>V1</i> (required)</dt> 
<dd>Package version to compare</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--eq</b></dt> 
<dd>assert V0 = V1</dd> 
<dt><b>--geq</b></dt> 
<dd>assert V0 &gt;= V1</dd> 
<dt><b>--gt</b></dt> 
<dd>assert V0 &gt; V1</dd> 
<dt><b>--leq</b></dt> 
<dd>assert V0 &lt;= V1</dd> 
<dt><b>--lt</b></dt> 
<dd>assert V0 &lt; V1</dd> 
<dt><b>--neq</b></dt> 
<dd>assert V0 != V1</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Opam makes use of the environment variables listed here. Boolean variables should be set to &quot;0&quot;, &quot;no&quot;, &quot;false&quot; or the empty string to disable, &quot;1&quot;, &quot;yes&quot; or &quot;true&quot; to enable.</p>
<p><i>OPAMALLPARENS</i> surround all filters with parenthesis.</p>
<p><i>OPAMASSUMEDEPEXTS</i> see option `--assume-depexts'.</p>
<p><i>OPAMAUTOANSWER</i> internal use only.</p>
<p><i>OPAMAUTOREMOVE</i> see remove option `--auto-remove'.</p>
<p><i>OPAMBESTEFFORT</i> see option `--best-effort'.</p>
<p><i>OPAMBESTEFFORTPREFIXCRITERIA</i> sets the string that must be prepended to the criteria when the `--best-effort' option is set, and is expected to maximise the `opam-query' property in the solution.</p>
<p><i>OPAMBUILDDOC</i> Removed in <b>2.1</b>.</p>
<p><i>OPAMBUILDTEST</i> Removed in <b>2.1</b>.</p>
<p><i>OPAMCLI</i> see option `--cli'.</p>
<p><i>OPAMCOLOR</i> when set to <i>always</i> or <i>never</i>, sets a default value for the `--color' option.</p>
<p><i>OPAMCONFIRMLEVEL</i> see option `--confirm-level`. <b>OPAMCONFIRMLEVEL</b> has priority over <b>OPAMYES</b> and <b>OPAMNO</b>.</p>
<p><i>OPAMCRITERIA</i> specifies user <i>preferences</i> for dependency solving. The default value depends on the solver version, use `config report' to know the current setting. See also option --criteria.</p>
<p><i>OPAMCUDFFILE</i> save the cudf graph to <i>file</i>-actions-explicit.dot.</p>
<p><i>OPAMCUDFTRIM</i> controls the filtering of unrelated packages during CUDF preprocessing.</p>
<p><i>OPAMCURL</i> can be used to select a given 'curl' program. See <i>OPAMFETCH</i> for more options.</p>
<p><i>OPAMDEBUG</i> see options `--debug' and `--debug-level'.</p>
<p><i>OPAMDEBUGSECTIONS</i> if set, limits debug messages to the space-separated list of sections. Sections can optionally have a specific debug level (for example, <b>CLIENT:2</b> or <b>CLIENT CUDF:2</b>), but otherwise use `--debug-level'.</p>
<p><i>OPAMDIGDEPTH</i> defines how aggressive the lookup for conflicts during CUDF preprocessing is.</p>
<p><i>OPAMDOWNLOADJOBS</i> sets the maximum number of simultaneous downloads.</p>
<p><i>OPAMDROPWORKINGDIR</i> overrides packages previously updated with <b>--working-dir</b> on update. Without this variable set, opam would keep them unchanged unless explicitly named on the command-line.</p>
<p><i>OPAMDRYRUN</i> see option `--dry-run'.</p>
<p><i>OPAMEDITOR</i> sets the editor to use for opam file editing, overrides <i>$EDITOR</i> and <i>$VISUAL</i>.</p>
<p><i>OPAMERRLOGLEN</i> sets the number of log lines printed when a sub-process fails. 0 to print all.</p>
<p><i>OPAMEXTERNALSOLVER</i> see option `--solver'.</p>
<p><i>OPAMFAKE</i> see option `--fake'.</p>
<p><i>OPAMFETCH</i> specifies how to download files: either `wget', `curl' or a custom command where variables <b>%{url}%</b>, <b>%{out}%</b>, <b>%{retry}%</b>, <b>%{compress}%</b> and <b>%{checksum}%</b> will be replaced. Overrides the 'download-command' value from the main config file.</p>
<p><i>OPAMFIXUPCRITERIA</i> same as <i>OPAMUPGRADECRITERIA</i>, but specific to fixup and reinstall.</p>
<p><i>OPAMIGNORECONSTRAINTS</i> see install option `--ignore-constraints-on'.</p>
<p><i>OPAMIGNOREPINDEPENDS</i> see option `--ignore-pin-depends'.</p>
<p><i>OPAMINPLACEBUILD</i> see option `--inplace-build'.</p>
<p><i>OPAMJOBS</i> sets the maximum number of parallel workers to run.</p>
<p><i>OPAMJSON</i> log json output to the given file (use character `%' to index the files).</p>
<p><i>OPAMKEEPBUILDDIR</i> see install option `--keep-build-dir'.</p>
<p><i>OPAMKEEPLOGS</i> tells opam to not remove some temporary command logs and some backups. This skips some finalisers and may also help to get more reliable backtraces.</p>
<p><i>OPAMLOCKED</i> combination of `--locked' and `--lock-suffix' options.</p>
<p><i>OPAMLOGS</i> <i>logdir</i> sets log directory, default is a temporary directory in /tmp</p>
<p><i>OPAMMAKECMD</i> set the system make command to use.</p>
<p><i>OPAMMERGEOUT</i> merge process outputs, stderr on stdout.</p>
<p><i>OPAMNO</i> answer no to any question asked, see options `--no` and `--confirm-level`. <b>OPAMNO</b> is ignored if either <b>OPAMCONFIRMLEVEL</b> or <b>OPAMYES</b> is set.</p>
<p><i>OPAMNOAGGREGATE</i> with `opam admin check', don't aggregate packages.</p>
<p><i>OPAMNOASPCUD</i> Deprecated.</p>
<p><i>OPAMNOAUTOUPGRADE</i> disables automatic internal upgrade of repositories in an earlier format to the current one, on 'update' or 'init'.</p>
<p><i>OPAMNOCHECKSUMS</i> enables option --no-checksums when available.</p>
<p><i>OPAMNODEPEXTS</i> disables system dependencies handling, see option `--no-depexts'.</p>
<p><i>OPAMNOENVNOTICE</i> Internal.</p>
<p><i>OPAMNOSELFUPGRADE</i> see option `--no-self-upgrade'</p>
<p><i>OPAMPINKINDAUTO</i> sets whether version control systems should be detected when pinning to a local path. Enabled by default since 1.3.0.</p>
<p><i>OPAMPRECISETRACKING</i> fine grain tracking of directories.</p>
<p><i>OPAMPREPRO</i> set this to false to disable CUDF preprocessing. Less efficient, but might help debugging solver issue.</p>
<p><i>OPAMREPOSITORYTARRING</i> internally store the repositories as tar.gz files. This can be much faster on filesystems that don't cope well with scanning large trees but have good caching in /tmp. However this is slower in the general case.</p>
<p><i>OPAMREQUIRECHECKSUMS</i> Enables option `--require-checksums' when available (e.g. for `opam install').</p>
<p><i>OPAMRETRIES</i> sets the number of tries before failing downloads.</p>
<p><i>OPAMREUSEBUILDDIR</i> see option `--reuse-build-dir'.</p>
<p><i>OPAMROOT</i> see option `--root'. This is automatically set by `opam env --root=DIR --set-root'.</p>
<p><i>OPAMROOTISOK</i> don't complain when running as root.</p>
<p><i>OPAMSAFE</i> see option `--safe'.</p>
<p><i>OPAMSHOW</i> see option `--show'.</p>
<p><i>OPAMSKIPUPDATE</i> see option `--skip-updates'.</p>
<p><i>OPAMSKIPVERSIONCHECKS</i> bypasses some version checks. Unsafe, for compatibility testing only.</p>
<p><i>OPAMSOLVERALLOWSUBOPTIMAL</i> (default `true') allows some solvers to still return a solution when they reach timeout; while the solution remains assured to be consistent, there is no guarantee in this case that it fits the expected optimisation criteria. If `true', opam willcontinue with a warning, if `false' a timeout is an error. Currently only the builtin-z3 backend handles this degraded case.</p>
<p><i>OPAMSOLVERTIMEOUT</i> change the time allowance of the solver. Default is 60.0, set to 0 for unlimited. Note that all solvers may not support this option.</p>
<p><i>OPAMSOLVERTOLERANCE</i> changes the tolerance towards the solver choosing an unoptimized solution (i.e. might pull outdated packages). Typical values range from 0.0 (best solution known to the solver) to 1.0 (unoptimized solution). Default is 0.0. This option is useful in case the solver can't find a solution in a reasonable time (see <b>$OPAMSOLVERTIMEOUT</b>). Note that all solvers may not support this option.</p>
<p><i>OPAMSTATS</i> Removed in <b>2.4</b>.</p>
<p><i>OPAMSTATUSLINE</i> display a dynamic status line showing what's currently going on on the terminal. (one of one of <b>always</b>, <b>never</b> or <b>auto</b>)</p>
<p><i>OPAMSTRICT</i> fail on inconsistencies (file reading, switch import, etc.).</p>
<p><i>OPAMSWITCH</i> see option `--switch'. Automatically set by `opam env --switch=SWITCH --set-switch'.</p>
<p><i>OPAMUNLOCKBASE</i> see install option `--unlock-base'.</p>
<p><i>OPAMUPGRADECRITERIA</i> specifies user <i>preferences</i> for dependency solving when performing an upgrade. Overrides <i>OPAMCRITERIA</i> in upgrades if both are set. See also option --criteria.</p>
<p><i>OPAMUSEINTERNALSOLVER</i> see option `--use-internal-solver'.</p>
<p><i>OPAMUSEOPENSSL</i> Removed in <b>2.2</b>.</p>
<p><i>OPAMUTF8</i> use UTF8 characters in output (one of one of <b>always</b>, <b>never</b> or <b>auto</b>). By default `auto', which is determined from the locale).</p>
<p><i>OPAMUTF8MSGS</i> use extended UTF8 characters (camels) in opam messages. Implies <i>OPAMUTF8</i>. This is set by default on macOS only.</p>
<p><i>OPAMVALIDATIONHOOK</i> if set, uses the `%{hook%}' command to validate an opam repository update.</p>
<p><i>OPAMVERBOSE</i> see option `--verbose'.</p>
<p><i>OPAMVERBOSEON</i> see option --verbose-on</p>
<p><i>OPAMVERSIONLAGPOWER</i> do not use.</p>
<p><i>OPAMWITHDEVSETUP</i> see install option `--with-dev-setup'.</p>
<p><i>OPAMWITHDOC</i> see install option `--with-doc'.</p>
<p><i>OPAMWITHTEST</i> see install option `--with-test.</p>
<p><i>OPAMWORKINGDIR</i> see option `--working-dir'.</p>
<p><i>OPAMYES</i> see options `--yes' and `--confirm-level`. <b>OPAMYES</b> has priority over <b>OPAMNO</b> and is ignored if <b>OPAMCONFIRMLEVEL</b> is set.</p>
<p><i>OPAMVAR_var</i> overrides the contents of the variable <i>var</i> when substituting `%{var}%` strings in `opam` files.</p>
<p><i>OPAMVAR_package_var</i> overrides the contents of the variable <i>package:var</i> when substituting `%{package:var}%` strings in `opam` files.</p> <h2>CLI VERSION</h2>
<p>All scripts and programmatic invocations of opam should use `--cli' in order to ensure that they work seamlessly with future versions of the opam client. Additionally, blog posts or other documentation can benefit, as it prevents information from becoming stale.</p>
<p>Although opam only supports roots (<i>~/.opam/</i>) for the current version, it does provide backwards compatibility for its command-line interface.</p>
<p>Since CLI version support was only added in opam 2.1, use <i>OPAMCLI</i> to select 2.0 support (as opam 2.0 will just ignore it), and `--cli=2.1' for 2.1 (or later) versions, since an environment variable controlling the parsing of syntax is brittle. To this end, opam displays a warning if <i>OPAMCLI</i> specifies a valid version other than 2.0, and also if `--cli=2.0' is specified.</p>
<p>The command-line version is selected by using the `--cli' option or the <i>OPAMCLI</i> environment variable. `--cli' may be specified morethan once, where the last instance takes precedence. <i>OPAMCLI</i> is only inspected if `--cli' is not given.</p> <h2>EXIT STATUS</h2>
<p>As an exception to the following, the `exec' command returns 127 if the command was not found or couldn't be executed, and the command's exit value otherwise.</p>
<dl> 
<dt>0</dt> 
<dd>Success, or true for boolean queries.</dd> 
<dt>1</dt> 
<dd>False. Returned when a boolean return value is expected, e.g. when running with <b>--check</b>, or for queries like <b>opam lint</b>.</dd> 
<dt>2</dt> 
<dd>Bad command-line arguments, or command-line arguments pointing to an invalid context (e.g. file not following the expected format).</dd> 
<dt>5</dt> 
<dd>Not found. You requested something (package, version, repository, etc.) that couldn't be found.</dd> 
<dt>10</dt> 
<dd>Aborted. The operation required confirmation, which wasn't given.</dd> 
<dt>15</dt> 
<dd>Could not acquire the locks required for the operation.</dd> 
<dt>20</dt> 
<dd>There is no solution to the user request. This can be caused by asking to install two incompatible packages, for example.</dd> 
<dt>30</dt> 
<dd>Error in package definition, or other metadata files. Using <b>--strict</b> raises this error more often.</dd> 
<dt>31</dt> 
<dd>Package script error. Some package operations were unsuccessful. This may be an error in the packages or an incompatibility with your system. This can be a partial error.</dd> 
<dt>40</dt> 
<dd>Sync error. Could not fetch some remotes from the network. This can be a partial error.</dd> 
<dt>50</dt> 
<dd>Configuration error. Opam or system configuration doesn't allow operation, and needs fixing.</dd> 
<dt>60</dt> 
<dd>Solver failure. The solver failed to return a sound answer. It can be due to a broken external solver, or an error in solver configuration.</dd> 
<dt>99</dt> 
<dd>Internal error. Something went wrong, likely due to a bug in opam itself.</dd> 
<dt>130</dt> 
<dd>User interrupt. SIGINT was received, generally due to the user pressing Ctrl-C.</dd> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>123</dt> 
<dd>on indiscriminate errors reported on standard error.</dd> 
<dt>124</dt> 
<dd>on command line parsing errors.</dd> 
<dt>125</dt> 
<dd>on unexpected internal errors (bugs).</dd>
</dl> <h2>FURTHER DOCUMENTATION</h2>
<p>See https://opam.ocaml.org/doc.</p> <h2>AUTHORS</h2>
<p>David Allsopp &lt;david@tarides.com&gt;</p>

<p>Vincent Bernardoff &lt;vb@luminar.eu.org&gt;</p>

<p>Raja Boujbel &lt;raja.boujbel@ocamlpro.com&gt;</p>

<p>Kate Deplaix &lt;kit-ty-kate@outlook.com&gt;</p>

<p>Roberto Di Cosmo &lt;roberto@dicosmo.org&gt;</p>

<p>Thomas Gazagnaire &lt;thomas@gazagnaire.org&gt;</p>

<p>Louis Gesbert &lt;louis.gesbert@ocamlpro.com&gt;</p>

<p>Fabrice Le Fessant &lt;Fabrice.Le_fessant@inria.fr&gt;</p>

<p>Anil Madhavapeddy &lt;anil@recoil.org&gt;</p>

<p>Guillem Rieu &lt;guillem.rieu@ocamlpro.com&gt;</p>

<p>Ralf Treinen &lt;ralf.treinen@pps.jussieu.fr&gt;</p>

<p>Frederic Tuong &lt;tuong@users.gforge.inria.fr&gt;</p> <h2>SEE ALSO</h2>
<p>opam <a href="/docs/linux/man/1-admin/">admin</a>(1)</p> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/opam/issues.</p>
