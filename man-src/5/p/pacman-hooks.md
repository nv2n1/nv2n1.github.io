---
title: "pacman-hooks(5)"
name: "pacman-hooks"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pacman-hooks/"
description: "alpm-hooks – alpm hook file format"
---

<p>alpm-hooks – alpm hook file format</p> <h2>SYNOPSIS</h2>
<pre><code>[Trigger] (Required, Repeatable)
Operation = Install|Upgrade|Remove (Required, Repeatable)
Type = Path|Package (Required)
Target = &lt;Path|PkgName&gt; (Required, Repeatable)
[Action] (Required)
Description = ... (Optional)
When = PreTransaction|PostTransaction (Required)
Exec = &lt;Command&gt; (Required)
Depends = &lt;PkgName&gt; (Optional)
AbortOnFail (Optional, PreTransaction only)
NeedsTargets (Optional)</code></pre><h2>DESCRIPTION</h2>
<p>libalpm provides the ability to specify hooks to run before or after transactions based on the packages and/or files being modified. Hooks consist of a single <i>[Action]</i> section describing the action to be run and one or more <i>[Trigger]</i> section describing which transactions it should be run for.</p>
<p>Hooks are read from files located in the system hook directory /usr/share/libalpm/hooks, and additional custom directories specified in <b>pacman.conf</b>(5) (the default is /etc/pacman.d/hooks). The file names are required to have the suffix &quot;.hook&quot;. Hooks are run in alphabetical order of their file name, where the ordering ignores the suffix.</p> <h2>TRIGGERS</h2>
<p>Hooks must contain at least one <i>[Trigger]</i> section that determines which transactions will cause the hook to run. If multiple trigger sections are defined the hook will run if the transaction matches <b>any</b> of the triggers.</p>
<p><b>Operation =</b> Install|Upgrade|Remove</p>
<p>Select the type of operation to match targets against. May be specified multiple times. Installations are considered an upgrade if the package or file is already present on the system regardless of whether the new package version is actually greater than the currently installed version. For Path triggers, this is true even if the file changes ownership from one package to another. Required.</p>
<p><b>Type =</b> Path|Package</p>
<p>Select whether targets are matched against transaction packages or files. See CAVEATS for special notes regarding Path triggers. <i>File</i> is a deprecated alias for <i>Path</i> and will be removed in a future release. Required.</p>
<p><b>Target =</b> &lt;path|package&gt;</p>
<p>The path or package name to match against the active transaction. Paths refer to the files in the package archive; the installation root should <b>not</b> be included in the path. Shell-style glob patterns are allowed. It is possible to invert matches by prepending a target with an exclamation mark. May be specified multiple times. Required.</p> <h2>ACTIONS</h2>
<p><b>Description =</b> ...</p>
<p>An optional description that describes the action being taken by the hook for use in front-end output.</p>
<p><b>Exec =</b> &lt;command&gt;</p>
<p>Command to run. Command arguments are split on whitespace. Values containing whitespace should be enclosed in quotes. Required.</p>
<p><b>When =</b> PreTransaction|PostTransaction</p>
<p>When to run the hook. Required.</p>
<p><b>Depends =</b> &lt;package&gt;</p>
<p>Packages that must be installed for the hook to run. May be specified multiple times.</p>
<p><b>AbortOnFail</b></p>
<p>Causes the transaction to be aborted if the hook exits non-zero. Only applies to PreTransaction hooks.</p>
<p><b>NeedsTargets</b></p>
<p>Causes the list of matched trigger targets to be passed to the running hook on <i>stdin</i>.</p> <h2>OVERRIDING HOOKS</h2>
<p>Hooks may be overridden by placing a file with the same name in a higher priority hook directory. Hooks may be disabled by overriding them with a symlink to <i>/dev/null</i>.</p> <h2>EXAMPLES</h2> <pre># Force disks to sync to reduce the risk of data corruption
[Trigger]
Operation = Install
Operation = Upgrade
Operation = Remove
Type = Package
Target = *
[Action]
Depends = coreutils
When = PostTransaction
Exec = /usr/bin/sync</pre> <h2>CAVEATS</h2>
<p>There are situations when path triggers may act in unexpected ways. Hooks are triggered using the file list of the installed, upgraded, or removed package. When installing or upgrading a file that is extracted with a <i>.pacnew</i> extension, the original file name is used in triggering the hook. When removing a package, all files owned by that package can trigger a hook whether or not they were actually present on the file system before package removal.</p>
<p>PostTransaction hooks will <b>not</b> run if the transaction fails to complete for any reason.</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
