---
title: "pg_checksums(1)"
name: "pg_checksums"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_checksums/"
description: "pg_checksums – enable, disable or check data checksums in a PostgreSQL database cluster"
---

<p>pg_checksums – enable, disable or check data checksums in a PostgreSQL database cluster</p> <h2>SYNOPSIS</h2>
<pre><code>pg_checksums [option...] [[-D | --pgdata]datadir]</code></pre><h2>DESCRIPTION</h2>
<p>pg_checksums checks, enables or disables data checksums in a PostgreSQL cluster. The server must be shut down cleanly before running pg_checksums. When verifying checksums, the exit status is zero if there are no checksum errors, and nonzero if at least one checksum failure is detected. When enabling or disabling checksums, the exit status is nonzero if the operation failed.</p>
<p>When verifying checksums, every file in the cluster is scanned. When enabling checksums, each relation file block with a changed checksum is rewritten in-place. Disabling checksums only updates the file pg_control.</p> <h2>OPTIONS</h2>
<p>The following command-line options are available:</p>
<p><b>-D </b><b></b><i>directory</i> <br/> <b>--pgdata=</b><b></b><i>directory</i></p>
<p>Specifies the directory where the database cluster is stored.</p>
<p><b>-c</b> <br/> <b>--check</b></p>
<p>Checks checksums. This is the default mode if nothing else is specified.</p>
<p><b>-d</b> <br/> <b>--disable</b></p>
<p>Disables checksums.</p>
<p><b>-e</b> <br/> <b>--enable</b></p>
<p>Enables checksums.</p>
<p><b>-f </b><b></b><i>filenode</i> <br/> <b>--filenode=</b><b></b><i>filenode</i></p>
<p>Only validate checksums in the relation with filenode <i>filenode</i>.</p>
<p><b>-N</b> <br/> <b>--no-sync</b></p>
<p>By default, <b>pg_checksums</b> will wait for all files to be written safely to disk. This option causes <b>pg_checksums</b> to return without waiting, which is faster, but means that a subsequent operating system crash can leave the updated data directory corrupt. Generally, this option is useful for testing but should not be used on a production installation. This option has no effect when using --check.</p>
<p><b>-P</b> <br/> <b>--progress</b></p>
<p>Enable progress reporting. Turning this on will deliver a progress report while checking or enabling checksums.</p>
<p><b>--sync-method=</b><b></b><i>method</i></p>
<p>When set to fsync, which is the default, <b>pg_checksums</b> will recursively open and synchronize all files in the data directory. The search for files will follow symbolic links for the WAL directory and each configured tablespace.</p><p>On Linux, syncfs may be used instead to ask the operating system to synchronize the whole file systems that contain the data directory, the WAL files, and each tablespace. See recovery_init_sync_method for information about the caveats to be aware of when using syncfs.</p>
<p>This option has no effect when <b>--no-sync</b> is used.</p> <p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Enable verbose output. Lists all checked files.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_checksums version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_checksums command line arguments, and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>PGDATA</b></p>
<p>Specifies the directory where the database cluster is stored; can be overridden using the <b>-D</b> option.</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p> <h2>NOTES</h2>
<p>Enabling checksums in a large cluster can potentially take a long time. During this operation, the cluster or other programs that write to the data directory must not be started or else data loss may occur.</p>
<p>When using a replication setup with tools which perform direct copies of relation file blocks (for example <b>pg_rewind</b>(1)), enabling or disabling checksums can lead to page corruptions in the shape of incorrect checksums if the operation is not done consistently across all nodes. When enabling or disabling checksums in a replication setup, it is thus recommended to stop all the clusters before switching them all consistently. Destroying all standbys, performing the operation on the primary and finally recreating the standbys from scratch is also safe.</p>
<p>If pg_checksums is aborted or killed while enabling or disabling checksums, the cluster's data checksum configuration remains unchanged, and pg_checksums can be re-run to perform the same operation.</p>
