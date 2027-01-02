---
title: "borgmatic(1)"
name: "borgmatic"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borgmatic/"
description: "borgmatic – backups manager for borgbackup"
---

<p>borgmatic – backups manager for borgbackup</p> <h2>SYNOPSIS</h2>
<pre><code>borgmatic [options]</code></pre><h2>DESCRIPTION</h2>
<p>A simple wrapper script for the Borg backup software that creates and prunes backups. If none of the action options are given, then borgmatic defaults to: prune, create, and check archives.</p> <h2>OPTIONS</h2> <h3>optional arguments</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Show this help message and exit</dd>
</dl> <h3>global arguments</h3>
<dl> 
<dt>-c <i>[CONFIG_PATHS [CONFIG_PATHS ...]]</i>, --config <i>[CONFIG_PATHS [CONFIG_PATHS ...]]</i></dt> 
<dd>Configuration filenames or directories, defaults to: /etc/borgmatic/config.yaml /etc/borgmatic.d /root/.config/borgmatic/config.yaml</dd> 
<dt>--excludes <i>EXCLUDES_FILENAME</i></dt> 
<dd>Deprecated in favor of exclude_patterns within configuration</dd> 
<dt>-n, --dry-run</dt> 
<dd>Go through the motions, but do not actually write to any repositories</dd> 
<dt>-nc, --no-color</dt> 
<dd>Disable colored output</dd> 
<dt>-v <i>{0,1,2}</i>, --verbosity <i>{0,1,2}</i></dt> 
<dd>Display verbose progress to the console (from none to lots: 0, 1, or 2)</dd> 
<dt>--syslog-verbosity <i>{0,1,2}</i></dt> 
<dd>Display verbose progress to syslog (from none to lots: 0, 1, or 2). Ignored when console is interactive</dd> 
<dt>--version</dt> 
<dd>Display installed version number of borgmatic and exit</dd>
</dl> <h3>actions</h3>
<p>Specify zero or more actions. Defaults to prune, create, and check. Use –help with action for details:</p>
<dl> 
<dt>init (<i>--init, -I</i>)</dt> 
<dd>Initialize an empty Borg repository</dd> 
<dt>prune (<i>--prune, -p</i>)</dt> 
<dd>Prune archives according to the retention policy</dd> 
<dt>create (<i>--create, -C</i>)</dt> 
<dd>Create archives (actually perform backups)</dd> 
<dt>check (<i>--check, -k</i>)</dt> 
<dd>Check archives for consistency</dd> 
<dt>extract (<i>--extract, -x</i>)</dt> 
<dd>Extract a named archive to the current directory</dd> 
<dt>list (<i>--list, -l</i>)</dt> 
<dd>List archives</dd> 
<dt>info (<i>--info, -i</i>)</dt> 
<dd>Display summary information on archives</dd>
</dl> <h2>SEE ALSO</h2>
<p>The borgmatic source code and all documentation may be downloaded from <a href="https://github.com/witten/borgmatic">https://github.com/witten/borgmatic</a></p> <h2>AUTHORS</h2>
<p>Dan Helfman <a href="mailto:witten@torsion.org">witten@torsion.org</a>.</p>
