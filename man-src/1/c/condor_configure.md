---
title: "condor_configure(1)"
name: "condor_configure"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_configure/"
description: "condor_configure – HTCondor Manual"
---

<p>condor_configure – HTCondor Manual</p>
<p>Configure or install HTCondor</p>

 <h2>SYNOPSIS</h2>
<p>condor_configure or condor_install [--help] [--usage]</p><p>condor_configure or condor_install [--install[=&lt;path/to/release&gt;]] [--install-dir=&lt;path&gt;] [--prefix=&lt;path&gt;] [--local-dir=&lt;path&gt;] [--make-personal-condor] [--bosco] [--type = &lt; submit, execute, manager &gt;] [--central-manager = &lt; hostname&gt;] [--owner = &lt; ownername &gt;] [--maybe-daemon-owner] [--install-log = &lt; file &gt;] [--overwrite] [--ignore-missing-libs] [--force] [--no-env-scripts] [--env-scripts-dir = &lt; directory &gt;] [--backup] [--credd] [--verbose]</p><h2>DESCRIPTION</h2>
<p><i>condor_configure</i> and <i>condor_install</i> refer to a single script that installs and/or configures HTCondor on Unix machines. As the names imply, <i>condor_install</i> is intended to perform a HTCondor installation, and <i>condor_configure</i> is intended to configure (or reconfigure) an existing installation. Both will run with Perl 5.6.0 or more recent versions.</p>
<p><i>condor_configure</i> (and <i>condor_install</i>) are designed to be run more than one time where required. It can install HTCondor when invoked with a correct configuration via</p> 
<pre>$ condor_install
</pre>
<p>or</p> 
<pre>$ condor_configure --install
</pre>
<p>or, it can change the configuration files when invoked via</p> 
<pre>$ condor_configure
</pre>
<p>Note that changes in the configuration files do not result in changes while HTCondor is running. To effect changes while HTCondor is running, it is necessary to further use the <i>condor_reconfig</i> or <i>condor_restart</i> command. <i>condor_reconfig</i> is required where the currently executing daemons need to be informed of configuration changes. <i>condor_restart</i> is required where the options --<b>make-personal-condor</b> or --<b>type</b> are used, since these affect which daemons are running.</p>
<p>Running <i>condor_configure</i> or <i>condor_install</i> with no options results in a usage screen being printed. The --<b>help</b> option can be used to display a full help screen.</p>
<p>Within the options given below, the phrase release directories is the list of directories that are released with HTCondor. This list includes: <b>bin</b>, <b>etc</b>, <b>examples</b>, <b>include</b>, <b>lib</b>, <b>libexec</b>, <b>man</b>, <b>sbin</b>, <b>sql</b> and <b>src</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print help screen and exit</dd> 
<dt><b>-usage</b></dt> 
<dd>Print short usage and exit</dd> 
<dt><b>-install[=&lt;path/to/release&gt;]</b></dt> 
<dd>Perform installation, assuming that the current working directory contains the release directory, if the optional <b>=&lt;path/to/release&gt;</b> is not specified. Without further options, the configuration is that of a Personal HTCondor, a complete one-machine pool. If used as an upgrade within an existing installation directory, existing configuration files and local directory are preserved. This is the default behavior of <i>condor_install</i>.</dd> 
<dt><b>-install-dir=&lt;path&gt;</b></dt> 
<dd>Specifies the path where HTCondor should be installed or the path where it already is installed. The default is the current working directory.</dd> 
<dt><b>-prefix=&lt;path&gt;</b></dt> 
<dd>This is an alias for <b>-install-dir</b>.</dd> 
<dt><b>-local-dir=&lt;path&gt;</b></dt> 
<dd>Specifies the location of the local directory, which is the directory that generally contains the local (machine-specific) configuration file as well as the directories where HTCondor daemons write their run-time information (<b>spool</b>, <b>log</b>, <b>execute</b>). This location is indicated by the LOCAL_DIR &lt;href=&quot;../admin-manual/configuration/global.html#LOCAL_DIR&quot;&gt; variable in the configuration file. When installing (that is, if <b>-install</b> is specified), <i>condor_configure</i> will properly create the local directory in the location specified. If none is specified, the default value is given by the evaluation of <b>$(RELEASE_DIR)/local.$(HOSTNAME)</b>. <p>During subsequent invocations of <i>condor_configure</i> (that is, without the -install option), if the -local-dir option is specified, the new directory will be created and the <b>log</b>, <b>spool</b> and <b>execute</b> directories will be moved there from their current location.</p> </dd> 
<dt><b>-make-personal-condor</b></dt> 
<dd>Installs and configures for Personal HTCondor, a fully-functional, one-machine pool.</dd> 
<dt><b>-bosco</b></dt> 
<dd>Installs and configures Bosco, a personal HTCondor that submits jobs to remote batch systems.</dd> 
<dt><b>-type= &lt; submit, execute, manager &gt;</b></dt> 
<dd>One or more of the types may be listed. This determines the roles that a machine may play in a pool. In general, any machine can be a submit and/or execute machine, and there is one central manager per pool. In the case of a Personal HTCondor, the machine fulfills all three of these roles.</dd> 
<dt><b>-central-manager=&lt;hostname&gt;</b></dt> 
<dd>Instructs the current HTCondor installation to use the specified machine as the central manager. This modifies the configuration variable COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt; to point to the given host name. The central manager machine's HTCondor configuration needs to be independently configured to act as a manager using the option <b>-type=manager</b>.</dd> 
<dt><b>-owner=&lt;ownername&gt;</b></dt> 
<dd>Set configuration such that HTCondor daemons will be executed as the given owner. This modifies the ownership on the <b>log</b>, <b>spool</b> and <b>execute</b> directories and sets the CONDOR_IDS &lt;href=&quot;../admin-manual/configuration/global.html#CONDOR_IDS&quot;&gt; value in the configuration file, to ensure that HTCondor daemons start up as the specified effective user. The section on security within the HTCondor manual discusses UIDs in HTCondor. This is only applicable when <i>condor_configure</i> is run by root. If not run as root, the owner is the user running the <i>condor_configure</i> command.</dd> 
<dt><b>-maybe-daemon-owner</b></dt> 
<dd>If <b>-owner</b> is not specified and no appropriate user can be found to run Condor, then this option will allow the daemon user to be selected. This option is rarely needed by users but can be useful for scripts that invoke condor_configure to install Condor.</dd> 
<dt><b>-install-log=&lt;file&gt;</b></dt> 
<dd>Save information about the installation in the specified file. This is normally only needed when condor_configure is called by a higher-level script, not when invoked by a person.</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Always overwrite the contents of the <b>sbin</b> directory in the installation directory. By default, <i>condor_install</i> will not install if it finds an existing <b>sbin</b> directory with HTCondor programs in it. In this case, <i>condor_install</i> will exit with an error message. Specify <b>-overwrite</b> or <b>-backup</b> to tell <i>condor_install</i> what to do. <p>This prevents <i>condor_install</i> from moving an <b>sbin</b> directory out of the way that it should not move. This is particularly useful when trying to install HTCondor in a location used by other things (<b>/usr</b>, <b>/usr/local</b>, etc.) For example: <i>condor_install</i> <b>-prefix=/usr</b> will not move <b>/usr/sbin</b> out of the way unless you specify the <b>-backup</b> option.</p> <p>The <b>-backup</b> behavior is used to prevent <i>condor_install</i> from overwriting running daemons - Unix semantics will keep the existing binaries running, even if they have been moved to a new directory.</p> </dd> 
<dt><b>-backup</b></dt> 
<dd>Always backup the <b>sbin</b> directory in the installation directory. By default, <i>condor_install</i> will not install if it finds an existing <b>sbin</b> directory with HTCondor programs in it. In this case, <i>condor_install</i> with exit with an error message. You must specify <b>-overwrite</b> or <b>-backup</b> to tell <i>condor_install</i> what to do. <p>This prevents <i>condor_install</i> from moving an <b>sbin</b> directory out of the way that it should not move. This is particularly useful if you're trying to install HTCondor in a location used by other things (<b>/usr</b>, <b>/usr/local</b>, etc.) For example: <i>condor_install</i> <b>-prefix=/usr</b> will not move <b>/usr/sbin</b> out of the way unless you specify the <b>-backup</b> option.</p> <p>The <b>-backup</b> behavior is used to prevent <i>condor_install</i> from overwriting running daemons - Unix semantics will keep the existing binaries running, even if they have been moved to a new directory.</p> </dd> 
<dt><b>-ignore-missing-libs</b></dt> 
<dd>Ignore missing shared libraries that are detected by <i>condor_install</i>. By default, <i>condor_install</i> will detect missing shared libraries such as <b>libstdc++.so.5</b> on Linux; it will print messages and exit if missing libraries are detected. The <b>-ignore-missing-libs</b> will cause <i>condor_install</i> to not exit, and to proceed with the installation if missing libraries are detected.</dd> 
<dt><b>-force</b></dt> 
<dd>This is equivalent to enabling both the <b>-overwrite</b> and <b>-ignore-missing-libs</b> command line options.</dd> 
<dt><b>-no-env-scripts</b></dt> 
<dd>By default, <i>condor_configure</i> writes simple sh and csh shell scripts which can be sourced by their respective shells to set the user's <b>PATH</b> and <b>CONDOR_CONFIG</b> environment variables. This option prevents <i>condor_configure</i> from generating these scripts.</dd> 
<dt><b>-env-scripts-dir=&lt;directory&gt;</b></dt> 
<dd>By default, the simple <i>sh</i> and <i>csh</i> shell scripts (see <b>-no-env-scripts</b> for details) are created in the root directory of the HTCondor installation. This option causes <i>condor_configure</i> to generate these scripts in the specified directory.</dd> 
<dt><b>-credd</b></dt> 
<dd>Configure the <i>condor_credd</i> daemon (credential manager daemon).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print information about changes to configuration variables as they occur.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_configure</i> will exit with a status value of 0 (zero) upon success, and it will exit with a nonzero value upon failure.</p> <h2>EXAMPLES</h2>
<p>Install HTCondor on the machine (&lt;machine1@cs.wisc.edu&gt;) to be the pool's central manager. On machine1, within the directory that contains the unzipped HTCondor distribution directories:</p> 
<pre>$ condor_install --type=submit,execute,manager
</pre>
<p>This will allow the machine to submit and execute HTCondor jobs, in addition to being the central manager of the pool.</p>
<p>To change the configuration such that &lt;machine2@cs.wisc.edu&gt; is an execute-only machine (that is, a dedicated computing node) within a pool with central manager on &lt;machine1@cs.wisc.edu&gt;, issue the command on that &lt;machine2@cs.wisc.edu&gt; from within the directory where HTCondor is installed:</p> 
<pre>$ condor_configure --central-manager=machine1@cs.wisc.edu --type=execute
</pre>
<p>To change the location of the LOCAL_DIR &lt;href=&quot;../admin-manual/configuration/global.html#LOCAL_DIR&quot;&gt; directory in the configuration file, do (from the directory where HTCondor is installed):</p> 
<pre>$ condor_configure --local-dir=/path/to/new/local/directory
</pre>
<p>This will move the <b>log</b>,<b>spool</b>,<b>execute</b> directories to <b>/path/to/new/local/directory</b> from the current local directory.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
