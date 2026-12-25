---
title: "winbindd(8)"
name: "winbindd"
section: "8"
letter: "w"
url: "/docs/linux/man/8-winbindd/"
description: "winbindd – Name Service Switch daemon for resolving names from NT servers"
---

<p>winbindd – Name Service Switch daemon for resolving names from NT servers</p> <h2>SYNOPSIS</h2>
<pre><code>winbindd [-D|--daemon] [-i|--interactive] [-F|--foreground]
    [--no-process-group] [-n|--no-caching]
    [-d &lt;debug level&gt;] [--debug-stdout]
    [--configfile=&lt;configuration file&gt;]
    [--option=&lt;name&gt;=&lt;value&gt;]
    [-l|--log-basename &lt;log directory&gt;] [--leak-report]
    [--leak-report-full] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>winbindd is a daemon that provides a number of services to the Name Service Switch capability found in most modern C libraries, to arbitrary applications via PAM and ntlm_auth and to Samba itself.</p>
<p>Even if winbind is not used for nsswitch, it still provides a service to smbd, ntlm_auth and the pam_winbind.so PAM module, by managing connections to domain controllers. In this configuration the <b>idmap config * : range</b> parameter is not required. (This is known as `netlogon proxy only mode'.)</p>
<p>The Name Service Switch allows user and system information to be obtained from different databases services such as NIS or DNS. The exact behaviour can be configured through the /etc/nsswitch.conf file. Users and groups are allocated as they are resolved to a range of user and group ids specified by the administrator of the Samba system.</p>
<p>The service provided by winbindd is called `winbind' and can be used to resolve user and group information from a Windows NT server. The service can also provide authentication services via an associated PAM module.</p>
<p>The pam_winbind module supports the <i>auth</i>, <i>account</i> and <i>password</i> module-types. It should be noted that the <i>account</i> module simply performs a getpwnam() to verify that the system can obtain a uid for the user, as the domain controller has already performed access control. If the libnss_winbind library has been correctly installed, or an alternate source of names configured, this should always succeed.</p>
<p>The following nsswitch databases are implemented by the winbindd service:</p>
<p>hosts</p>
<p>This feature is only available on IRIX. User information traditionally stored in the <a href="/docs/linux/man/5-hosts/">hosts</a>(5) file and used by <a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3) functions. Names are resolved through the WINS server or by broadcast.</p>
<p>passwd</p>
<p>User information traditionally stored in the <a href="/docs/linux/man/5-passwd/">passwd</a>(5) file and used by <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3) functions.</p>
<p>group</p>
<p>Group information traditionally stored in the <a href="/docs/linux/man/5-group/">group</a>(5) file and used by <a href="/docs/linux/man/3-getgrent/">getgrent</a>(3) functions.</p>
<p>For example, the following simple configuration in the /etc/nsswitch.conf file can be used to initially resolve user and group information from /etc/passwd and /etc/group and then from the Windows NT server.</p>
 <pre>passwd:         files winbind
group:          files winbind
## only available on IRIX: use winbind to resolve hosts:
# hosts:        files dns winbind
## All other NSS enabled systems should use libnss_wins.so like this:
hosts:          files dns wins
</pre> <p>The following simple configuration in the /etc/nsswitch.conf file can be used to initially resolve hostnames from /etc/hosts and then from the WINS server.</p>
 <pre>hosts:		files wins</pre> <h2>OPTIONS</h2>
