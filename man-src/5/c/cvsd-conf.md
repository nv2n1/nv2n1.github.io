---
title: "cvsd.conf(5)"
name: "cvsd-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cvsd-conf/"
description: "cvsd.conf – configuration file for cvsd."
---

<p>cvsd.conf – configuration file for cvsd.</p> <h2>DESCRIPTION</h2>
<p>The file <i>cvsd.conf</i> contains the configuration information for running ‘cvsd’ (see <b>cvsd</b>(8) ). The file contains options, one on each line, specifying the workings of cvsd.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>RootJail</b> <i>path</i></dt> 
<dd>This specifies the location of the chroot jail cvs should be run in. This directory should be initialized with the cvsd-buildroot script so it contains all the proper directories and binaries. If this option is not present in the configuration file or a value of ‘none’ (without quotes) is specified cvsd will run in the normal file system root.  </dd> 
<dt><b>Uid</b> <i>uid</i></dt> 
<dd>This specifies which user id cvs should be run as. This can be a numerical id or a symbolic value. If no uid is specified cvsd will run under the uid it is started with.  </dd> 
<dt><b>Gid</b> <i>gid</i></dt> 
<dd>This specifies which group id cvs should be run as. This can be a numerical id or a symbolic value. If no gid is specified cvsd will run under the gid it is started with.  </dd> 
<dt><b>CvsCommand</b> <i>path</i></dt> 
<dd>This should be set to the location where the cvs command is located. Note that if you set up a RootJail this is relative to that directory, but should still start with a ‘/’. If you do not define this a default of ‘/bin/cvs’ will be used if a chroot jail has been configured and otherwise it will be set ‘/usr/bin/cvs’.  </dd> 
<dt><b>CvsArgs</b> <i>arg</i>...</dt> 
<dd>Additional arguments to be passed to the cvs command, in addition to the default ones. You can pass the -R option to put cvs in read-only mode. Note that not all options can be used in pserver mode and error messages are not always very friendly.  </dd> 
<dt><b>Nice</b> <i>num</i></dt> 
<dd>This specifies the nice value (on most systems ranging from -20 to 20) where the smaller the number (more negative) the higher the priority. If no value is specified the nice level of the program will not be altered.  </dd> 
<dt><b>Umask</b> <i>mask</i></dt> 
<dd>This specifies a umask used by the cvs pserver when creating files. Specify as an octal value. If no value is specified the default umask of 027 will be used.  </dd> 
<dt><b>Limit</b> <i>resource</i> <i>value</i></dt> 
<dd>Limits use of a certain resource to the cvs process. Note that resource limits will be set on the executed cvs command and not for the daemon. Resource may be one of:</dd>
</dl> <dl> 
<dt><b>coredumpsize</b></dt> 
<dd>maixmum filesize of a coredump</dd> 
<dt><b>cputime</b></dt> 
<dd>maximum amount of seconds cputime consumed</dd> 
<dt><b>datasize</b></dt> 
<dd>maximum size of program's data segment</dd> 
<dt><b>filesize</b></dt> 
<dd>maximum size of files created</dd> 
<dt><b>memorylocked</b></dt> 
<dd>maximum amount of locked memory</dd> 
<dt><b>openfiles</b></dt> 
<dd>maximum number of open files (file descriptors)</dd> 
<dt><b>maxproc</b></dt> 
<dd>maximam number of processes (per user? max. children?)</dd> 
<dt><b>memoryuse</b></dt> 
<dd>maximum size of resident memory</dd> 
<dt><b>stacksize</b></dt> 
<dd>maximum stack size</dd> 
<dt><b>virtmem</b></dt> 
<dd>maximum amount of virtual memory allocated</dd> 
<dt><b>pthreads</b></dt> 
<dd>number of threads that the process may create</dd>
</dl>
<p>Note that not all systems may support all resources specified here. If no limits are defined no extra limits will be enforced. If the system already specified limits for processes it may not be possible to broaden the limits. <br/> A value (resource limit) that is a size can be specified with a suffix of ‘b’ (bytes), ‘k’ (1024 bytes) or ‘m’ (1024*1024 bytes), where ‘k’ is default. <br/> Plain number values can also have the ‘k’ and ‘m’ suffixes, but the default is just the plain number. <br/> Time values can be formatted as ‘mm:ss’ or have a ‘m’ or ‘s’ suffix where ‘s’ is default.</p> 
<dl> 
<dt><b>PidFile</b> <i>file</i></dt> 
<dd>This specifies the location the process id of the daemon is written. If no PidFile is specified the pid will not be written. /var/run/cvsd.pid is a good location for a pidfile.  </dd> 
<dt><b>Listen</b> <i>address</i> <i>port</i></dt> 
<dd>This options specifies which addresses and ports cvsd should listen on for connections. The address value can be ‘*’ (for binding all addresses) or a symbolic (host name), dotted quad or ipv6 address. The port value can be a numeric port number or a well known service (‘cvspserver’). This option can be supplied multiple times. The address and port fields can be combined in the usual ways by separating them with a ‘:’ or a ‘.’, optionally surrounding the address part by square brackets (‘[’ and ‘]’). <br/> Some examples: <br/> <b> # listen on all interfaces and all protocols on port 2401</b> <br/> <b> Listen * 2401</b> <br/> <b> # listen on IPv6 port 100</b> <br/> <b> Listen :: 100</b> <br/> <b> # listen on localhost</b> <br/> <b> Listen localhost cvspserver</b> <br/> <b> # listen on an ipv6 address</b> <br/> <b> Listen [fe80::2a0:d2ff:fea5:e9f5]:2401</b>  </dd> 
<dt><b>MaxConnections</b> <i>num</i></dt> 
<dd>This specifies the maximum number of connections that can be handled simultaneously. When the value 0 (the default) is supplied no limit is used.  </dd> 
<dt><b>Log</b> <i>scheme/file</i> <i>logvelel</i></dt> 
<dd>This option specifies the way logging is done. As first argument either none, syslog or a file name beginning with a ‘/’ may be specified. The second argument is optional and specifies the loglevel. The loglevel may be one of: crit, error, warning, notice, info (default) or debug. All messages with the specified loglevel and higher are logged. This option can be supplied multiple times. If this option is omitted syslog info is assumed.  </dd> 
<dt><b>Repos</b> <i>path</i></dt> 
<dd>This option specifies which repositories can be used. The value is passed as a --allow-root=path parameter to cvs. The path should be relative to the specified RootJail and should start with a ‘/’. This option can be supplied multiple times, but should be specified at least once.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/cvsd/cvsd.conf - default location for the configuration file <br/> /var/run/cvsd.pid (or other location) - the file where the process id is saved</p> <h2>SEE ALSO</h2>
<p><b>cvsd</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>
