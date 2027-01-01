---

title: "nikto(1)"
name: "nikto"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nikto/"
description: "nikto – Scan web server for known vulnerabilities"
---

<p>nikto – Scan web server for known vulnerabilities</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/local/bin/nikto [options...]</code></pre><h2>DESCRIPTION</h2>
<p>Examine a web server to find potential problems and security vulnerabilities, including:</p>

<p>•Server and software misconfigurations</p>

<p>•Default files and programs</p>

<p>•Insecure files and programs</p>

<p>•Outdated servers and programs</p>
<p>Nikto is built on LibWhisker (by RFP) and can run on any platform which has a Perl environment. It supports SSL, proxies, host authentication, IDS evasion and more. It can be updated automatically from the command-line, and supports the optional submission of updated version data back to the maintainers.</p> <h2>OPTIONS</h2>
<p>Below are all of the Nikto command line options and explanations. A brief version of this text is available by running Nikto with the -h (-help) option.</p>
<p><b>-Cgidirs</b></p>
<p>Scan these CGI directories. Special words &quot;none&quot; or &quot;all&quot; may be used to scan all CGI directories or none, (respectively). A literal value for a CGI directory such as &quot;/cgi-test/&quot; may be specified (must include trailing slash). If this is option is not specified, all CGI directories listed in config.txt will be tested.</p>
<p><b>-config</b></p>
<p>Specify an alternative config file to use instead of the config.txt located in the install directory.</p>
<p><b>-dbcheck</b></p>
<p>Check the scan databases for syntax errors.</p>
<p><b>-Display</b></p>
<p>Control the output that Nikto shows. See Chapter 5 for detailed information on these options. Use the reference number or letter to specify the type, multiple may be used:</p><p>1 - Show redirects</p>
<p>2 - Show cookies received</p>
<p>3 - Show all 200/OK responses</p>
<p>4 - Show URLs which require authentication</p>
<p>D - Debug Output</p>
<p>V - Verbose Output</p> <p><b>-evasion</b></p>
<p>Specify the LibWhisker IDS evasion technique to use (see the LibWhisker docs for detailed information on these). Use the reference number to specify the type, multiple may be used:</p><p>1 - Random URI encoding (non-UTF8)</p>
<p>2 - Directory self-reference (/./)</p>
<p>3 - Premature URL ending</p>
<p>4 - Prepend long random string</p>
<p>5 - Fake parameter</p>
<p>6 - TAB as request spacer</p>
<p>7 - Change the case of the URL</p>
<p>8 - Use Windows directory separator (\)</p> <p><b>-findonly</b></p>
<p>Only discover the HTTP(S) ports, do not perform a security scan. This will attempt to connect with HTTP or HTTPS, and report the Server header.</p>
<p><b>-Format</b></p>
<p>Save the output file specified with -o (-output) option in this format. If not specified, the default will be taken from the file extension specified in the -output option. Valid formats are:</p><p>csv - a comma-seperated list</p>
<p>htm - an HTML report</p>
<p>txt - a text report</p>
<p>xml - an XML report</p> <p><b>-host</b></p>
<p>Host(s) to target. Can be an IP address, hostname or text file of hosts. A single dash (-) maybe used for stdout. Can also parse nmap -oG style output</p>
<p><b>-Help</b></p>
<p>Display extended help information.</p>
<p><b>-id</b></p>
<p>ID and password to use for host Basic host authentication. Format is &quot;id:password&quot;.</p>
<p><b>-list-plugins</b></p>
<p>Will list all plugins that Nikto can run against targets and then will exit without performing a scan. These can be tuned for a session using the -plugins option.</p><p>The output format is:</p>
<p>Plugin <i>name</i></p>
<p> <i>full name</i> - <i>description</i></p>
<p> Written by <i>author</i>, Copyright (C) <i>copyright</i></p> <p><b>-mutate</b></p>
<p>Specify mutation technique. A mutation will cause Nikto to combine tests or attempt to guess values. These techniques may cause a tremendous amount of tests to be launched against the target. Use the reference number to specify the type, multiple may be used:</p><p>1 - Test all files with all root directories</p>
<p>2 - Guess for password file names</p>
<p>3 - Enumerate user names via Apache (/~user type requests)</p>
<p>4 - Enumerate user names via cgiwrap (/cgi-bin/cgiwrap/~user type requests)</p>
<p>5 - Attempt to brute force sub-domain names, assume that the host name is the parent domain</p>
<p>6 - Attempt to guess directory names from the supplied dictionary file</p> <p><b>-mutate-options</b></p>
<p>Provide extra information for mutates, e.g. a dictionary file</p>
<p><b>-nolookup</b></p>
<p>Do not perform name lookups on IP addresses.</p>
<p><b>-nossl</b></p>
<p>Do not use SSL to connect to the server.</p>
<p><b>-no404</b></p>
<p>Disable 404 (file not found) checking. This will reduce the total number of requests made to the webserver and may be preferable when checking a server over a slow link, or an embedded device. This will generally lead to more false positives being discovered.</p>
<p><b>-output</b></p>
<p>Write output to the file specified. The format used will be taken from the file extension. This can be over-riden by using the -Format option (e.g. to write text files with a different extenstion. Existing files will have new information appended.</p>
<p><b>-plugins</b></p>
<p>Select which plugins will be run on the specified targets. A comma separated list should be provided which lists the names of the plugins. The names can be found by using -list-plugins.</p><p>There are two special entries: ALL, which specifies all plugins shall be run and NONE, which specifies no plugins shall be run. The default is ALL</p> <p><b>-port</b></p>
<p>TCP port(s) to target. To test more than one port on the same host, specify the list of ports in the -p (-port) option. Ports can be specified as a range (i.e., 80-90), or as a comma-delimited list, (i.e., 80,88,90). If not specified, port 80 is used.</p>
<p><b>-Pause</b></p>
<p>Seconds to delay between each test.</p>
<p><b>-root</b></p>
<p>Prepend the value specified to the beginning of every request. This is useful to test applications or web servers which have all of their files under a certain directory.</p>
<p><b>-ssl</b></p>
<p>Only test SSL on the ports specified. Using this option will dramatically speed up requests to HTTPS ports, since otherwise the HTTP request will have to timeout first.</p>
<p><b>-Single</b></p>
<p>Perform a single request to a target server. Nikto will prompt for all options which can be specified, and then report the detailed output. See Chapter 5 for detailed information.</p>
<p><b>-timeout</b></p>
<p>Seconds to wait before timing out a request. Default timeout is 10 seconds.</p>
<p><b>-Tuning</b></p>
<p>Tuning options will control the test that Nikto will use against a target. By default, if any options are specified, only those tests will be performed. If the &quot;x&quot; option is used, it will reverse the logic and exclude only those tests. Use the reference number or letter to specify the type, multiple may be used:</p><p>0 - File Upload</p>
<p>1 - Interesting File / Seen in logs</p>
<p>2 - Misconfiguration / Default File</p>
<p>3 - Information Disclosure</p>
<p>4 - Injection (XSS/Script/HTML)</p>
<p>5 - Remote File Retrieval - Inside Web Root</p>
<p>6 - Denial of Service</p>
<p>7 - Remote File Retrieval - Server Wide</p>
<p>8 - Command Execution / Remote Shell</p>
<p>9 - SQL Injection</p>
<p>a - Authentication Bypass</p>
<p>b - Software Identification</p>
<p>c - Remote Source Inclusion</p>
<p>x - Reverse Tuning Options (i.e., include all except specified)</p>
<p>The given string will be parsed from left to right, any x characters will apply to all characters to the right of the character.</p> <p><b>-useproxy</b></p>
<p>Use the HTTP proxy defined in the configuration file.</p>
<p><b>-update</b></p>
<p>Update the plugins and databases directly from cirt.net.</p>
<p><b>-Version</b></p>
<p>Display the Nikto software, plugin and database versions.</p>
<p><b>-vhost</b></p>
<p>Specify the Host header to be sent to the target.</p> <h2>FILES</h2>
<p><i>nikto.conf</i></p>
<p>The Nikto configuration file. This sets Nikto´s global options. Several nikto.conf files may exist and are parsed in the below order. As each configuration file is loaded is supersedes any previously set configuration:</p>
<p>•System wide (e.g. /etc/nikto.conf)</p>

<p>•Home directory (e.g. $HOME/nikto.conf)</p>

<p>•Current directory (e.g. ./nikto.conf)</p> <p><i>${NIKTO_DIR}/plugins/db*</i></p>
<p>db files are the databases that nikto uses to check for vulnerabilities and issues within the web server.</p>
<p><i>${NIKTO_DIR}/plugins/*.plugin</i></p>
<p>All nikto´s plugins exist here. Nikto itself is just a wrapper script to manage CLI and pass through to the plugins.</p>
<p><i>${NIKTO_DIR}/templates</i></p>
<p>Contains the templates for nikto´s output formats.</p> <h2>BUGS</h2>
<p>The current features are not supported:</p>

<p>•SOCKS Proxies</p> <h2>AUTHORS</h2>
<p>Nikto was originally written and maintained by Sullo, CIRT, Inc. It is currently maintained by David Lodge. See the main documentation for other contributors.</p>
<p>All code is (C) CIRT, Inc., except LibWhisker which is (C) rfp.labs (wiretrip.net). Other portions of code may be (C) as specified.</p> <h2>SEE ALSO</h2>
<p><i>Nikto Homepage</i>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Nikto Homepage</dd>
</dl>
<p>http://www.cirt.net/</p>