<p>-D|--daemon</p>
<p>If specified, this parameter causes the server to operate as a daemon. That is, it detaches itself and runs in the background on the appropriate port. This switch is assumed if winbindd is executed on the command line of a shell.</p>
<p>-i|--interactive</p>
<p>Tells winbindd to not become a daemon and detach from the current terminal. This option is used by developers when interactive debugging of winbindd is required. winbindd also logs to standard output, as if the -S parameter had been given.</p>
<p>-F|--foreground</p>
<p>If specified, this parameter causes the main winbindd process to not daemonize, i.e. double-fork and disassociate with the terminal. Child processes are still created as normal to service each connection request, but the main process does not exit. This operation mode is suitable for running winbindd under process supervisors such as supervise and svscan from Daniel J. Bernstein's daemontools package, or the AIX process monitor.</p>
<p>--no-process-group</p>
<p>Do not create a new process group for winbindd.</p>
<p>-n|--no-caching</p>
<p>Disable some caching. This means winbindd will often have to wait for a response from the domain controller before it can respond to a client and this thus makes things slower. The results will however be more accurate, since results from the cache might not be up-to-date. This might also temporarily hang winbindd if the DC doesn't respond. This does not disable the samlogon cache, which is required for group membership tracking in trusted environments.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 0.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default server daemons are logging to a log file.</p>
<p>--configfile=CONFIGFILE</p>
<p>The file specified contains the configuration details required by the server. The information in this file includes server-specific information such as what printcap file to use, as well as descriptions of all the services that the server is to provide. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The parent process uses filename log.winbindd, the child process uses filename log.wb-&lt;name&gt;. The log file is never removed by winbindd.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p> <h2>NAME AND ID RESOLUTION</h2>
<p>Users and groups on a Windows NT server are assigned a security id (SID) which is globally unique when the user or group is created. To convert the Windows NT user or group into a unix user or group, a mapping between SIDs and unix user and group ids is required. This is one of the jobs that winbindd performs.</p>
<p>As winbindd users and groups are resolved from a server, user and group ids are allocated from a specified range. This is done on a first come, first served basis, although all existing users and groups will be mapped as soon as a client performs a user or group enumeration command. The allocated unix ids are stored in a database and will be remembered.</p>
<p>WARNING: The SID to unix id database is the only location where the user and group mappings are stored by winbindd. If this store is deleted or corrupted, there is no way for winbindd to determine which user and group ids correspond to Windows NT user and group rids.</p> <h2>CONFIGURATION</h2>
<p>Configuration of the winbindd daemon is done through configuration parameters in the <b>smb.conf</b>(5) file. All parameters should be specified in the [global] section of smb.conf.</p> 
<p>•<b>winbind separator</b></p>

<p>•<b>idmap config * : range</b></p>

<p>•<b>idmap config * : backend</b></p>

<p>•<b>winbind cache time</b></p>

<p>•<b>winbind enum users</b></p>

<p>•<b>winbind enum groups</b></p>

<p>•<b>template homedir</b></p>

<p>•<b>template shell</b></p>

<p>•<b>winbind use default domain</b></p>

<p>•<b>winbind: rpc only</b> Setting this parameter forces winbindd to use RPC instead of LDAP to retrieve information from Domain Controllers.</p> <h2>EXAMPLE SETUP</h2>
<p>To setup winbindd for user and group lookups plus authentication from a domain controller use something like the following setup. This was tested on an early Red Hat Linux box.</p>
<p>In /etc/nsswitch.conf put the following:</p>
 <pre>passwd: files winbind
