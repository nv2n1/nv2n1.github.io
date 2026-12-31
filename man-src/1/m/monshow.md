---

title: "monshow(1)"
name: "monshow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-monshow/"
description: "monshow – show operational status of mon server."
---

<p>monshow – show operational status of mon server.</p> <h2>SYNOPSIS</h2>
<pre><code>monshow [--help] [--showall] [--full] [--disabled] [--detail group,service] [--view name] [--auth] [--login user] [--old] [--server hostname] [--port portnum] [--prot protocol] [--rcfile file]</code></pre><h2>DESCRIPTION</h2>
<p><b>monshow</b> show the operational status of the <b>mon</b> server. Both command-line and CGI interfaces are available.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>show help</dd> 
<dt><b>--showall</b></dt> 
<dd>Do not read configuration file, and show operational status of all groups and services.</dd> 
<dt><b>--full</b></dt> 
<dd>Instead of showing only failed services, show all services no matter the state.</dd> 
<dt><b>--detail </b><i>group,service</i></dt> 
<dd>Display detailed information for <i>group</i> and <i>service</i>. This includes description, detailed output of the monitor, dependency information, and more. When invoked via CGI, append &quot;detail=group,service&quot; to get detail for a service.</dd> 
<dt><b>--view </b><i>name</i></dt> 
<dd>Display a pre-configured view. When invoked via CGI, supply the arguments &quot;view=name&quot; in the URL, or by using this technique: &quot;http://monhost/monshow.cgi/name&quot;. For security reasons, leading forward slashes and imbedded &quot;..&quot;s are removed from the view name.</dd> 
<dt><b>--auth</b></dt> 
<dd>Authenticate client to the mon server.</dd> 
<dt><b>--disabled</b></dt> 
<dd>Show disabled groups, services, and hosts. The default is to not show anything which is disabled, but this may be overridden by the config file.</dd> 
<dt><b>--server </b><i>hostname</i></dt> 
<dd>Connect to the mon server on host <i>hostname</i>. <i>hostname</i> can be either the name of a host or an IP address. If this name is not supplied by this argument, then the environment variable <i>MONHOST</i> is used, if it exists. Otherwise, <i>monshow</i> will fail.</dd> 
<dt><b>--login</b><i> username</i></dt> 
<dd>When authenticating, use <i>username</i>.</dd> 
<dt><b>--port</b><i> portnum</i></dt> 
<dd>Connect to the server on <b>portnum</b>.</dd> 
<dt><b>--prot</b><i> protocol</i></dt> 
<dd>Sets the protocol to <i>protocol</i>. The protocol must match the format &quot;1.2.3&quot;. If unset, the default supplied by the Mon::Client module is used. Do not use this parameter unless you really know what you are doing.</dd> 
<dt><b>--old</b></dt> 
<dd>Use the old 0.37 protocol and port number (32777).</dd> 
<dt><b>--rcfile</b><i> file</i></dt> 
<dd>Use configuration file <i>file</i> instead of ~/.monshowrc.  </dd>
</dl> <h2>CGI INVOCATION</h2>
<p>If <b>monshow</b> is invoked with the &quot;REQUEST_METHOD&quot; environment variable set, then CGI invocation is assumed. In that case, <b>monshow</b> gathers variables and commands submitted via the POST method and QUERY_STRING. Command-line options are ignored for security reasons.</p>
<p>All reports which are produced via the web interface have a text mode equivalent.</p>
 <h2>VIEWS</h2>
