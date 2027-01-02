---
title: "tiger(8)"
name: "tiger"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tiger/"
description: "tiger – UNIX Security Checker"
---

<p>tiger – UNIX Security Checker</p> <h2>SYNOPSIS</h2>
<pre><code>tiger [-vthqGSH] [-B dir] [-l dir|@host] [-w dir] [-b dir] [-e|-E] [-c config] [-A arch] [-O os] [-R release]</code></pre><h2>DESCRIPTION</h2>
<p>Tiger is a package consisting of Bourne Shell scripts, C code and data files which is used for checking for security problems on a UNIX system. It scans system configuration files, file systems, and user configuration files for possible security problems and reports them. The command <b>tigexp</b>(8) can be used to obtain explanations of the problems reported by <b>tiger</b>.</p>
<p>You can configure <b>tiger</b> by adjusting the <b>Tiger_</b> variables in the <i>/etc/tiger/tigerrc</i> configuration file. For each available module (see <b>MODULES</b> below) there is a corresponding variable in the configuration file that determines whether the module is run. All of the variables names start with <b>Tiger_check_</b> and should be set equal to Y to run, or N to skip. Other configuration variables will modify the behaviour of some modules, and should be adjusted based on the operating system.</p>
<p>The <i>/etc/tiger/tiger.ignore</i> configuration file defines a set of messages that will not be presented in the report even if any of the modules generate them. If the file exists, all the entries (line by line) are used as extended regular expressions that are compared against each message (notice that it will introduce some overhead which grows with the size of the file). For more information on this mechanism read the <i>README.ignore</i> document.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The following arguments can be used when calling the program:</dt> 
 
