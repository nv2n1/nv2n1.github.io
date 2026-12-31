---
title: "voms(8)"
name: "voms"
section: "8"
letter: "v"
url: "/docs/linux/man/8-voms/"
description: "voms – VOMS server"
---

<p>voms – VOMS server</p> <h2>SYNOPSIS</h2>
<pre><code>voms [-foreground] [-port port] [-backlog pnum] [-logfile file] [-globusid id] [-globuspwd file] [-passfile file] [-x509_cert_dir path] [-x509_cert_file file] [-x509_user_cert file] [-x509_user_key file] [-x509_user_proxy file] [-dbname name] [-username name] [-vo name] [-timeout limit] [-test] [-conf file] [-uri uri] [-version] [-code c] [-loglevel lev] [-logtype type] [-logformat str] [-logdateformat str] [-debug] [-sqlloc path] [-compat] [-socktimeout num] [-logmax num] [-newformat] [-skipcacheck] [-help] [-usage] [-globus version] [-contactstring contact] [-mysql-port port] [-mysql-socket socket] [-shortfqans] [-syslog] [-base64] [-nologfile]</code></pre><h2>DESCRIPTION</h2>
<p>VOMS - Virtual Organization Membership Service.</p>
<p>For the initial setup of the server, run the voms_install_db script as root.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix. Their meaning is the following.</p>
<p><b>-help</b></p>
<p><b>-usage</b></p>
<p>These options print a list of options that the server accepts. They are synonyms.</p>
<p><b>-foreground</b></p>
<p>Runs part of the server in foreground. Easier debugging.</p>
<p><b>-port</b> <i>port</i></p>
<p>Listens on port <i>port</i>. The default is 754.</p>
<p><b>-backlog</b> <i>num</i></p>
<p>Sets the maximum backlof for the connections. The default is 50.</p>
<p><b>-logfile</b> <i>file</i></p>
<p>Selects the file for logging. The default is /ver/log/voms.</p>
<p><b>-globusid</b> <i>id</i></p>
<p><b>-globuspwd</b> <i>file</i></p>
<p>These options are supported for backwards compatibility only. They have no effect, and indeed do not get listed by the -help option.</p>
<p><b>-passfile</b> <i>file</i></p>
<p>Reads the password to access the DB from <i>file</i>. The default is to read it from the console during server's startup.</p>
<p><b>-x509_cert_dir</b> <i>path</i></p>
<p><b>-x509_cert_file</b> <i>file</i></p>
<p><b>-x509_user_cert</b> <i>file</i></p>
<p><b>-x509_user_key</b> <i>file</i></p>
<p><b>-x509_user_proxy</b> <i>file</i></p>
<p>These options set the respective variables.</p>
<p><b>-dbname</b> <i>name</i></p>
<p>Sets the name of the DB. Default <i>voms</i>.</p>
<p><b>-username</b> <i>name</i></p>
<p>Sets the name of the user for the DB login. The default is <i>voms</i>.</p>
<p><b>-vo</b> <i>name</i></p>
<p>Sets the name of the VO that owns this server. The default is <i>unspecified</i>.</p>
<p><b>-timeout</b> <i>limit</i></p>
<p>Sets the length of time that the information is valid, measured in secods. The default is 86400 seconds (24 hours).</p>
<p><b>-test</b></p>
<p>Prints information about the server startup and then exits.</p>
<p><b>-conf</b> <i>file</i></p>
<p>Reads option from the file <i>file</i>. The options must be present one per line in the format <b>-option[=value]</b> where the value part must obviously be present only if it is required.</p>
<p><b>-uri</b> <i>uri</i></p>
<p>Defines the uri of the server that will be included in the generated pseudo certificate. The default value is hostname:port</p>
<p><b>-version</b></p>
<p>Prints information about the server and then exits.</p>
<p><b>-code</b> <i>c</i></p>
<p><b>-globus</b> <i>version</i></p>
<p>These options are obsolete and only present for backwards compatibility with old installations. Currently, their values are ignored. Do not specify them in new installations.</p>
<p><b>-logtype</b> <i>type</i></p>
<p>Sets the type of messages that will be loggged. Acceptable values are:</p>

<p>•1 - STARTUP, print startup messages.</p>

<p>•2 - REQUEST, print messages during the request interpretation phase.</p>

<p>•4 - RESULT, print messages during the result sending phase.</p>
<p>This values can be ORed together to indicate that all the corresponding types of messages are required. The default values is 255.</p>
<p><b>-loglevel</b> <i>lev</i></p>
<p>Sets the level of verbosity of log messages. Acceptable values are:</p>

<p>•1 - LEV_NONE, do not log anything.</p>

<p>•2 - LEV_ERROR, the default, logs only error conditions.</p>

<p>•3 - LEV_WARNINGS, logs also warning messages.</p>

<p>•4 - LEV_INFO, logs also general informational messages.</p>

<p>•5 - LEV_DEBUG, logs also a lot of debug messages. Setting this level of verbosity overwrites the value of the <b>-logtype</b> option to 255.</p>
<p>Higher values include all messages printed by lower ones, and values not documented here are translated as the highest level possible, LEV_DEBUG</p>
<p><b>-logformat</b> <i>str</i></p>
<p>Sets the format used by the logging system according to a printf-like format string with the following directives format: <i>\%[size][char]</i> where size, if present, sets the maximum length of the field and <i>char</i> selects the type of substitution done. Possible values are the following:</p>

<p>•% - Substitutes a plain '%'.</p>

<p>•d - Substitutes the date. The date format is specified by the <b>-logdateformat</b> option.</p>

<p>•f - Substitutes the name of the source file that logs the message.</p>

<p>•F - Substitutes the name of the function that logs the message.</p>