<p>A view is a pre-defined configuration supplied to <b>monshow</b>. Views can be used to generate different reports of the status of certain services for different audiences. They are especially useful if you are monitoring hundreds of things with mon, and you need to see only a subset of the overall operational status. For example, the web server admins can see a report which has only the web server statuses, and the file server admins can have their own report which shows only the servers. Users can customize their own views by editing their own configurations.</p>
<p>Views are stored as files in a system-wide directory, typically <i>/etc/mon/monshow</i>, where each file specifies one view. If this path is not suitable for any reason, it can be changed by modifying the <b>$VIEWPATH</b> variable in the <b>monshow</b> script.</p>
<p>When invoking <b>monshow</b> from the command line, the view to display is specified by the <b>--view=</b><i>name</i> argument.</p>
<p>In the case of CGI invocation, views can be specified by appending either <i>?view=name</i> or <i>/name</i> to the URL. For example, the following are equivalent:</p>
<p><i>http://monhost/monshow.cgi?view=test</i> <br/> <i>http://monhost/monshow.cgi/test</i></p>
<p>If a view is not specified, then a default configuration will be loaded from <i>$HOME/.monshowrc</i> (command-line invocation) or <i>cgi-path/.monshowrc</i> (CGI invocation).</p>
 <h2>VIEW CONFIGURATION FILE</h2>
<p>The view file contains a list of which services to display, how to display them, and a number of other parameters. Blank lines and lines beginning with a # (pound) are ignored.</p>

<dl> 
<dt><b>watch</b><i> group</i></dt> 
<dd>Include the status of all the services for &quot;group&quot;.</dd> 
<dt><b>service</b><i> group service</i></dt> 
<dd>Include the status of the service specified by <i>group</i> and <i>service</i>.</dd>
</dl>
<p>If no <b>watch</b> or <b>service</b> configuration lines are present, then the status of all groups and services are displayed.</p>
<dl> 
<dt><b>set show-disabled</b></dt> 
<dd>This has the same effect as using the <b>--disabled</b> option.</dd> 
<dt><b>set host</b><i> hostname</i></dt> 
<dd>Query the mon server <i>hostname</i>.</dd> 
<dt><b>set port</b><i> number</i></dt> 
<dd>The TCP port which the mon server is listening on.</dd> 
<dt><b>set prot</b><i> protocol</i></dt> 
<dd>Set the protocol. This probably should not be used unless you really know what you're doing.</dd> 
<dt><b>set full</b></dt> 
<dd>Show everything disabled, all failures, all successes, and all untested services.</dd> 
<dt><b>set bg</b><i> color</i></dt> 
<dd>Background color for the CGI report. The value of this parameter should resemble &quot;d5d5d5&quot; (without the quotes).</dd> 
<dt><b>set bg-ok</b><i> color</i></dt> 
<dd>Background color for services which are in an &quot;ok&quot; state.</dd> 
<dt><b>set bg-fail</b><i> color</i></dt> 
<dd>Background color for services which are failing.</dd> 
<dt><b>set bg-untested</b><i> color</i></dt> 
<dd>Background color for services which have yet to be tested.</dd> 
<dt><b>set refresh</b><i> seconds</i></dt> 
<dd>For CGI output, set the frequency that the report reloads. The default is to not reload.</dd> 
<dt><b>summary-len</b><i> len</i></dt> 
<dd>For CGI output, set the maximum length of the summary output to display. Summary text which exceeds <i>len</i> will be truncated and replaced with ellipses.</dd> 
<dt><b>link</b><i> group service URL</i></dt> 
<dd>For the CGI report, make a link to <i>URL</i> at the bottom of the detail report for <i>group/service</i> for more information.</dd> 
<dt><b>link-text</b><i> group service</i></dt> 
<dd>Insert all HTML up until a line beginning with &quot;END&quot; after the link specified with the <b>link</b> setting.</dd> 
<dt><b>set html-header</b></dt> 
<dd>Lines after this statement, continuing up until a line beginning with the word &quot;END&quot; will be displayed after the &quot;&lt;/head&gt;&quot; tag in the CGI output. Use this to display custom headers, including images and other fancy things.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>MONHOST</dt> 
<dd>The hostname of the server which runs the <b>mon</b> process.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mon/">mon</a>(8)</p> <h2>BUGS</h2>
<p>Report bugs to the email address below.</p> <h2>AUTHOR</h2>
<p>Jim Trocki &lt;trockij@arctic.org&gt;</p>
