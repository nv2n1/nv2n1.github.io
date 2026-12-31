---
title: "amcheck(8)"
name: "amcheck"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcheck/"
description: "amcheck – run Amanda self-checks"
---

<p>amcheck – run Amanda self-checks</p> <h2>SYNOPSIS</h2>
<pre><code>amcheck [-am] [-w] [-sclt] [-M address] [--client-verbose] [--exact-match] [-o configoption...] config [host [disk...]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amcheck</b> runs a number of self-checks on both the Amanda tape server host and the Amanda client hosts.</p>
<p>On the tape server host, <b>amcheck</b> can go through the same tape checking used at the start of the nightly <b>amdump</b> run to verify the correct tape for the next run is mounted.</p>
<p><b>Amcheck</b> can also do a self-check on all client hosts to make sure each host is running and that permissions on filesystems to be backed up are correct.</p>
<p>You can specify many host/disk expressions, only disks that match an expression will be checked. All disks are checked if no expressions are given.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>Run the tape server local and tape checks (same as <b>-lt</b>).</p>
<p><b>-c</b></p>
<p>Run the client host checks. Multiple specific clients can be checked by specifying the client name.</p>
<p><b>-l</b></p>
<p>Run the local tests (e.g. permissions) on the server host.</p>
<p><b>-t</b></p>
<p>Run the tape tests on the server host.</p>
<p><b>-w</b></p>
<p>Enables a DESTRUCTIVE check for write-protection on the tape (which would otherwise cause the subsequent <b>amdump</b> to fail). If the tape is writable, this check causes all data after the tape label to be erased. If the <b>autolabel</b> option is enabled, this check may ERASE any non-Amanda tape in the drive or changer. The check enable the tape tests on the server host and is only made if the tape is otherwise correct.</p>
<p><b>-m</b></p>
<p>Nothing is printed, but mail is sent if any errors are detected. The mail goes to the <b>mailto</b> address specified in the <i>amanda.conf</i> file or the <i>address</i> value if <b>-M</b> is set.</p>
<p><b>-a</b></p>
<p>Like <b>-m</b> but the mail is always sent.</p>
<p><b>-M</b> <i>address</i></p>
<p>Mail the report to <i>address</i> instead of the <b>mailto</b> value from <i>amanda.conf</i>. Implies <b>-m</b>.</p>
<p><b>--client-verbose</b></p>
<p>Print all client messages.</p>
<p><b>--exact-match</b></p>
<p>The host and disk are parsed as exact values</p>
<p><i>host</i> [<i>disk</i>]*</p>
<p>Specify the host and disk on which the command will work.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p>
<p>The default is <b>-cs</b>.</p> <h2>EXAMPLES</h2>
<p>In this example, both the tape server and client tests are run. The results are displayed on standard output.</p>
<pre>% amcheck daily
Amanda Tape Server Host Check
-----------------------------
/amanda2/amanda/work: 911475 KB disk space available, that's plenty.
NOTE: skipping tape-writable test.
Tape VOL10 label ok.
Server check took 34.966 seconds.
Amanda Backup Client Hosts Check
--------------------------------
WARNING: northstar: selfcheck request timed out.  Host down?
WARNING: drinkme: selfcheck request timed out.  Host down?
WARNING: scruffy: selfcheck request timed out.  Host down?
Client check: 136 hosts checked in 51.945 seconds, 3 problems found.
(brought to you by Amanda 2.5.0) </pre>
<p>In this example, if the line <b>mailto csd-amanda</b> is in <i>amanda.conf</i>, mail will be sent to <b>csd-amanda</b> if the server check returns an error.</p>
<pre>% amcheck -s -m daily </pre> <h2>MESSAGES</h2>
<p>fatal slot <i>slot</i>: <i>error message</i></p>
<p>(error) The tape changer detected some kind of fatal error while trying to load slot <i>slot</i>.</p>
<p>slot <i>slot</i>: <i>error message</i></p>
<p>(warning) The tape changer detected some kind of non-fatal error (e.g. an empty slot was detected) while trying to load slot <i>slot</i>, or an error was detected trying to read the tape label.</p>
<p>slot <i>slot</i>: date <i>YYYYMMDD</i> label <i>label</i> (<i>result</i>)</p>
<p>(info) Tape <i>label</i> in slot <i>slot</i> was loaded and found to have been last written on <i>YYYYMMDD</i>. If the tape is new, the date field will be an <i>X</i>. The <i>result</i> may be one of:</p><p>exact label match</p>
<p>This is the expected tape.</p>
<p>no match</p>
<p>This label does not match the <b>labelstr</b> pattern in <i>amanda.conf</i>. Tape scanning will continue.</p>
<p>active tape</p>
<p>This tape is still active and cannot be overwritten. Tape scanning will continue.</p>
<p>first labelstr match</p>
<p>This tape is the first one that matches the <b>labelstr</b> pattern in <i>amanda.conf</i>. Tape scanning will continue if necessary.</p>
<p>labelstr match</p>
<p>This tape is the next one that matches the <b>labelstr</b> pattern in <i>amanda.conf</i>. Tape scanning will continue.</p>
 <p>ERROR: cannot look up dump user <i>user</i></p>
<p>(error) Dump user <i>user</i> from <i>amanda.conf</i> could not be found in the system password information.</p>
<p>ERROR: cannot look up my own uid (<i>uid</i>)</p>
<p>(error) User id <i>uid</i> running <b>amcheck</b> could not be found in the system password information.</p>
<p>ERROR: running as user <i>runuser</i> instead of <i>dumpuser</i></p>
<p>(error) <b>Amcheck</b> should be run as the dump user <i>dumpuser</i> from <i>amanda.conf</i> instead of <i>runuser</i>.</p>
<p>ERROR: program dir <i>directory</i>: not accessible</p>
<p>(error) The directory Amanda expects to find its auxiliary programs in, <i>directory</i>, is not accessible.</p>
<p>ERROR: program <i>program</i>: does not exist</p>
<p>(error) Program <i>program</i> needed on the tape server could not be found.</p>
<p>ERROR: program <i>program</i>: not a file</p>
<p>(error) Program <i>program</i> needed on the tape server exists but is not a file.</p>
<p>ERROR: program <i>program</i>: not executable</p>
<p>(error) Program <i>program</i> needed on the tape server exists but is not executable.</p>
<p>WARNING: program <i>program</i>: not setuid-root</p>
<p>(warning) Program <i>program</i> needed on the tape server exists but should be owned by user &quot;root&quot; and setuid.</p>
<p>ERROR: <i>XXX</i> dir <i>directory</i>: not writable</p>
<p>(error) Directory <i>directory</i> is either not writable, i.e. the dump user will not be able to create or remove files, or cannot be accessed, perhaps because a parent directory does not allow search permission. The <i>XXX</i> may be:</p><p>log</p>
<p>for the Amanda log directory (see <b>logdir</b> in <b>amanda.conf</b>)</p>
<p>oldlog</p>
<p>for the directory that holds the old log files (see <b>logdir</b> in <b>amanda.conf</b>)</p>
<p>info</p>
<p>for an Amanda database information directory (see <b>curinfo</b> in <b>amanda.conf</b>) or</p>
<p>index</p>
<p>for an Amanda index directory (see <b>indexdir</b> in <b>amanda.conf</b>)</p>
<p>tapelist</p>
<p>for the <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5)</p>
 <p>NOTE: <i>XXX</i> dir <i>directory</i>: does not exist</p>
