---
title: "r2pm(1)"
name: "r2pm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r2pm/"
description: "r2pm – Radare2 Package Manager"
---

<p><code>r2pm</code> – Radare2 Package Manager</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>r2pm</code></td> <td>[<code>-acdeHhijlpqrRstuUvw</code>] [<var>pkgs...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The package manager for Radare2, allowing installation, update, uninstallation, and discovery of plugins and tools.</p>
<dl> 
<dt><code>-a</code> <var>repository</var></dt> 
<dd>Add or delete external repository. Using '-a repository' adds a repository, and '-a -repository' deletes it. Use with no arguments to list all registered repos.</dd> 
<dt><code>-c</code> <var>pkgname</var></dt> 
<dd>Clear cached sources for the given package. Use <code>-cp</code> to clean the user plugin directory</dd> 
<dt><code>-d,</code> <code>doc</code> <var>pkgname</var></dt> 
<dd>Show documentation and source for given package script</dd> 
<dt><code>-e</code> <var>pkgname</var></dt> 
<dd>Edit using $EDITOR the given package script</dd> 
<dt><code>-f</code></dt> 
<dd>Force operation. Requires <code>-U</code>, <code>-i</code> or <code>-u</code></dd> 
<dt><code>-gi</code> <var>pkg</var></dt> 
<dd>Global install (system-wide)</dd> 
<dt><code>-h</code></dt> 
<dd>Display help message</dd> 
<dt><code>-H</code> [variable]</dt> 
<dd>List all or selected r2pm environment variables</dd> 
<dt><code>-i</code> <var>pkgname</var></dt> 
<dd>Install/update package and its dependencies</dd> 
<dt><code>-I</code></dt> 
<dd>Information about the repository and installed packages</dd> 
<dt><code>-j</code></dt> 
<dd>JSON output. Requires <code>-l</code>, <code>-s</code> or <code>-v</code></dd> 
<dt><code>-l</code></dt> 
<dd>List installed packages</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet. Requires an action</dd> 
<dt><code>-r</code> <var>cmd ...args</var></dt> 
<dd>Run shell command with R2PM_BINDIR in PATH</dd> 
<dt><code>-R</code> <var>pkgname</var></dt> 
<dd>Reload plugin (See R2PM_RELOAD code block package)</dd> 
<dt><code>-s</code> [keyword]</dt> 
<dd>Search available packages in database matching a string. Return error code if no package was found</dd> 
<dt><code>-t</code> <var>YYYY-MM-DD</var></dt> 
<dd>Set the package checkout date. Requires an action</dd> 
<dt><code>-u</code> <var>pkgname</var></dt> 
<dd>Uninstall package (see -f to force uninstall)</dd> 
<dt><code>-uci</code> <var>pkgname</var></dt> 
<dd>Uninstall + clean + install</dd> 
<dt><code>-ui</code> <var>pkgname</var></dt> 
<dd>Uninstall + install</dd> 
<dt><code>-U</code></dt> 
<dd>Download/initialize or update database (-f for a clean clone)</dd> 
<dt><code>-UU</code></dt> 
<dd>Same as -U but upgrade all the installed r2 plugins</dd> 
<dt><code>-v</code></dt> 
<dd>Show version</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SUDO</code></dt> 
<dd>Command to use for system-wide installs (default: sudo)</dd> 
<dt><code>R2PM_PLUGDIR</code></dt> 
<dd>Directory for user plugins (default: ~/.local/share/radare2/plugins)</dd> 
<dt><code>R2PM_BINDIR</code></dt> 
<dd>Directory for user binaries (default: ~/.local/share/radare2/prefix/bin)</dd> 
<dt><code>R2PM_MANDIR</code></dt> 
<dd>Directory for user man pages (default: ~/.local/share/radare2/prefix/man)</dd> 
<dt><code>R2PM_DOCDIR</code></dt> 
<dd>Directory for user documentation (default: ~/.local/share/radare2/prefix/doc)</dd> 
<dt><code>R2PM_OFFLINE</code></dt> 
<dd>Disable online operations (default: 0)</dd> 
<dt><code>R2PM_DBDIR</code></dt> 
<dd>Directory for r2pm database (default: ~/.local/share/radare2/r2pm/db)</dd> 
<dt><code>R2PM_GITDIR</code></dt> 
<dd>Directory for git repositories (default: ~/.local/share/radare2/r2pm/git)</dd> 
<dt><code>R2PM_GITSKIP</code></dt> 
<dd>Skip git pull operations when set</dd> 
<dt><code>R2PM_TIME</code></dt> 
<dd>Point in time to use for git checkout (format: YYYY-MM-DD)</dd> 
<dt><code>R2_LOG_LEVEL</code></dt> 
<dd>Control verbosity of log messages</dd> 
<dt><code>R2PM_INCDIR</code></dt> 
<dd>Directory for include files</dd> 
<dt><code>R2PM_LIBDIR</code></dt> 
<dd>Directory for libraries</dd> 
<dt><code>R2PM_PREFIX</code></dt> 
<dd>Installation prefix</dd>
</dl> <h2>EXAMPLES</h2>
<p>Install a package</p>
<p> <br/> $ r2pm -i yara3</p>
<p>Clean cache and then install (don't git pull on $R2PM_GITDIR/yara3)</p>
<p> <br/> $ r2pm -ci yara3</p>
<p>Avoid init/update calls (don't git pull on $R2PM_DBDIR)</p>
<p> <br/> $ R2PM_OFFLINE=1 r2pm -i yara</p>
<p>Uninstall a package</p>
<p> <br/> $ r2pm -u yara3</p>
<p>Force uninstall a package</p>
<p> <br/> $ r2pm -fu yara3</p>
<p>Search a package</p>
<p> <br/> $ r2pm -s yara</p>
<p>List installed packages</p>
<p> <br/> $ r2pm -l</p>
<p>Update database and upgrade all installed packages</p>
<p> <br/> $ r2pm -UU</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;.</p>