<dt><b>-B </b><i>tigerdir</i></dt> 
<dd>Specify the directory where <b>tiger</b> is installed. If not specified, /usr/lib/tiger is used.</dd> 
<dt><b>-l </b><i>logdir|<i>@logserver</i></i></dt> 
<dd>Specify the name of the directory where <b>tiger</b> will write the security report. This defaults to /var/log/tiger. The filename of the report will be of the form 'security.report.<i>hostname.date.time</i>'. If the directory begins with a <b>@</b>, the name will be interpreted as a tiger logging server. Tiger logging's server is currently a server that listens in port (tcp) 5353 on a remote host. The tiger process will just send the results to that server using a telnet connection.</dd> 
<dt><b>-w </b><i>workdir</i></dt> 
<dd>Specify a directory to use for creating scratch files. This defaults to <i>/var/lib/tiger/work</i>.</dd> 
<dt><b>-b </b><i>bindir</i></dt> 
<dd>Specify the directory which contains (or will contain) the binaries generated from the C modules. If the systems directories contain all the binaries, they will be used directly from there. If not, then if <i>bindir</i> contains the binaries, these will be used. If none are found in either place, then an attempt will be made to compile the C code and install the executables into <i>bindir</i>.</dd> 
<dt><b>-c </b><i>tigerrc</i></dt> 
<dd>Specify an alternate name for the <i>tigerrc</i> control file. The default is '/etc/tiger/tigerrc'.</dd> 
<dt><b>-e</b></dt> 
<dd>This option will cause explanations to be inserted into the security report following each message. This can greatly increase the size of the report, as explanations may appear repeatedly.</dd> 
<dt><b>-E</b></dt> 
<dd>This option indicates that a separate explanation report should be created, with explanations for each type of message only appearing once. The filename of the explanation report will be of the form 'explain.report.<i>hostname.date.time</i>'.</dd> 
<dt><b>-G</b></dt> 
<dd>Generate the signatures (MD5 hashes and file permissions) for system binary files.</dd> 
<dt><b>-H</b></dt> 
<dd>This option will format the report into HTML creating local links to the problem descriptions.</dd> 
<dt><b>-S</b></dt> 
<dd>This option indicates that a surface level check of the configuration files of any diskless clients served by this machine should be checked at the same time. The checks will not be as in depth as they would be if run on the client itself.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress messages to be as quiet as possible, only security messages will be shown.</dd> 
<dt><i>-A arch</i></dt> 
<dd>This option overrides the default value obtained for the current architecture detected by the internal configuration engine to a value defined by the user.</dd> 
<dt><i>-O os</i></dt> 
<dd>This option overrides the default value obtained for the current operating system detected by the internal configuration engine to a value defined by the user.</dd> 
<dt><i>-R release</i></dt> 
<dd>This option overrides the default value obtained for the current operating system release detected by the internal configuration engine to a value defined by the user.</dd>
</dl>
<p>Notice that changing the real values for the operating system and architecture <b>Tiger</b> is running in might result in scripts being run which are not appropriate to it, and, as a consequence, unexpected (and potentially dangerous) errors might be generated. When executed <b>Tiger</b> will show which operating system, release and architecture thinks it is running in.</p> <h2>MODULES</h2>
<p><b>Tiger</b> is composed of a series of modules. Each of these modules check specific security issues related to UNIX systems. The framework provided by <b>Tiger</b> allows the provision of both generic modules and those specific for the operating system the software runs in. Modules can be executed stand alone, from cron or through the <b>tiger</b> program (which will execute all those available).</p>
<p>If you want to write additional modules for your system read the <i>README.writemodules</i> document.</p>
<p><b>Tiger</b> currently provides the following modules:</p>
<dl> 
<dt><b>check_accounts</b></dt> 
<dd>Checks the accounts provided in the system, looking for disabled accounts with cron, rhosts, .forward, and valid shells.</dd> 
<dt><b>check_aliases</b></dt> 
<dd>Performs a check for mail aliases and improper configuration.</dd> 
<dt><b>check_anonftp</b></dt> 
<dd>Determines if the anonymous FTP service is properly configured.</dd> 
<dt><b>check_cron</b></dt> 
<dd>Validates the cron entries in the system.</dd> 
<dt><b>check_embedded</b></dt> 
<dd>Determines if embedded pathnames are configured properly.</dd> 
<dt><b>check_exports</b></dt> 
<dd>Analyses configuration files for NFS exported filesystems to see if access is properly restricted.</dd> 
<dt><b>check_group</b></dt> 
<dd>Checks the UNIX groups available in the system, looking for conflicts and improper entries.</dd> 
<dt><b>check_inetd</b></dt> 
<dd>Checks the inetd configuration file: compares against services definition, valid directory paths, non-existent binaries and active services.</dd> 
<dt><b>check_known</b></dt> 
<dd>Looks for known intrusion signs including backdoors and mail spools.</dd> 
<dt><b>check_netrc</b></dt> 
<dd>Checks if users's netrc files are insecurely configured.</dd> 
<dt><b>check_nisplus</b></dt> 
<dd>Looks for wrong configuration in the NIS+ entries.</dd> 
<dt><b>check_passwd</b></dt> 
<dd>Checks the UNIX users available in the system, looking for conflicts and improper entries.</dd> 
<dt><b>check_path</b></dt> 
<dd>Validates the binaries in user's PATHs as well as PATH definitions used by scripts in order to determine insecure definitions.</dd> 
<dt><b>check_perms</b></dt> 
<dd>Check filepermissions and inconsistencies.</dd> 
<dt><b>check_printcap</b></dt> 
<dd>Analyses the configuration for the printer control file.</dd> 
<dt><b>check_rhosts</b></dt> 
<dd>Checks rhosts files in order to see if user's configuration leaves the system open to attack.</dd> 
<dt><b>check_sendmail</b></dt> 
<dd>Checks sendmail configuration files. <b>check_signatures</b> Compares binary files signatures against those stored in the local database (provided with the program).</dd> 
<dt><b>check_system</b></dt> 
<dd>This module calls the operating system's specific modules available at <b>/usr/lib/tiger/systems/</b>.</dd> 
<dt><b>check_apache</b></dt> 
<dd>Checks the <b>Apache</b> configuration file and reports on generic issues which might introduce exposures or vulnerabilities in the system.</dd> 
<dt><b>check_devices</b></dt> 
<dd>Checks for devices's permissions, warning about devices that have world permissions.</dd> 
<dt><b>check_exrc</b></dt> 
<dd>Analyses .exrc files that are not in user's home directories. The <b>vi</b> command will look for the existence of such a file in the current directory, and so may inadvertently perform commands that can compromise your system's security when starting <b>vi</b> or <b>ex</b>.</dd> 
<dt><b>check_finddeleted</b></dt> 
<dd>Checks if deleted files are being used by any process in the current system. This might be an indication of intrusion (a user executing processes and then deleting its files) or of unpatched servers (which, if not restarted use old library files and are still vulnerable).</dd> 
<dt><b>check_ftpusers</b></dt> 
<dd>Analyses the system's /etc/ftpusers and determines if the administrative users are in that file.</dd> 
<dt><b>check_issue</b></dt> 
<dd>Checks the /etc/issue and /etc/issue.net file to determine if they contain the appropriate content (this is defined in the ISSUEFILE and ISSUENETFILE).</dd> 
<dt><b>check_logfiles</b></dt> 
<dd>Checks for the existence of log files (wtmp, btmp, lastlog and utmp). It will also check for proper umask settings.</dd> 
<dt><b>check_bootloader</b></dt> 
<dd>Analyses configuration files for different bootloaders including lilo and grub (Linux-specific).</dd> 
<dt><b>check_listeningprocs</b></dt> 
<dd>Checks for processes listening on TCP/IP sockets (servers) in the system as well as users running them. Will warn if the user running a server is not an authorised one or if the server is listening on all available interfaces.</dd> 
<dt><b>check_passwdformat</b></dt> 
<dd>Checks the format of the /etc/passwd file in order to determine inconsistencies which indicate an intrusion or misconfiguration.</dd> 
<dt><b>check_patches</b></dt> 
<dd>Checks if patches are available for the system (i.e. new packages). It will use autorpm or apt-get to check this (so this tools need to be properly configured). This check is specific to Linux (RedHat or Debian).</dd> 
<dt><b>check_root</b></dt> 
<dd>Checks if remote root login is allowed to the local system.</dd> 
<dt><b>check_rootdir</b></dt> 
<dd>Checks the permissions for the root directory.</dd> 
<dt><b>check_rootkit</b></dt> 
<dd>Tries to find systems which have been rootkited, it does so by looking for trojaned <b>ls</b> and <b>find</b> commands. It also includes a wrapper to run the <b>chkrootkit</b> program and format the results in Tiger's message format.</dd> 
<dt><b>check_single</b></dt> 
<dd>Checks if the system is properly configured to disallow single-user access. This check is specific to Linux.</dd> 
<dt><b>check_release</b></dt> 
<dd>Analyses the version of the operating system and determines if it is too out of date. This check is specific to Linux (RedHat or Debian).</dd> 
<dt><b>check_runprocs</b></dt> 
<dd>This module will check if the processes configured in <i>tigerrc</i> are running currently in the system. If any of the processes is not running, <b>Tiger</b> will warn the administrator (this acts as a lightweight software watchdog)</dd> 
<dt><b>check_services</b></dt> 
<dd>Check which services are configured in the system (usually in /etc/services) versus the ones that should be configured (in the provided services file)</dd> 
<dt><b>check_tcpd</b></dt> 
<dd>Tests for the existence of tcp-wrappers and changes in their configuration it also determines which services are running wrapped in tcp-wrappers.</dd> 
<dt><b>check_umask</b></dt> 
<dd>Check for umask setting in configuration files.</dd> 
<dt><b>check_xinetd</b></dt> 
<dd>Checks which xinetd services are enabled or disabled.</dd> 
<dt><b>crack_run</b></dt> 
<dd>Runs a local installation of the <b>Crack</b> program which can be used to determine if local user passwords are easy (or not) to guess.</dd> 
<dt><b>tripwire_run</b> <b>aide_run</b> <b>integrit_run</b></dt> 
<dd>Wrappers for a number of integrity checkers, these programs enhance the support of <b>Tiger</b> for MD5 and SHA-1 binary signatures and file system permission checks (implemented with the the <b>check_perms</b> and <b>check_signatures</b> scripts). You should consider installing any of these three programs (<b>Tripwire</b>, <b>Aide</b> or <b>Integrit</b>) and use read-only locations (such as CD-ROM) to store the hashes of the system.</dd> 
<dt><b>deb_checkmd5sums</b></dt> 
<dd>Compares the MD5 sums of binary files against those provided after installation. Changes in these files might be an indication of a compromised system (Debian-specific).</dd> 
<dt><b>deb_nopackfiles</b></dt> 
<dd>Looks for files installed in the system's directories that are not provided by any installed Debian packages (Debian-specific).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tiger/tigerrc</i></dt> 
<dd>Configuration file for the <b>Tiger</b> tool.</dd> 
<dt><i>/etc/tiger/cronrc</i></dt> 
<dd>Configuration file for the <b>Tigercron</b> tool.</dd> 
<dt><i>/var/log/tiger</i></dt> 
<dd>Location of the log messages generated by <b>Tiger</b> when run through <b>cron</b>.</dd> 
<dt><i>/var/lib/tiger/work</i></dt> 
<dd>Working directory used by <b>Tiger</b> scripts to create temporary files.</dd> 
<dt><i>/etc/tiger/tiger.ignore</i></dt> 
<dd>Configuration file that defines which messages generated by modules will be ignored by <b>Tiger</b> and will not be presented in the final report.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tigexp</b>(8)</p>
<p>There are also a number of <i>README</i> files that describe in detail the behaviour of <b>Tiger</b> and how it can be used to setup a host-based intrusion detection system. These can be found in the top directory of the sources or in <b>/usr/lib/tiger</b> once it is installed (in Debian the location of the full documentation set is <b>/usr/share/doc/tiger/</b>)</p> <h2>BUGS</h2>
<p>There are a lot more things to check.</p>
<p>Some places in the package are not shell meta-character or white-space safe.</p>
<p>You can report or read known bugs at the <i>http://savannah.nongnu.org/projects/tiger</i> webpage.</p>
<p>For Debian-specific (known) bugs read the <i>/usr/share/doc/tiger/README.Debian</i> document or the <i>http://bugs.debian.org/tiger</i> webpage.</p> <h2>AUTHOR</h2>
<p><b>Tiger</b> was originally developed by a team of the Texas A&amp;M University Supercomputer Center, as of September 1993, the development done via the Network Group, Computing &amp; Information Services.</p>
<p>This software was written originally by Douglas Lee Schales, Dave K. Hess, Khalid Warraich, and Dave R. Safford (circa 1993).</p>
<p>A <b>lot</b> of changes were introduced by the ARSC team (a.k.a. the TARA team) Liam Forbes &lt;lforbes at arsc.edu&gt;, Nathan Bills &lt;bills AT arsc.edu&gt; and Mike Kienenberger &lt;mkienenb at arsc.edu&gt;, including support for quite a number of operating systems.</p>
<p>Current upstream maintenance of <b>Tiger</b> is being done by Javier Fernandez-Sanguino Peña and coordinated at <i>http://savannah.nongnu.org/projects/tiger</i>.</p>
<p>The adaptation for the GNU/Linux operating system was made by Robert L. Ziegler &lt;rlz at mediaone.net&gt;</p>
<p>The modifications for the Debian GNU/Linux operating system have been made by Javier Fernandez-Sanguino Peña &lt;jfs at computer.org&gt;, including a number of checks for the GNU/Linux operating systems (<b>check_listeningprocs</b>) and some specific for Debian (<b>deb_checkadvisories</b>, <b>deb_checkmd5sums</b> and <b>deb_nopackfiles</b>).</p>
