---
title: "zebraidx(1)"
name: "zebraidx"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zebraidx/"
description: "zebraidx – Zebra Administrative Tool"
---

<p>zebraidx – Zebra Administrative Tool</p> <h2>SYNOPSIS</h2>
<pre><code>zebraidx [-c config] [-d database] [-f number] [-g group] [-l file] [-L] [-m mbytes] [-n] [-s] [-v level] [-t type] [-v] {command} [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>zebraidx</b> allows you to insert, delete or updates records in Zebra. <b>zebraidx</b> accepts a set options (see below) and exactly one command (mandatory).</p> <h2>COMMANDS</h2>
<p>update <i>directory</i></p>
<p>Update the register with the files contained in <i>directory</i>. If no directory is provided, a list of files is read from stdin. See Administration in the Zebra Manual.</p>
<p>delete <i>directory</i></p>
<p>Remove the records corresponding to the files found under <i>directory</i> from the register.</p>
<p>adelete <i>directory</i></p>
<p>Remove the records corresponding to the files found under <i>directory</i> from the register. Unlike command delete this command does not fail if a record does not exist (but which is attempted deleted).</p>
<p>commit</p>
<p>Write the changes resulting from the last update commands to the register. This command is only available if the use of shadow register files is enabled (see Shadow Registers in the Zebra Manual).</p>
<p>check <i>options</i></p>
<p>Runs consistency check of register. May take a long time. Options may be one of quick, default or full.</p>
<p>clean</p>
<p>Clean shadow files and &quot;forget&quot; changes.</p>
<p>create <i>database</i></p>
<p>Create database.</p>
<p>drop <i>database</i></p>
<p>Drop database (delete database).</p>
<p>init</p>
<p>Deletes an entire register (all files in shadow+register areas).</p> <h2>OPTIONS</h2>
<p>-c <i>config-file</i></p>
<p>Read the configuration file <i>config-file</i> instead of zebra.cfg.</p>
<p>-d <i>database</i></p>
<p>The records located should be associated with the database name <i>database</i> for access through the Z39.50 server.</p>
<p>-f <i>number</i></p>
<p>Specify how many per-record log lines, zebraidx, should produce during indexing and during register check (check command). If this option is not given, a value of 1000 is used.</p>
<p>-g <i>group</i></p>
<p>Update the files according to the group settings for <i>group</i> (see Zebra Configuration File in the Zebra manual).</p>
<p>-l <i>file</i></p>
<p>Write log messages to <i>file</i> instead of stderr.</p>
<p>-L</p>
<p>Makes zebraidx skip symbolic links. By default, zebraidx follows them.</p>
<p>-m <i>mbytes</i></p>
<p>Use <i>mbytes</i> of memory before flushing keys to background storage. This setting affects performance when updating large databases.</p>
<p>-n</p>
<p>Disable the use of shadow registers for this operation (see Shadow Registers in the Zebra manual).</p>
<p>-s</p>
<p>Show analysis of the indexing process. The maintenance program works in a read-only mode and doesn't change the state of the index. This options is very useful when you wish to test a new profile.</p>
<p>-t <i>type</i></p>
<p>Update all files as <i>type</i>. Currently, the types supported are text, alvis and grs<i>.subtype</i>. Generally, it is probably advisable to specify the record types in the zebra.cfg file (see Record Types in the Zebra manual), to avoid confusion at subsequent updates.</p>
<p>-V</p>
<p>Show Zebra version.</p>
<p>-v <i>level</i></p>
<p>Set the log level to <i>level</i>. <i>level</i> should be one of none, debug, and all.</p> <h2>FILES</h2>
<p>zebra.cfg</p> <h2>SEE ALSO</h2>
<p><b>zebrasrv</b>(8)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
