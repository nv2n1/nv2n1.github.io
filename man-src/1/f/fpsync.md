---
title: "fpsync(1)"
name: "fpsync"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fpsync/"
description: "fpsync – Synchronize directories in parallel using fpart and an external tool"
---

<p><code>fpsync</code> – Synchronize directories in parallel using fpart and an external tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fpsync</code></td> <td>[<code>-p</code>] [<code>-n</code> <var>jobs</var>] [<code>-w</code> <var>wrks</var>] [<code>-m</code> <var>tool</var>] [<code>-T</code> <var>path</var>] [<code>-f</code> <var>files</var>] [<code>-s</code> <var>size</var>] [<code>-E</code>] [<code>-o</code> <var>toolopts</var>] [<code>-O</code> <var>fpartopts</var>] [<code>-S</code>] [<code>-t</code> <var>tmpdir</var>] [<code>-d</code> <var>shdir</var>] [<code>-M</code> <var>mailaddr</var>] [<code>-v</code>] src_dir/ dst_url/</td> </tr>
</table><table> <tr> <td><code>fpsync</code></td> <td><code>-l</code></td> </tr>
</table><table> <tr> <td><code>fpsync</code></td> <td><code>-r</code> <var>runid</var> [<code>-R</code>] <code>[OPTIONS...]</code></td> </tr>
</table><table> <tr> <td><code>fpsync</code></td> <td><code>-a</code> <var>runid</var></td> </tr>
</table><table> <tr> <td><code>fpsync</code></td> <td><code>-D</code> <var>runid</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>fpsync</code> tool synchronizes directories in parallel using fpart(1) and <a href="/docs/linux/man/1-rsync/">rsync</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1) or <a href="/docs/linux/man/1-tar/">tar</a>(1). It computes subsets of src_dir/ and spawns jobs to synchronize them to dst_url/.</p>
<p>Synchronization jobs can be executed either locally or remotely (using SSH workers, see option <code>-w</code>) and are executed on-the-fly while filesystem crawling goes on. This makes <code>fpsync</code> a good tool for migrating large filesystems.</p> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><code>-t</code> <var>tmpdir</var></dt> 
<dd>Set <code>fpsync</code> temporary directory to <var>tmpdir</var>. This directory remains local and does not need to be shared amongst SSH workers when using the <code>-w</code> option. Default: /tmp/fpsync</dd> 
<dt><code>-d</code> <var>shdir</var></dt> 
<dd>Set <code>fpsync</code> shared directory to <var>shdir</var>. This option is mandatory when using SSH workers and set by default to <var>tmpdir</var> when running locally. The specified directory must be an absolute path ; it will be used to handle communications with SSH hosts (sharing partitions and log files) and, as a consequence, must be made available to all participating hosts (e.g. through a r/w NFS mount), including the master one running <code>fpsync</code>.</dd> 
<dt><code>-M</code> <var>mailaddr</var></dt> 
<dd>Send an e-mail to <var>mailaddr</var> after a run. Multiple -space-separated- addresses can be specified. That option requires the <a href="/docs/linux/man/1-mail/">mail</a>(1) client to be installed and configured on the master host running <code>fpsync</code>.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Can be be specified several times to increase verbosity level.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help</dd>
</dl> <h2>SYNCHRONIZATION OPTIONS</h2>
<dl> 
<dt><code>-m</code> <var>tool</var></dt> 
<dd>External copy <var>tool</var> used to synchronize files. Currently supported tools are: <b>rsync</b>, <b>cpio</b>, <b>pax</b>, <b>tar</b>, and <b>tarify</b>. Default: <b>rsync</b>. Special tool <b>tarify</b> generates tarballs into destination directory.</dd> 
<dt><code>-T</code> <var>path</var></dt> 
<dd>Specify absolute <var>path</var> of copy tool (guessed by default). If you force a specific <var>path</var>, the copy tool must be present at that <var>path</var> on each worker. That <var>path</var> cannot be changed when resuming a run.</dd> 
<dt><code>-f</code> <var>files</var></dt> 
<dd>Transfer at most <var>files</var> files or directories per sync job. <b>0</b> means unlimited but you must at least specify one file or size limit. Default: <b>2000</b></dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>Transfer at most <var>size</var> bytes per sync job. <b>0</b> means unlimited but you must at least specify one file or size limit. You can use a human-friendly unit suffix here (k, m, g, t, p). <br/> Default: <b>4294967296</b> (4 GB)</dd> 
<dt><code>-E</code></dt> 
<dd>Work on a per-directory basis (rsync tool only). In that mode, <code>fpsync</code> works with lists of directories instead of files. That mode may generate coarse-grained lists but enables <a href="/docs/linux/man/1-rsync/">rsync</a>(1) 's <code>--delete</code> option by default ( <b>WARNING</b>!!! ), making it a good candidate for a final (cleaning) pass after several incremental passes using standard (file) mode. When option <code>-E</code> is specified twice, it enables 'aggressive' mode which isolates erroneous directories and enables recursive synchronization for them. This advanced mode can be useful to try to overcome transcient errors such as Linux SMB client deferring <code>opendir</code>() calls to support compound SMB requests.</dd> 
<dt><code>-o</code> <var>toolopts</var></dt> 
<dd>Override default <a href="/docs/linux/man/1-rsync/">rsync</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1) or <a href="/docs/linux/man/1-tar/">tar</a>(1) options with <var>toolopts</var>. Use this option with care as certain options are incompatible with a parallel usage (e.g. rsync's <code>--delete</code>). Default for rsync: “-lptgoD -v --numeric-ids”. Empty for cpio, pax, tar and tarify.</dd> 
<dt><code>-O</code> <var>fpartopts</var></dt> 
<dd>Override default fpart(1) options with <var>fpartopts</var>. Options and values must be separated by a pipe character. <br/> Default: “-x|.zfs|-x|.snapshot*|-x|.ckpt”.</dd> 
<dt><code>-S</code></dt> 
<dd>Sudo mode. Use <a href="/docs/linux/man/8-sudo/">sudo</a>(8) for filesystem crawling and synchronizations.</dd> 
<dt>src_dir/</dt> 
<dd>Source directory. It must be absolute and available on all participating hosts (including the master one, running <code>fpsync</code>).</dd> 
<dt>dst_url/</dt> 
<dd>Destination directory or URL (rsync tool only). If a remote URL is provided, it must be supported by <a href="/docs/linux/man/1-rsync/">rsync</a>(1). All participating workers must be able to reach that target.</dd>
</dl> <h2>JOB HANDLING AND DISPATCHING OPTIONS</h2>
<dl> 
<dt><code>-n</code> <var>jobs</var></dt> 
<dd>Start <var>jobs</var> concurrent sync jobs (either locally or remotely, see below) per run. Default: <b>2</b></dd> 
<dt><code>-w</code> <var>wrks</var></dt> 
<dd>Use remote SSH <var>wrks</var> to synchronize files. Synchronization jobs are executed locally when this option is not set. <var>wrks</var> is a space-separated list of login@machine connection strings and can be specified several times. You must be allowed to connect to those machines using a SSH key to avoid user interaction.</dd>
</dl> <h2>RUN HANDLING OPTIONS</h2>
<dl> 
<dt><code>-p</code></dt> 
<dd>Prepare mode: prepare, test synchronization environment, start fpart(1) and create partitions but do <b>not</b> actually start transfers. That mode can be used to create a run that can then be resumed using option <code>-r</code>.</dd> 
<dt><code>-l</code></dt> 
<dd>List previous runs and their status.</dd> 
<dt><code>-r</code> <var>runid</var></dt> 
<dd>Resume run <var>runid</var> and restart synchronizing remaining partitions from a previous run. <var>runid</var> is displayed when using verbose mode (see option <code>-v</code>) or prepare mode (option <code>-p</code>) and can be retrieved afterwards using option <code>-l</code>. Note that filesystem crawling is skipped when resuming a previous run. As a consequence, options <code>-m</code>, <code>-f</code>, <code>-s</code>, <code>-E</code>, <code>-o</code>, <code>-O</code>, <code>-S</code>, src_dir/, and dst_url/ are ignored.</dd> 
<dt><code>-R</code></dt> 
<dd>Replay mode: when using option <code>-r</code>, force re-synchronizing run's all partitions instead of remaining ones only. That mode can be useful to skip filesystem crawling when you have to replay a final pass several times and you know directory structure has not changed in the meantime (you may miss files if you use replay mode with a standard, file-based, run).</dd> 
<dt><code>-a</code> <var>runid</var></dt> 
<dd>Archive run <var>runid</var> (including partition files, logs, queue and work directories) to <var>tmpdir</var>. That option requires the <a href="/docs/linux/man/1-tar/">tar</a>(1) client to be installed on the master host running <code>fpsync</code>.</dd> 
<dt><code>-D</code> <var>runid</var></dt> 
<dd>Delete run <var>runid</var> (including partition files, logs, queue and work directories).</dd>
</dl> <h2>RUNNING FPSYNC</h2>
<p>Each <code>fpsync</code> run generates a unique <var>runid</var>, which is displayed in verbose mode (see option <code>-v</code>) and within log files. You can use that <var>runid</var> to resume a previous run (see option <code>-r</code>). <code>fpsync</code> will then restart synchronizing data from the parts that were being synchronized at the time it stopped.</p>
<p>This unique feature gives the administrator the ability to stop <code>fpsync</code> and restart it later, without having to restart the whole filesystem crawling and synchronization process. Note that resuming is only possible when filesystem crawling step has finished.</p>
<p>During synchronization, you can press CTRL-C to interrupt the process. The first CTRL-C prevents new synchronizations from being submitted and the process will wait for current synchronizations to be finished before exiting. If you press CTRL-C again, current synchronizations will be killed and <code>fpsync</code> will exit immediately. When using option <code>-E</code> to enable directory mode and rsync's <code>--delete</code> option, keep in mind that killing rsync processes may lead to a situation where certain files have been updated and others not deleted yet (because the deletion process is postponed using rsync's <code>--delete-after</code> option).</p>
<p>On certain systems, CTRL-T can be pressed to get the status of current and remaining parts to be synchronized. This can also be achieved by sending a SIGINFO to the <code>fpsync</code> process.</p>
<p>Whether you use verbose mode or not, everything is logged within shdir/log/.</p> <h2>EXAMPLES</h2>
<p>Here are some examples:</p>
<dl> 
<dt><code>fpsync -n 4 /usr/src/ /var/src/</code></dt> 
<dd> <p>Synchronizes /usr/src/ to /var/src/ using 4 local jobs.</p> </dd> 
<dt><code>fpsync -n 2 -w login@machine1 -w login@machine2 -d /mnt/fpsync /mnt/src/ /mnt/dst/</code></dt> 
<dd> <p>Synchronizes /mnt/src/ to /mnt/dst/ using 2 concurrent jobs executed remotely on 2 SSH workers (machine1 and machine2). The shared directory is set to /mnt/fpsync and mounted on the machine running <code>fpsync</code>, as well as on machine1 and machine2. The source directory (/mnt/src/) is also available on those 3 machines, while the destination directory (/mnt/dst/) is mounted on SSH workers only (machine1 and machine2).</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Parallelizing <a href="/docs/linux/man/1-rsync/">rsync</a>(1) can make several options not usable, such as <code>--delete</code>. If your source directory is live while <code>fpsync</code> is running, you will have to delete extra files from destination directory. This is traditionally done by using a final -offline- <a href="/docs/linux/man/1-rsync/">rsync</a>(1) pass that will use this option, but you can also use <code>fpsync</code> and option <code>-E</code> to perform the same task using several workers.</p>
<p><code>fpsync</code> enqueues synchronization jobs on disk, within the tmpdir/queue directory. Be careful to host this queue on a filesystem that can handle fine-grained mtime timestamps (i.e. with a sub-second precision) if you want the queue to be processed in order when fpart(1) generates several jobs per second. On FreeBSD, VFS(9) timestamps' precision can be tuned using the 'vfs.timestamp_precision' sysctl. See vfs_timestamp(9).</p>
<p>Contrary to <a href="/docs/linux/man/1-rsync/">rsync</a>(1), <code>fpsync</code> enforces the final '/' on the source directory. It means that directory <b>contents</b> are synchronized, not the source directory itself (i.e. you will not get a subdirectory of the name of the source directory in the target directory after synchronization).</p>
<p>Before starting filesystem crawling, <code>fpsync</code> changes its current working directory to src_dir/ and generates partitions containing <b>relative</b> paths (all starting with './'). This is important to keep in mind when modifying <var>toolopts</var> or <var>fpartopts</var> dealing with file or directory paths.</p>
<p>If you want to run <code>fpsync</code> in the background, your shell must support enabling job control without a tty in non-interactive mode. As of this writing, Dash does not support that feature and will send a SIGTTIN to the whole process group, suspending fpsync execution.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpio/">cpio</a>(1), fpart(1), <a href="/docs/linux/man/1-mail/">mail</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1), <a href="/docs/linux/man/1-rsync/">rsync</a>(1), <a href="/docs/linux/man/1-tar/">tar</a>(1), <a href="/docs/linux/man/8-sudo/">sudo</a>(8)</p> <h2>AUTHOR, AVAILABILITY</h2>
<p>Fpsync has been written by Ganaël LAPLANCHE and is available under the BSD license on <a href="http://contribs.martymac.org">http://contribs.martymac.org</a></p> <h2>BUGS</h2>
<p>No bug known (yet).</p>