<p>•h - Substitutes the hostname of the machine hosting the service.</p>

<p>•l - Substitutes the line number that logs the message.</p>

<p>•m - Substitutes the message proper.</p>

<p>•p - Substitutes the process' pid.</p>

<p>•s - Substitutes the service name (&quot;vomsd&quot;).</p>

<p>•t - Substitutes the number of the message type. (see the <b>-logtype</b> option)</p>

<p>•T - Substitutes the name of the message type. (see the <b>-logtype</b> option)</p>

<p>•v - Substitutes the number of the message level. (see the <b>-loglevel</b> option)</p>

<p>•V - Substitutes the name of the message level. (see the <b>-loglevel</b> option)</p>
<p>The default value for this options is: &quot;%d:%h:%s(%p):%V:%T:%F (%f:%l):%m&quot;</p>
<p><b>-logdateformat</b> <i>str</i></p>
<p>This option sets the format used to print the date. The format is the same used by the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function, and its default value is: &quot;%c&quot;.</p>
<p><b>-debug</b></p>
<p>This option puts the server into debug mode. This mode automatically implies <b>-loglevel 5</b>. Also, this option hurts scalability and is not suggested in a production environment</p>
<p><b>-sqlloc</b> <i>/path/file</i></p>
<p>This option specifies the full path for the DB access library. Please note that there is no default for this option!</p>
<p><b>-socktimeout</b> <i>num</i></p>
<p>This option sets the amount of time, in seconds, after which the server will drop an inactive connection. The default is 60 seconds.</p>
<p><b>-maxlog</b> <i>num</i></p>
<p>This options sets the maximum size of a log file. Please note that this size is approximate, and may be exceeded by a few thousand bytes. In any case, when the specified amount is surpassed, logfiles are rotated. The default is 10Mb</p>
<p><b>-newformat</b></p>
<p>This forces the server to generate ACs in the new (correct) format. This is meant as a compatibility feature to ease migration while the servers upgrade to the new version.</p>
<p><b>-skipcacheck</b></p>
<p>This option, if specified, forces voms to drop some of the checks done as the authorization step before AC creation. Specifically, voms will no longer be capable of distinguishing to certificates with the same DN but different issuers. For obvious reasons, use of this option is discouraged. Note also that activating this option requires a previous check by the voms server administrator that there are no certificates registered in the DB which the same DN and different issuers. If there are, the result of a voms-proxy-init command for one of those users will be unpredictable.</p>
<p><b>-contactstring</b> <i>contact</i></p>
<p>This string specifies information on how to contact the DB server. Its exact meaning depends on the DB backend used. For MySQL it is the hostname of the MySQL server, and it defaults to 'localhost'. For Oracle it is the contactstring of the DB. However, for oracle it is better to put what whould be the argument of this string into the 'tnsnames.ora' file and ignore this option,</p>
<p><b>-mysql-port </b> <i>port</i></p>
<p>This option specified the port on which the MySQL server is listening if it is different from its 3306 default. This value is ignored for Oracle backends.</p>
<p><b>-mysql-socket</b> <i>socket</i></p>
<p>MySQL servers may be configured to allow access through a unix-level socket. This option allows one to specify this method of contact. However, it is almost always better to contact the server through the port. This option is ignored for Oracle backends.</p>
<p><b>-shortfqans</b></p>
<p>This option instructs the server to always generate FQANs in their short form, i.e. without the /Role=NULL and /Capability=NULL parts. Successive server version will make this behaviour the default, and provide a <b>-noshortfqans</b> option to fallback to the longer format. Specifying this option is recommended.</p>
<p><b>-syslog</b></p>
<p>This option allows log messages to be sent to syslog.</p>
<p><b>-base64</b></p>
<p>This option instructs the server to use the base64 encoding for its messages, rather than the in-house encoding. This option will be made the default in future versions and <b>-nobase64</b> will be provided to fallback to the inhouse encoding. Specifying this option is recommended.</p>
<p><b>-nologfile</b></p>
<p>This option disables logging on the voms specific logfile. Please note that specifying this option without at the same time specifying <b>-syslog</b> implies that no logging will take place.</p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p>voms-proxy-init(1), voms-proxy-info(1), voms-proxy-destroy(1)</p>
<p><b>EDT Auth Home page</b>[2]</p>
<p><b>CVSweb</b>[3]</p>
<p><b>RPM repository</b>[4]</p> <h2>AUTHORS</h2>
<p>Vincenzo Ciaschini &lt;Vincenzo.Ciaschini@cnaf.infn.it&gt;.</p>
<p>Valerio Venturi &lt;Valerio.Venturi@cnaf.infn.it&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Members of the EGEE Collaboration. 2004. See the beneficiaries list for details on the copyright holders.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p><b>www.apache.org/licenses/LICENSE-2.0</b>[5]</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>EGEE Bug Tracking Tool</dd>
</dl>
<p>https://savannah.cern.ch/projects/jra1mdw/</p>
<dl> 
<dt> 2.</dt> 
<dd>EDT Auth Home page</dd>
</dl>
<p>http://grid-auth.infn.it</p>
<dl> 
<dt> 3.</dt> 
<dd>CVSweb</dd>
</dl>
<p>http://datagrid.in2p3.fr/cgi-bin/cvsweb.cgi/Auth/voms</p>
<dl> 
<dt> 4.</dt> 
<dd>RPM repository</dd>
</dl>
<p>http://datagrid.in2p3.fr/distribution/autobuild/i386-rh7.3</p>
<dl> 
<dt> 5.</dt> 
<dd>www.apache.org/licenses/LICENSE-2.0</dd>
</dl>
<p>http://www.apache.org/licenses/LICENSE-2.0</p>
