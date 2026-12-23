---

title: "testparm(1)"
name: "testparm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testparm/"
description: "testparm – check an smb.conf configuration file for internal correctness"
---

<p>testparm – check an smb.conf configuration file for internal correctness</p> <h2>SYNOPSIS</h2>
<pre><code>testparm [-s|--suppress-prompt] [-v|--verbose] [-?|--help]
    [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout]
    {config filename} [hostname hostIP]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>testparm is a very simple test program to check an <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) configuration file for internal correctness. If this program reports no problems, you can use the configuration file with confidence that smbd will successfully load the configuration file.</p>
<p>Note that this is <i>NOT</i> a guarantee that the services specified in the configuration file will be available or will operate as expected.</p>
<p>If the optional host name and host IP address are specified on the command line, this test program will run through the service entries reporting whether the specified host has access to each service.</p>
<p>If testparm finds an error in the smb.conf file it returns an exit code of 1 to the calling program, else it returns an exit code of 0. This allows shell scripts to test the output from testparm.</p> <h2>OPTIONS</h2>
<p>-s|--suppress-prompt</p>
<p>Without this option, testparm will prompt for a carriage return after printing the service names and before dumping the service definitions.</p>
<p>-v|--verbose</p>
<p>If this option is specified, testparm will also output all options that were not used in <b>smb.conf</b>(5) and are thus set to their defaults.</p>
<p>--parameter-name parametername</p>
<p>Dumps the named parameter. If no section-name is set the view is limited by default to the global section. It is also possible to dump a parametrical option. Therefore the option has to be separated by a colon from the parametername.</p>
<p>--section-name sectionname</p>
<p>Dumps the named section.</p>
<p>--show-all-parameters</p>
<p>Show the parameters, type, possible values.</p>
<p>-l|--skip-logic-checks</p>
<p>Skip the global checks.</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p>
<p>configfilename</p>
<p>This is the name of the configuration file to check. If this parameter is not present then the default <b>smb.conf</b>(5) file will be checked.</p>
<p>hostname</p>
<p>If this parameter and the following are specified, then testparm will examine the <i>hosts allow</i> and <i>hosts deny</i> parameters in the <b>smb.conf</b>(5) file to determine if the hostname with this IP address would be allowed access to the smbd server. If this parameter is supplied, the hostIP parameter must also be supplied.</p>
<p>hostIP</p>
<p>This is the IP address of the host specified in the previous parameter. This address must be supplied if the hostname parameter is supplied.</p> <h2>FILES</h2>
<p><b>smb.conf</b>(5)</p>
<p>This is usually the name of the configuration file used by <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8).</p> <h2>DIAGNOSTICS</h2>
<p>The program will issue a message saying whether the configuration file loaded OK or not. This message may be preceded by errors and warnings if the file did not load. If the file was loaded OK, the program then dumps all known service details to stdout.</p>
<p>For certain use cases, SMB protocol requires use of cryptographic algorithms which are known to be weak and already broken. DES and ARCFOUR (RC4) ciphers and the SHA1 and MD5 hash algorithms are considered weak but they are required for backward compatibility. The testparm utility shows whether the Samba tools will fall back to these weak crypto algorithms if it is not possible to use strong cryptography by default. In FIPS mode weak crypto cannot be enabled.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b>smb.conf</b>(5), <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