<p>(info) A database (info) or index directory does not exist or cannot be accessed. This might just mean this is a new client or disk, but if that is not the case, this should be treated as an error.</p>
<p>NOTE: it will be created on the next run</p>
<p>(info) This indicates the info directory listed in the previous message will be created on the next run.</p>
<p>ERROR: <i>XXX</i> dir <i>name</i>: not a directory</p>
<p>(error) <b>Amcheck</b> expected <i>name</i> to be a directory, but it is something else (e.g. file).</p>
<p>WARNING: info file file: does not exist</p>
<p>(warning) File <i>file</i> does not exist in the text format database. Since the parent directories do exist, the file should already have been created.</p>
<p>ERROR: info file name: not a file</p>
<p>(error) <b>Amcheck</b> expected <i>name</i> to be a file, but it is something else (e.g. file).</p>
<p>ERROR: info file file: not readable</p>
<p>(error) The text format database file <i>file</i> is not readable.</p>
<p>ERROR: log file file: not writable</p>
<p>(error) Log file <i>file</i> (file <b>log</b> in <b>logdir</b> from <b>amanda.conf</b>) is either not writable, or cannot be accessed, perhaps because a parent directory does not allow search permission.</p>
<p>ERROR: tape list <i>tapelist</i>: not writable</p>
<p>(error) <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5) is not writable or was not found.</p>
<p>ERROR: tape list <i>tapelist</i>: parse error</p>
<p>(error) <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5) could not be read or parsed.</p>
<p>WARNING: tapedev is /dev/null, dumps will be thrown away</p>
<p>(warning) The <b>tapedev</b> parameter in <b>amanda.conf</b> is set to /dev/null and Amanda uses that when debugging to throw all the dump images away.</p>
<p>WARNING: hold file file exists</p>
<p>(info) Hold file <i>file</i> exists and will cause <b>amdump</b> to pause at the beginning until it is removed.</p>
<p>ERROR: holding disk <i>disk</i>: statfs: <i>error message</i></p>
<p>(error) An error was returned from the <i>statfs</i> system call on holding disk <i>disk</i> (maybe because it does not exist).</p>
<p>ERROR: holding disk <i>disk</i>: not writable</p>
<p>(error) Holding disk <i>disk</i>, is not writable, probably because the caller does not have write permission or a parent directory does not allow search permission.</p>
<p>WARNING: holding disk <i>disk</i>: available space unknown <i>N</i> KB requested.</p>
<p>(warning) <b>Amcheck</b> could not determine the amount of available space on holding disk <i>disk</i> to see if there were at least <i>N</i> KBytes available.</p>
<p>WARNING: holding disk <i>disk</i>: only <i>F</i> KB free (<i>R</i> KB requested).</p>
<p>(warning) <i>amanda.conf</i> requested <i>R</i> KBytes of free space on holding disk <i>disk</i>, but only <i>F</i> KBytes were available. 10 MBytes is subtracted for each backup process (see the <b>inparallel</b> <i>amanda.conf</i> option) to allow for unexpected overruns.</p>
<p><br/>
<b>Note</b>
<br/>
Even though this message is listed as a warning, it causes <b>amcheck</b> to exit with a non-zero status.</p> <p>Holding disk <i>disk</i>: <i>N</i> KB disk space available, that's plenty.</p>
<p>(info) There was sufficient free space on holding disk <i>disk</i>.</p>
<p>WARNING: holding disk <i>disk</i>: only <i>F</i> KB free, using nothing</p>
<p>(warning) Holding disk <i>disk</i> has <i>F</i> KBytes of free space, but that is not enough for what is requested in <i>amanda.conf</i>.</p>
<p>Holding disk <i>disk</i>: <i>F</i> KB disk space available, using <i>U</i> KB</p>
<p>(info) Holding disk <i>disk</i> has <i>F</i> KBytes of free space and Amanda will be using up to <i>U</i> Kbytes.</p>
<p>WARNING: if a tape changer is not available, runtapes must be set to 1.</p>
<p>(warning) The <b>runtapes</b> <i>amanda.conf</i> option must be set to 1 if the <b>tpchanger</b> <i>amanda.conf</i> option is not set.</p>
<p>ERROR: <i>error message</i>.</p>
<p>(error) An error was detected while initializing the tape changer.</p>
<p>ERROR: <i>tape device</i>: <i>error message</i>.</p>
<p>(error) An error was detected while processing the tape label.</p>
<p>ERROR: cannot overwrite active tape <i>label</i>.</p>
<p>(error) Tape <i>label</i> is still active and cannot be used.</p>
<p>ERROR: label <i>label</i> doesn't match labelstr <i>pattern</i> .</p>
<p>(error) The label on tape <i>label</i> does not match the <b>labelstr</b> <i>amanda.conf</i> option.</p>
<p>(expecting a new tape)</p>
<p>(info) The tape is not OK and a new tape was expected.</p>
<p>(expecting tape <i>label</i> or a new tape)</p>
<p>(info) The tape is not OK and either tape <i>label</i> or a new tape was expected.</p>
<p>ERROR: tape <i>label</i> label ok, but is not writable.</p>
<p>(error) Tape <i>label</i> is OK, but the write enable test failed.</p>
<p>Tape <i>label</i> is writable.</p>
<p>(info) Tape <i>label</i> is OK and the write enable test succeeded.</p>
<p>NOTE: skipping tape-writable test.</p>
<p>(info) The tape write test (see the <b>-w</b> option) was not enabled.</p>
<p>WARNING: skipping tape test because amdump or amflush seem to be running, WARNING: if they are not, you must run amcleanup</p>
<p>(warning) It looked to <b>amcheck</b> like either <b>amdump</b> or <b>amflush</b> were running because a log file or amdump file exists. If they are not running, you probably need to run <b>amcleanup</b> to clear up a previous failure. Otherwise, you need to wait until they complete before running <b>amcheck</b>.</p>
<p>NOTE: skipping tape checks</p>
<p>(info) The tape tests are being skipped because you used the <b>-t</b> command line option.</p>
<p>WARNING: <i>compress</i> is not executable, server-compression and indexing will not work</p>
<p>(warning) Compression program <i>compress</i> is not executable, so compression on the tape server host and creating index files will not work.</p>
<p>Tape <i>label</i> label ok.</p>
<p>(info) Tape <i>label</i> is OK for the next run.</p>
<p>Server check took <i>S</i> seconds.</p>
<p>(info) Reports how long the tape server host checks took.</p>
<p>ERROR: <i>host</i>: could not resolve hostname</p>
<p>(error) Could not look up client hostname <i>host</i>.</p>
<p>Client check: <i>H</i> hosts checked in <i>S</i> seconds, <i>N</i> problems found.</p>
<p>(info) Reports the number of client hosts checked, how long it took and the number of errors detected.</p>
<p>WARNING: <i>host</i>: selfcheck request timed out. Host down?</p>
<p>(warning) There was no response from <i>host</i> when trying to do the client checks. The host might really be down or it might not be configured properly.</p>
<p>ERROR: <i>host</i> NAK: <i>message</i></p>
<p>(error) <i>Host</i> reported a negative acknowledgment error of <i>message</i> to the status check request.</p>
<p>ERROR: <i>host</i> NAK: [NAK parse failed]</p>
<p>(error) <b>Amcheck</b> could not parse the negative acknowledgment error from <i>host</i>. There might be an Amanda version mismatch between the host running <b>amcheck</b> and <i>host</i>.</p>
<p>ERROR: <i>host</i> [mutual-authentication failed]</p>
<p>(error) Kerberos authentication failed while contacting <i>host</i>.</p>
<p>ERROR: <i>host</i>: <i>message</i></p>
<p>(error) Error <i>message</i> was reported by the status check on <i>host</i>.</p> <h2>EXIT CODE</h2>
<p>The exit code of <b>amcheck</b> is one of:</p>
<pre> 0  = success
 1  = error</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
