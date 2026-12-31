---
title: "amgetconf(8)"
name: "amgetconf"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amgetconf/"
description: "amgetconf – look up configuration parameters and manipulate debug logs"
---

<p>amgetconf – look up configuration parameters and manipulate debug logs</p> <h2>SYNOPSIS</h2>
<pre><code>amgetconf [-l|--list] [--platform] [--distro] [--client] [--execute-where client|server] [-o configoption...] [config] parameter</code></pre><h2>DESCRIPTION</h2>
<p><b>Amgetconf</b> has three main jobs: to fetch configuration information from the Amanda configuration; to fetch build-time configuration values; and to open and close debug logs for shell scripts. Each is treated in its own subsection, below.</p>
<p>If <i>config</i> is not specified, <b>amgetconf</b> assumes it is being run from the configuration directory and that <i>amanda.conf</i> is present. The order of options and arguments does not matter. <i>parameter</i> is always case-insensitive, and '-' and '_' are treated as identical, just as in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5).</p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) for information on the -o option.</p> <h3>AMANDA CONFIGURATION</h3>
<p>If <i>parameter</i> is a configuration keyword (from <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)), then amgetconf will return the corresponding value. For keywords which can take multiple values, amgetconf will return all values, one on each line.</p>
<p>Values in configuration subsections are specified with parameters of the form TYPE:NAME:PARAMETER, where TYPE is the subsection type (one of dumptype, tapetype, interface, holdingdisk, application-tool, or script-tool; NAME is the name of the subsection (e.g., user-tar), and PARAMETER is the name of the disired parameter within that subsection.</p>
<p>The --list option lists the subsections of a certain type, where the type is givein as the parameter.</p>
<p>The --client option is equivalent to --execute-where client (below).</p>
<p>The --execute-where option tells amgetconf whether to operate on the client or the server; the server is the default.</p> <h3>BUILD CONFIGURATION</h3>
<p>If <i>parameter</i> begins with build., then the following name is a build environment variable. Variables without a value (e.g. XFSDUMP on a system that does not support that type of file system) will not report an error and will return an empty string as the value. Some boolean variables (e.g. <i>USE_AMANDAHOSTS</i>) will return 1 if the flag is set or an empty string if it is not, while others return yes or no, as indicated below (the difference is historical).</p>
<p>Combining the --list option with the parameter build will enumerate all available build parameters.</p>
<p><b>Build Parameters</b></p>
<p>bindir, sbindir, libexecdir, mandir</p>
<p>Install directories</p>
<p>AMANDA_TMPDIR, CONFIG_DIR, AMANDA_DBGDIR, GNUTAR_LISTED_INCREMENTAL_DIR</p>
<p>Runtime directories</p>
<p>listed_inc_dir</p>
<p>Same as GNUTAR_LISTED_INCREMENTAL_DIR</p>
<p>CC, VERSION, ASSERTIONS, LOCKING</p>
<p>Build information. ASSERTIONS is 1 or empty.</p>
<p>DUMP, RESTORE, VDUMP, VRESTORE, XFSDUMP, XFSRESTORE, VXDUMP, VXRESTORE, SAMBA_CLIENT, GNUTAR, STAR, COMPRESS_PATH, UNCOMPRESS_PATH</p>
<p>Paths to various utility progarms (empty if they are not found or not used)</p>
<p>AIX_BACKUP</p>
<p>Is DUMP the AIX backup program? (empty or 1)</p>
<p>DUMP_RETURNS_1</p>
<p>Does DUMP return 1 on success? (empty or 1)</p>
<p>BSD_SECURITY, BSDUDP_SECURITY, BSDTCP_SECURITY, KRB5_SECURITY, SSH_SECURITY, RSH_SECURITY</p>
<p>Indicate which authentication mechanisms are available (yes or no).</p>
<p>USE_AMANDAHOSTS</p>
<p>Should the &quot;bsd&quot; authentication mechanism use amandahosts? (yes or no).</p>
<p>AMANDA_DEBUG_DAYS</p>
<p>Number of days after which debug logs are deleted.</p>
<p>DEFAULT_SERVER, DEFAULT_CONFIG, DEFAULT_TAPE_SERVER, DEFAULT_TAPE_DEVICE</p>
<p>Default values for configuration parameters</p>
<p>CLIENT_LOGIN</p>
<p>Userid under which the client runs (from --with-user).</p>
<p>USE_RUNDUMP</p>
<p>Should Amanda use the rundump wrapper? (empty or 1)</p>
<p>CHECK_USERID</p>
<p>Does Amanda check that userids are correct? (empty or 1)</p>
<p>COMPRESS_SUFFIX, COMPRESS_FAST_OPT, COMPRESS_BEST_OPT, UNCOMPRESS_OPT</p>
<p>Command-line options for the compression program.</p> <h3>DEBUG LOG MANAGEMENT</h3>
<p><br/>
<b>Note</b>
<br/>
That this application is responsible for debug logs is a historical quirk, but the functionality is widely used.</p> <p>If <i>parameter</i> begins with <i>dbopen.</i>, the string following the period is a program name and an Amanda debug file will be created for the caller. The name of the logfile is returned.</p>
<p>If <i>parameter</i> begins with <i>dbclose.</i>, the string following the period is a program name previously used with <i>dbopen.</i>, followed by a colon (:) and the previously opened file name. The name of the logfile is returned.</p> <h2>EXAMPLES</h2>
<p>Find out the path to the log file directory:</p>
<pre>% amgetconf daily logdir
/usr/local/etc/amanda/daily/logs</pre>
<p>Find out the current tape type:</p>
<pre>% amgetconf daily tapetype
DLT4000-IV</pre>
<p>Find out that tape type's length:</p>
<pre>% amgetconf daily tapetype:DLT4000-IV:length
1024000</pre>
<p>List the other available tapetype:</p>
<pre>% amgetconf daily --list tapetype
DISK
QIC-60
DEC-DLT2000
...</pre>
<p>Find out the configuration directory:</p>
<pre>% amgetconf build.CONFIG_DIR
/usr/local/etc/amanda/</pre>
<p>List all build-time parameters</p>
<pre>% amgetconf --list build
AIX_BACKUP
AMANDA_DBGDIR
AMANDA_DEBUG_DAYS
...</pre>
<p>On which platform we are running</p>
<pre>% amgetconf --platform
Fedora release 22 (Twenty Two)</pre>
<p>On which distro we are running</p>
<pre>% amgetconf --distro
Fedora</pre>
<p>Create, use and close a debug file in a script:</p>
<pre>% debug_file=`amgetconf daily dbopen.myscript`
% echo debug information &gt;&gt; $debug_file
% amgetconf daily dbclose.myscript:$debug_file</pre> <h2>MESSAGES</h2>
<p>amgetconf: no such parameter <i>param</i></p>
<p>Parameter <i>param</i> is not a known keyword (e.g. not a valid <i>amanda.conf</i> keyword).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
