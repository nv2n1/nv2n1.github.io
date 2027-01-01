---
title: "gfhost(1)"
name: "gfhost"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfhost/"
description: "gfhost – Gfarm filesystem node management command"
---

<p>gfhost – Gfarm filesystem node management command</p> <h2>SYNOPSIS</h2>
<p>gfhost [-H | -l | -M] [-iLprUv] [-P path] [-a architecture] [-D domain-name] [-j concurrency] [hostname...]</p><p>gfhost -c [-P path] -a architecture -p port-number [-n number-of-CPUs] [-f flags] hostname</p><p>gfhost -m [-P path] [-a architecture] [-p port-number] [-n number-of-CPUs] [-f flags] hostname</p><p>gfhost -d [-P path] hostname...</p><p>gfhost -R [-P path]</p><h2>DESCRIPTION</h2>
<p><b>gfhost</b> displays the information of filesystem nodes. It also registers a new filesystem node, and modifies and deletes the registered information.</p>
<p>The function of <b>gfhost</b> is determined by the option, -c, -m, -d, -H, -l, -M, and -R. These functions are mutually exclusive, and only one option among them can be specified. If none of them is specified, filesystem nodes will be listed, which is the default function of <b>gfhost</b>.</p> <h2>FUNCTIONS</h2>
<p>The Gfarm filesystem manages filesystem nodes at the gfmd metadata server. The -c option registers a new filesystem node. The -m option modifies the registered information. The -d option removes an entry of the filesystem node and related file metadata. The -R option restores the dumped information of filesystem nodes, which is obtained by the -M option. These operations require gfarmadm privilege.</p>
<p>The -H, -l, -M, or no functional option is specified, <b>gfhost</b> displays filesystem node information. The -M lists the registered information of filesystem nodes at the gfmd metadata server. Other options access <b>gfsd</b> filesystem daemon to obtain more information and also to check the accessibility to a filesystem node. The -i, -j, -U and -v options are available.</p>
<p>When hostnames of filesystem nodes are not specified, all registered hosts will be displayed, but you can limit the type of hosts displayed by the -a and/or -D option. By default, hosts are displayed in alphabetical order, but you can change this by the -L, -p, or -r option, although the -L option is effective with -H or -l option.</p>
<p>The following is a list of the functions of the <b>gfhost</b> command. You shouldn't specify more than one function at a time.</p>
<p>&lt;none&gt;</p>
<p>When no function is specified, <b>gfhost</b> accesses to <b>gfsd</b>, and displays the host names which are currently available. They are displayed in alphabetical order, by default.</p>
<p><b>-c</b></p>
<p>Creates a host entry of a filesystem node that is specified by the argument. The -a option is mandatory, which specifies the architecture of the filesystem node. The -p option is mandatory, which specifies the port number of <b>gfsd</b> on the filesystem node. The -n option is optional, which specifies the number of CPUs of the filesystem node. When it is omitted, 1 CPU is assumed. The -f option is optional, which specifies the flag of the file system node. When it is omitted, 0 is assumed.</p>
<p><b>-d</b></p>
<p>Deletes a host entry. All file metadata is also asynchronously updated to delete invalid replica entries for the removed filesystem node, and to create file replicas if required, automatically.</p>
<p><b>-l</b></p>
<p>Displays in a long format, which consists of the CPU load average, authentication method, architecture, the number of CPUs, hostname, port number, flags, and the IP address.</p><p>If the host cannot be accessed due to a machine down or a network problem, etc., x.xx/x.xx/x.xx will be displayed in the CPU load average field. If the host is up, but <b>gfsd</b> on the host cannot be accessed, -.--/-.--/-.-- will be displayed.</p>
<p>In the field of the authentication method, `G' means the GSI authentication and the encryption, `g' means only authentication is performed by GSI and actual communication is unprotected plain data (gsi_auth), `s' means the gfarm sharedsecret authentication, `x' means that the authentication fails, and `-' means that the authentication wasn't actually tried. With the -U option, there is no authentication method field.</p>
<p>In the field of the flags, refer to the -f option.</p>
<p>Hostnames are displayed in alphabetical order, by default.</p> <p><b>-H</b></p>
<p>Displays filesystem nodes with the CPU load average and the authentication method. This function also displays the IP address used to access to <b>gfsd</b> in parentheses just after the hostname.</p><p>For the field of the CPU load average and the authentication method, refer to the -l option.</p>
<p>Hostnames are displayed in alphabetical order, by default.</p> <p><b>-M</b></p>
<p>Dumps the metadata information of the registered filesystem nodes. Hostnames are displayed in alphabetical order, by default.</p>
<p><b>-m</b></p>
<p>Modifies the registered metadata information of the filesystem node. The -a, -p, -n, and/or -f option modify the current value of each option.</p>
<p><b>-R</b></p>
<p>Restores the metadata information read from standard input. The format of the metadata is same as the format that the -M function displays.</p>
<p><b>-?</b></p>
<p>Prints usage.</p> <h2>OPTIONS</h2>
<p><b>-a</b> <i>architecture</i></p>
<p>This option specifies the CPU architecture using a format like sparc-sun-solaris8 or i386-redhat8.0-linux, etc. If this option is used with the -c or -m function, this means the architecture used to add/modify the metadata information. If this option is used with -H, -l, -M function or default function, this limits hosts to the specified architecture.</p>
<p><b>-D</b> <i>domain-name</i></p>
<p>This option is used with the -H, -l, -M function or the default function to limit hosts to the specified domain.</p>
<p><b>-i</b></p>
<p>There is an &quot;address_use&quot; directive in %%SYSCONFDIR%%/gfarm2.conf and $HOME/.gfarm2rc to give priorities of network addresses for gfarm access. This directive works with the <b>gfhost</b> command, but will be ignored, if you specified the -i option with <b>gfhost</b>.</p>
<p><b>-j</b> <i>concurrency</i></p>
<p>This option specifies the concurrency used for access to <b>gfsd</b>. The default value is 10.</p>
<p><b>-L</b></p>
<p>Sorts by load average order. This option is effective only with the -H and -l functions .</p>
<p><b>-n</b> <i>number-of-CPUs</i></p>
<p>This option is used with the -c or -m function, and specifies the number of CPUs of the host.</p>
<p><b>-p</b> <i>port-number</i></p>
<p>This option is used with -c or -m function, and specifies the port number of <b>gfsd</b> on the host.</p>
<p><b>-f</b> <i>flags</i></p>
<p>This option is used with -c or -m function, and specifies the flags of <b>gfsd</b> on the host. Values of flags are constructed by a bitwise-or of the following list.</p><p><b>1</b></p>
<p>readonly</p> <p><b>-P</b> <i>path</i></p>
<p>This option specifies a pathname or a Gfarm URL to identify a metadata server which will be accessed by this command. If not specified, &quot;/&quot; is used as the default value.</p>
<p><b>-r</b></p>
<p>Reverses the order of sort.</p>
<p><b>-u</b></p>
<p>Plain order. This option stops sorting on the -H, -l, -M function or the default function. With the -M function, command argument order (if any), or the order that the metadata server answers is used for display. With the -H, -l function or the default function, the result is displayed in the order that each <b>gfsd</b> answers.</p>
<p><b>-U</b></p>
<p>Suppresses authentication attempts by TCP, and only queries load average by UDP. This option only makes sense if you specified the -H or -l function, or if you didn't specify any function. This option makes the gfhost command run faster. If the -H or -l function is specified, this option makes the authentication method field disappear.</p>
<p><b>-v</b></p>
<p>The -H, -l function and the default function don't produce error reports on <b>gfsd</b> accesses; these error reports will be produced by this option.</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5), <b>gfsd</b>(8)</p>