group:  files winbind</pre> <p>In /etc/pam.d/* replace the <i> auth</i> lines with something like this:</p>
 <pre>auth  required    /lib/security/pam_securetty.so
auth  required	  /lib/security/pam_nologin.so
auth  sufficient  /lib/security/pam_winbind.so
auth  required    /lib/security/pam_unix.so \
                  use_first_pass shadow nullok</pre> 

<p><br/>
<b>Note</b>
</p><p>The PAM module pam_unix has recently replaced the module pam_pwdb. Some Linux systems use the module pam_unix2 in place of pam_unix.</p>
 <p>Note in particular the use of the <i>sufficient </i> keyword and the <i>use_first_pass</i> keyword.</p>
<p>Now replace the account lines with this:</p>
<p>account required /lib/security/pam_winbind.so</p>
<p>The next step is to join the domain. To do that use the net program like this:</p>
<p>net join -S PDC -U Administrator</p>
<p>The username after the <i>-U</i> can be any Domain user that has administrator privileges on the machine. Substitute the name or IP of your PDC for &quot;PDC&quot;.</p>
<p>Next copy libnss_winbind.so to /lib and pam_winbind.so to /lib/security. A symbolic link needs to be made from /lib/libnss_winbind.so to /lib/libnss_winbind.so.2. If you are using an older version of glibc then the target of the link should be /lib/libnss_winbind.so.1.</p>
<p>Finally, setup a <b>smb.conf</b>(5) containing directives like the following:</p>
 <pre>[global]
	winbind separator = +
        winbind cache time = 10
        template shell = /bin/bash
        template homedir = /home/%D/%U
        idmap config * : range = 10000-20000
        workgroup = DOMAIN
        security = domain
        password server = *</pre> <p>Now start winbindd and you should find that your user and group database is expanded to include your NT users and groups, and that you can login to your unix box as a domain user, using the DOMAIN+user syntax for the username. You may wish to use the commands getent passwd and getent group to confirm the correct operation of winbindd.</p> <h2>NOTES</h2>
<p>The following notes are useful when configuring and running winbindd:</p>
<p>PAM is really easy to misconfigure. Make sure you know what you are doing when modifying PAM configuration files. It is possible to set up PAM such that you can no longer log into your system.</p>
<p>If more than one UNIX machine is running winbindd, then in general the user and groups ids allocated by winbindd will not be the same. The user and group ids will only be valid for the local machine, unless a shared <b>idmap config * : backend</b> is configured.</p>
<p>If the Windows NT SID to UNIX user and group id mapping file is damaged or destroyed then the mappings will be lost.</p> <h2>SIGNALS</h2>
<p>The following signals can be used to manipulate the winbindd daemon.</p>
<p>SIGHUP</p>
<p>Reload the <b>smb.conf</b>(5) file and apply any parameter changes to the running version of winbindd. This signal also clears any cached user and group information. The list of other domains trusted by winbindd is also reloaded.</p><p>Instead of sending a SIGHUP signal, a request to reload configuration file may be sent using <b><a href="/docs/linux/man/1-smbcontrol/">smbcontrol</a></b>(1) program.</p> <p>SIGUSR2</p>
<p>The SIGUSR2 signal will cause winbindd to write status information to the winbind log file.</p><p>Log files are stored in the filename specified by the log file parameter.</p> <h2>FILES</h2>
<p>/etc/nsswitch.conf(5)</p>
<p>Name service switch configuration file.</p>
<p>/run/samba/winbindd/pipe</p>
<p>The UNIX pipe over which clients communicate with the winbindd program. For security reasons, the winbind client will only attempt to connect to the winbindd daemon if both the /run/samba/winbindd directory and /run/samba/winbindd/pipe file are owned by root.</p><p><b>winbindd socket directory</b> overrides this default.</p> <p>$STATEDIR/winbindd_privileged/pipe</p>
<p>The UNIX pipe over which 'privileged' clients communicate with the winbindd program. For security reasons, access to some winbindd functions - like those needed by the ntlm_auth utility - is restricted. By default, only users in the 'root' group will get this access, however the administrator may change the group permissions on $STATEDIR/winbindd_privileged to allow programs like 'squid' to use ntlm_auth. Note that the winbind client will only attempt to connect to the winbindd daemon if both the $STATEDIR/winbindd_privileged directory and $STATEDIR/winbindd_privileged/pipe file are owned by root.</p><p><b>state dir</b> controls what $STATEDIR refers to.</p> <p>/lib/libnss_winbind.so.X</p>
<p>Implementation of name service switch library.</p>
<p>$STATEDIR/winbindd_idmap.tdb</p>
<p>Storage for the Windows NT rid to UNIX user/group id mapping. The directory is specified when Samba is initially compiled using the <i>--with-statedir</i> option or <b>state dir</b>. The default directory in this installation is /var/lib/samba.</p>
<p>$LOCKDIR/winbindd_cache.tdb</p>
<p>Storage for cached user and group information.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>nsswitch.conf(5), <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7), <b><a href="/docs/linux/man/1-wbinfo/">wbinfo</a></b>(1), <b>ntlm_auth</b>(8), <b>smb.conf</b>(5), <b><a href="/docs/linux/man/8-pam_winbind/">pam_winbind</a></b>(8)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>wbinfo and winbindd were written by Tim Potter.</p>
<p>The conversion to DocBook for Samba 2.2 was done by Gerald Carter. The conversion to DocBook XML 4.2 for Samba 3.0 was done by Alexander Bokovoy.</p>
