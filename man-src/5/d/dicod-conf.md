---
title: "dicod.conf(5)"
name: "dicod-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dicod-conf/"
description: "dicod.conf – GNU dictionary server configuration file."
---

<p>dicod.conf – GNU dictionary server configuration file.</p> <h2>DESCRIPTION</h2>
<p>The file <b>/etc/dicod.conf</b> contains configuration settings and database definitions for the GNU dictionary server <b>dicod</b>(8). The server reads this file once, upon startup, and uses the settings until it is shut down or the HUP signal is delivered, in which case previous configuration settings are discarded and the file is re-read.</p> <h2>NOTE</h2>
<p>This manpage is a short description of the <b>dicod.conf</b> configuration file. For a detailed discussion, including examples and usage recommendations, refer to the <b>GNU Dico Manual</b> available in texinfo format. If the <b>info</b> reader and <b>GNU Dico</b> documentation are properly installed on your system, the command</p>

<p><b>info dico</b></p>
<p>should give you access to the complete manual.</p>
<p>You can also view the manual using the info mode in <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), or find it in various formats online at</p>

<p><b>http://www.gnu.org.ua/software/dico/manual</b></p>
<p>If any discrepancies occur between this manpage and the <b>GNU Dico Manual</b>, the later shall be considered the authoritative source.</p> <h2>LEXICAL STRUCTURE</h2>
<p>There are three classes of lexical tokens: words, quoted strings, and separators. Blanks, tabs, newlines and comments, collectively called <i>white space</i> are ignored except as they serve to separate tokens. Some white space is required to separate otherwise adjacent keywords and values.</p> <h3>Words</h3>
<p>A <i>word</i> is a sequence of letters, digits, and any of the following characters: <b>_</b>, <b>-</b>, <b>.</b>, <b>/</b>, <b>@</b>, <b>*</b>, <b>:</b>, <b>[</b>, <b>]</b>.</p> <h3>Strings</h3>
<p>A <i>quoted string</i> is any sequence of characters enclosed in double-quotes (<b>&quot;</b>). A backslash appearing within a quoted string introduces an <i>escape sequence</i>, which is replaced with a single character according to the following rules:</p>

<pre>	Sequence	Expansion	ASCII
	<b>\\</b>	<b>\</b>	134
	<b>\&quot;</b>	<b>&quot;</b>	042
	<b>\a</b>	audible bell	007	
	<b>\b</b>	backspace	010
	<b>\f</b>	form-feed	014
	<b>\n</b>	new line	012
	<b>\r</b>	charriage return	015
	<b>\t</b>	horizontal tabulation	011
	<b>\v</b>	vertical tabulation	013</pre>
<p>In addition, the sequence <b>\</b><i>newline</i> is removed from the string. This allows one to split long strings over several physical lines, e.g.:</p>

<pre>&quot;a long string may be\
 split over several lines&quot;
</pre>
<p>If the character following a backslash is not one of those specified above, the backslash is ignored and a warning is issued.</p>
<p>Two or more adjacent quoted strings are concatenated, which gives another way to split long strings over several lines to improve readability. The following fragment produces the same result as the example above:</p>

<pre>&quot;a long string may be&quot;
&quot; split over several lines&quot;
</pre>
<p>A <i>here-document</i> is a special construct that allows one to introduce strings of text containing embedded newlines.</p>
<p>The <b>&lt;&lt;</b><i>word</i> construct instructs the parser to read all the following lines up to the line containing only <i>word</i>, with possible trailing blanks. Any lines thus read are concatenated together into a single string. For example:</p>

<pre>&lt;&lt;EOT
A multiline
string
EOT
</pre>
<p>The body of a here-document is interpreted the same way as a double-quoted string, unless <i>word</i> is preceded by a backslash (e.g. <b>&lt;&lt;\EOT</b>) or enclosed in double-quotes, in which case the text is read as is, without interpretation of escape sequences.</p>
<p>If <i>word</i> is prefixed with <b>-</b> (a dash), then all leading tab characters are stripped from input lines and the line containing <i>word</i>. Furthermore, <b>-</b> is followed by a single space, all leading whitespace is stripped from them. This allows one to indent here-documents in a natural fashion. For example:</p>

<pre>&lt;&lt;- TEXT
    The leading whitespace will be
    ignored when reading these lines.
TEXT
</pre>
<p>It is important that the terminating delimiter be the only token on its line. The only exception to this rule is allowed if a here-document appears as the last element of a statement. In this case a semicolon can be placed on the same line with its terminating delimiter, as in:</p>

<pre>help-text &lt;&lt;-EOT
    A sample help text.
EOT;
</pre> <h3>Comments</h3>
<p>The usual comment styles are supported:</p>
<p>C style: <b>/* */</b></p>
<p>C++ style: <b>//</b> to end of line</p>
<p>Unix style: <b>#</b> to end of line</p>
<p><i>Pragmatic comments</i> are similar to the usual single-line comments, except that they cause some changes in the way the configuration is parsed. Pragmatic comments begin with a <b>#</b> sign and end with the next physical newline character.</p>
<dl> 
<dt><b>#include &lt;</b><i>FILE</i><b>&gt;</b></dt> 
 
<dt><b>#include </b><i>FILE</i></dt> 
<dd>Include the contents of the file <i>file</i>. Both forms are equivalent. The <i>FILE</i> must be an absolute file name.</dd> 
<dt><b>#include_once &lt;</b><i>FILE</i><b>&gt;</b></dt> 
 
<dt><b>#include_once </b>FILE</dt> 
<dd>Same as <b>#include</b>, except that, if the <i>FILE</i> has already been included, it will not be included again.</dd> 
<dt><b>#line </b><i>num</i></dt> 
 
<dt><b>#line </b><i>num</i><b> &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>This line causes the parser to believe, for purposes of error diagnostics, that the line number of the next source line is given by <i>num</i> and the current input file is named by <i>FILE</i>. If the latter is absent, the remembered file name does not change.</dd> 
<dt><b># </b><i>num</i><b> &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>This is a special form of the <b>#line</b> statement, understood for compatibility with the C preprocessor.</dd>
</dl> <h2>STATEMENTS</h2>
<p>A <i>simple statement</i> consists of a keyword and value separated by any amount of whitespace. Some statements take more than one value. Simple statement is terminated with a semicolon (<b>;</b>).</p>
<p>The following is a simple statement:</p>
 <pre>pidfile /var/run/direvent.pid;</pre> 
<p>See below for a list of valid simple statements.</p>
<p>A <i>value</i> can be one of the following:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>A number is a sequence of decimal digits.</dd> 
<dt><i>boolean</i></dt> 
<dd>A boolean value is one of the following: <b>yes</b>, <b>true</b>, <b>t</b> or <b>1</b>, meaning <i>true</i>, and <b>no</b>, <b>false</b>, <b>nil</b>, <b>0</b> meaning <i>false</i>.</dd> 
<dt><i>word</i></dt> 
 
<dt><i>quoted string</i></dt> 
 
<dt><i>list</i></dt> 
<dd>A comma-separated list of values, enclosed in parentheses.</dd>
</dl> <h3>Block Statement</h3>
<p>A block statement introduces a logical group of statements. It consists of a keyword, followed by an optional value, called a <b>tag</b>, and a sequence of statements enclosed in curly braces, as shown in the example below:</p>

<pre>acl global {
   allow all from 198.51.100.0/24;
   deny all;
}
</pre><p>The closing curly brace may be followed by a semicolon, although this is not required.</p><h2>SERVER SETTINGS</h2>
<dl> 
<dt><b>user</b> <i>NAME</i></dt> 
<dd>Run with the privileges of this user. The argument is either a user name, or UID prefixed with a plus sign.</dd> 
<dt><b>group</b> <i>LIST</i></dt> 
<dd>If the <b>user</b> statement is present, <b>dicod</b> will drop all supplementary groups and switch to the principal group of that user. Sometimes, however, it may be necessary to retain one or more supplementary groups. For example, this might be necessary to access dictionary databases. The <b>group</b> statement retains the supplementary groups listed in <i>LIST</i>. Each group can be specified either by its name or by its GID number, prefixed with @samp{+}, e.g.:</dd>
</dl> <pre>user nobody;
group (man, dict +88);
</pre> <p>This statement is ignored if no <b>user</b> statement is present or if <b>dicod</b> is running in inetd mode.</p>
<dl> 
<dt><b>mode</b> <b>daemon</b>|<b>inetd</b></dt> 
<dd>Sets server operation mode.</dd> 
<dt><b>listen</b> <i>LIST</i></dt> 
<dd>Specify the IP addresses and ports to listen on in daemon mode. By default, <b>dicod</b> will listen on port 2628 on all existing interfaces. <p>Elements of <i>LIST</i> can have the following forms:</p> </dd>
</dl> <dl> 
<dt><i>HOST</i><b>:</b><i>PORT</i></dt> 
<dd>Specifies an IP (version 4 or 6) socket to listen on. The <i>HOST</i> part is either an IPv4 in ``dotted-quad'' notation, or an IPv6 address in square brackets, or a host name. In the latter case, <b>dicod</b> will listen on all IP addresses corresponding to its <b>A</b> and <b>AAAA</b> DNS records. <p>The <i>PORT</i> part is either a numeric port number or a symbolic service name from the <b>/etc/services</b> file.</p> <p>Either of the two parts may be omitted. If <b>HOST</b> is omitted, the server will listen on all interfaces. If <b>PORT</b> is omitted, the default port 2628 will be used.</p> </dd> 
<dt><b>inet://</b><i>HOST</i><b>:</b><i>PORT</i>, <b>inet4://</b><i>HOST</i><b>:</b><i>PORT</i></dt> 
<dd>Listen on IPv4 socket. <i>HOST</i> is either an IP address or a host name. In the latter case, <b>dicod</b> will start listening on all IP addresses from the <b>A</b> records for this host. <p>Either <i>HOST</i> or <i>PORT</i> (but not both) can be omitted. Missing <i>HOST</i> defaults to IPv4 addresses on all available network interfaces, and missing <i>PORT</i> defaults to 2628.</p> </dd> 
<dt><b>inet6://</b><i>HOST</i><b>:</b><i>PORT</i></dt> 
<dd>Listen on IPv6 socket. <i>HOST</i> is either an IPv6 address in square brackets, or a host name. In the latter case, <b>dicod</b> will start listening on all IP addresses from the <b>AAAA</b> records for this host. <p>Either <i>HOST</i> or <i>PORT</i> (but not both) can be omitted. Missing <i>HOST</i> defaults to IPv6 addresses on all available network interfaces, and missing <i>PORT</i> defaults to 2628.</p> </dd> 
<dt><i>FILENAME</i>, <b>unix://</b><i>FILENAME</i></dt> 
<dd>Specifies the name of a UNIX socket to listen on. <i>FILENAME</i> must be an absolute file name of the socket.</dd>
</dl> <dl> 
<dt><b>pidfile</b><i> STRING</i></dt> 
<dd>Store PID of the master process in this file. Default is <b>/var/run/dicod.pid</b>.</dd> 
<dt><b>max-children</b><i> NUMBER</i></dt> 
<dd>Sets maximum number of subprocesses that can run simultaneously. This is equivalent to the number of clients that can simultaneously use the server. The default is 64.</dd> 
<dt><b>inactivity-timeout</b><i> NUMBER</i></dt> 
<dd>Sets inactivity timeout to the <i>NUMBER</i> of seconds. The server disconnects automatically if the remote client has not sent any command within this number of seconds. Setting timeout to 0 disables inactivity timeout (the default). <p>This statement along with <b>max-children</b> allows you to control the server load.</p> </dd> 
<dt><b>shutdown-timeout</b><i> NUMBER</i></dt> 
<dd>When the master server is shutting down, wait this number of seconds for all children to terminate. Default is 5 seconds.</dd> 
<dt><b>identity-check</b><i> BOOLEAN</i></dt> 
<dd>Enable identification check using AUTH protocol (RFC 1413). The received user name or UID can be shown in access log using the <b>%l</b> conversion (see below).</dd> 
<dt><b>ident-keyfile</b><i> STRING</i></dt> 
<dd>Use encryption keys from the named file to decrypt AUTH replies encrypted using DES.</dd> 
<dt><b>ident-timeout</b><i> NUMBER</i></dt> 
<dd>Set timeout for AUTH input/output operation to NUMBER of seconds. Default timeout is 3 seconds.</dd>
</dl> <h2>AUTHENTICATION SETTINGS</h2>
<p>The authentication database is defined as:</p>

<pre><b>user-db</b> <i>URL</i> <b>{</b>
    # Additional configuration options.
    <b>options</b> <i>STRING</i><b>;</b>
    # Name of the password resource.
    <b>password-resource</b> <i>RESOURCE</i><b>;</b>
    # Name of the resource returning user group information.
    <b>group-resource</b> <i>RESOURCE</i><b>;</b>
<b>}</b>
</pre>
<p>The <i>URL</i> consists of the following parts (square brackets denoting optional ones):</p>
<p><i>TYPE</i><b>://</b>[[<i>USER</i>[:<i>PASSWORD</i>]<b>@</b>]<i>HOST</i>]<b>/</b><i>PATH</i>[<i>PARAMS</i>]</p>
<p>where:</p>
<dl> 
<dt><i>TYPE</i></dt> 
<dd>Database type. Two types are supported: <b>text</b> and <b>ldap</b>.</dd> 
<dt><i>USER</i></dt> 
<dd>User name, if necessary to access the database.</dd> 
<dt><i>PASSWORD</i></dt> 
<dd>User password, if necessary to access the database.</dd> 
<dt><i>HOST</i></dt> 
<dd>Domain name or IP address of a machine running the database.</dd> 
<dt><i>PATH</i></dt> 
<dd>A path to the database. The exact meaning of this element depends on the database protocol. See the texinfo documentation.</dd> 
<dt><i>PARAMS</i></dt> 
<dd>A list of protocol-dependent parameters. Each parameter is of the form <i>KEYWORD</i><b>=</b><i>NAME</i>, multiple parameters are separated with semicolons.</dd>
</dl>
<p>The following statements can appear within the <b>user-db</b> block:</p>
<dl> 
<dt><b>options</b><i> STRING</i></dt> 
<dd>Pass additional options to the underlying mechanism. The argument is treated as an opaque string and passed to the authentication <b>open</b> procedure verbatim. Its exact meaning depends on the type of the database.</dd> 
<dt><b>password-resource</b><i> ARG</i></dt> 
<dd>A database resource which returns the user's password.</dd> 
<dt><b>group-resource</b><i> ARG</i></dt> 
<dd>A database resource which returns the list of groups this user is member of.</dd>
</dl>
<p>The exact semantics of the <i>database resource</i> depends on the type of database being used. For flat text databases, it means the name of a text file that contains these data, for LDAP databases, the resource is the filter string, etc. Please refer to the <b>GNU Dico Manual</b>, subsection <b>4.3.3 Authentication</b> for a detailed discussion.</p> <h2>SASL AUTHENTICATION</h2>
<p>The SASL authentication is available if the server was compiled with GNU SASL. It is configured using the following statement:</p>

<pre><b>sasl {</b>
    # Disable SASL mechanisms listed in MECH.
    <b>disable-mechanism</b> <i>MECH</i><b>;</b>
    # Enable SASL mechanisms listed in MECH.
    <b>enable-mechanism</b> <i>MECH</i><b>;</b>
    # Set service name for GSSAPI and Kerberos.
    <b>service</b> <i>NAME</i><b>;</b>
    # Set realm name for GSSAPI and Kerberos.
    <b>realm</b> <i>NAME</i>;
    # Define groups for anonymous users.
    <b>anon-group</b> <i>GROUPS</i>;
<b>}</b>
</pre>
<dl> 
<dt><b>disable-mechanism</b><i> MECH</i></dt> 
<dd>Disable SASL mechanisms listed in <i>MECH</i>, which is a list of names.</dd> 
<dt><b>enable-mechanism</b><i> MECH</i></dt> 
<dd>Enable SASL mechanisms listed in <i>MECH</i>, which is a list of names.</dd> 
<dt><b>service</b><i> NAME</i></dt> 
<dd>Sets the service name for GSSAPI and Kerberos mechanisms.</dd> 
<dt><b>realm</b><i> NAME</i></dt> 
<dd>Sets the realm name.</dd> 
<dt><b>anon-group</b><i> LIST</i></dt> 
<dd>Declares the list of user groups considered anonymous.</dd>
</dl> <h2>ACCESS CONTROL LISTS</h2>
<p>Define an ACL:</p>

<pre><b>acl</b> <i>NAME</i> <b>{</b>
    <i>DEFINITION</i>...
<b>}</b>
</pre>
<p>The parameter <i>NAME</i> assigns a unique name to that ACL. This name will be used by another configuration statements to refer to that ACL (see <b>SECURITY SETTINGS</b>, and <b>Database Visibility</b>).</p>
<p>Each <i>DEFINITION</i> is:</p>

<pre><b>allow</b>|<b>deny</b> [<b>all</b>|<b>authenticated</b>|<b>group</b> <i>GROUPLIST</i>] [<b>acl</b> <i>NAME</i>] [<b>from</b> <i>ADDRLIST</i>]
</pre>
<p>A definition starting with <b>allow</b> allows access to the resource, and the one starting with <b>deny</b> denies it.</p>
<p>The next part controls what users have access to the resource:</p>
<dl> 
<dt><b>all</b></dt> 
<dd>All users (the default).</dd> 
<dt><b>authenticated</b></dt> 
<dd>Only authenticated users.</dd> 
<dt><b>group</b><i> GROUPLIST</i></dt> 
<dd>Authenticated users which are members of at least one of the groups listed in <i>GROUPLIST</i>.</dd>
</dl>
<p>The <b>acl</b> part refers to an already defined ACL.</p>
<p>The <b>from</b> keyword declares that the client IP must be within the <i>ADDRLIST</i> in order for the definition to apply. Elements of <i>ADDRLIST</i> are:</p>
<dl> 
<dt><b>any</b></dt> 
<dd>Matches any client address.</dd> 
<dt>IP address</dt> 
<dd>Matches if the request comes from the given IP (both IPv4 and IPv6 are allowed).</dd> 
<dt><i>ADDR</i><b>/</b><i>NETLEN</i></dt> 
<dd>Matches if first <i>NETLEN</i> bits from the client IP address equal to <i>ADDR</i>. The network mask length, NETLEN must be an integer number between 0 and 32 for IPv4, and between 0 and 128 for IPv6. The address part, <i>ADDR</i>, is as described above.</dd> 
<dt><i>ADDR</i><b>/</b><i>NETMASK</i></dt> 
<dd>The specifier matches if the result of logical AND between the client IP address and <i>NETMASK</i> equals to ADDR. The network mask must be specified in a IP address (either IPv4 or IPv6) notation.</dd>
</dl> <h2>SECURITY SETTINGS</h2>
<dl> 
<dt><b>connection-acl</b><i> NAME</i></dt> 
<dd>Use ACL <i>NAME</i> to control incoming connections. The ACL itself must be defined before this statement. Using the <b>group</b> clause in this ACL makes no sense, because the authentication itself is performed only after the connection have been established.</dd> 
<dt><b>show-sys-info</b><i> NAME</i></dt> 
<dd>Controls whether to show system information in reply to <b>SHOW</b> <b>SERVER</b> command. The information will be shown only if ACL <i>NAME</i> allows it.</dd> 
<dt><b>visibility-acl</b><i> NAME</i></dt> 
<dd>Sets name of the ACL that controls visibility of all databases.  </dd>
</dl> <h2>LOGGING AND DEBUGGING</h2>
<dl> 
<dt><b>log-tag</b><i> STRING</i></dt> 
<dd>Prefix syslog messages with this string. By default, the program name is used.</dd> 
<dt><b>log-facility</b><i> STRING</i></dt> 
<dd>Sets the syslog facility to use. Allowed values are: <b>user</b>, <b>daemon</b>, <b>auth</b>, <b>authpriv</b>, <b>mail</b>, <b>cron</b>, <b>local0</b> through <b>local7</b> (case-insensitive), or a decimal facility number.</dd> 
<dt><b>log-print-severity</b><i> BOOLEAN</i></dt> 
<dd>Prefix diagnostics messages with a string identifying their severity.</dd> 
<dt><b>transcript</b><i> BOOLEAN</i></dt> 
<dd>Controls the transcript of user sessions.</dd>
</dl> <h2>ACCESS LOG</h2>
<p>GNU Dico provides a feature similar to Apache's <b>CustomLog</b>, which keeps a log of <b>MATCH</b> and <b>DEFINE</b> requests.</p>
<dl> 
<dt><b>access-log-file</b><i> STRING</i></dt> 
<dd>Sets access log file name.</dd> 
<dt><b>access-log-format</b><i> STRING</i></dt> 
<dd>Defines the format string. Its argument can contain literal characters, which are copied into the log file verbatim, and <i>format</i> <i>specifiers</i>, i.e. special sequences beginning with <b>%</b>, which are replaced in the log file as shown in the table below:</dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>The percent sign.</dd> 
<dt><b>%a</b></dt> 
<dd>Remote IP address.</dd> 
<dt><b>%A</b></dt> 
<dd>Local IP address.</dd> 
<dt><b>%B</b></dt> 
<dd>Size of response in bytes.</dd> 
<dt><b>%b</b></dt> 
<dd>Size of response in bytes in CLF format, i.e. a dash rather than a <b>0</b> when no bytes are sent.</dd> 
<dt><b>%C</b></dt> 
<dd>Remote client (from the <b>CLIENT</b> command).</dd> 
<dt><b>%D</b></dt> 
<dd>The time taken to serve the request, in microseconds.</dd> 
<dt><b>%d</b></dt> 
<dd>Request command verb in abbreviated form, suitable for use in URLs, i.e. <b>d</b> for <b>DEFINE</b>, and <b>m</b> for <b>MATCH</b>.</dd> 
<dt><b>%h</b></dt> 
<dd>Remote host.</dd> 
<dt><b>%H</b></dt> 
<dd>Request command verb (<b>DEFINE</b> or <b>MATCH</b>).</dd> 
<dt><b>%l</b></dt> 
<dd>Remote logname (from <b>identd</b>(1), if supplied). This will return a dash unless <b>identity-check</b> statement is set to true.</dd> 
<dt><b>%m</b></dt> 
<dd>The search strategy.</dd> 
<dt><b>%p</b></dt> 
<dd>The canonical port of the server serving the request.</dd> 
<dt><b>%P</b></dt> 
<dd>The PID of the child that served the request.</dd> 
<dt><b>%q</b></dt> 
<dd>The database from the request.</dd> 
<dt><b>%r</b></dt> 
<dd>Full request.</dd> 
<dt><b>%{</b><i>N</i><b>}R</b></dt> 
<dd>The <i>N</i>th token from the request (<i>N</i> is 0-based).</dd> 
<dt><b>%s</b></dt> 
<dd>Reply status. For multiple replies, the form <b>%s</b> returns the status of the first reply, while <b>%&gt;s</b> returns that of the last reply.</dd> 
<dt><b>%t</b></dt> 
<dd>Time the request was received in the standard Apache format, e.g.: <pre>  [04/Jun/2008:11:05:22 +0300]
    </pre> </dd> 
<dt><b>%{</b><i>FORMAT</i><b>}t</b></dt> 
<dd>The time, in the form given by <i>FORMAT</i>, which should be a valid <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string. The standard <b>%t</b> format is equivalent to <pre>  [%d/%b/%Y:%H:%M:%S %z]
    </pre> </dd> 
<dt><b>%T</b></dt> 
<dd>The time taken to serve the request, in seconds.</dd> 
<dt><b>%u</b></dt> 
<dd>Remote user from <b>AUTH</b> command.</dd> 
<dt><b>%v</b></dt> 
<dd>The host name of the server serving the request.</dd> 
<dt><b>%V</b></dt> 
<dd>Actual host name of the server (in case it was overridden in configuration).</dd> 
<dt><b>%W</b></dt> 
<dd>The word from the request.</dd>
</dl> <p>The absence of <b>access-log-format</b> statement is equivalent to the following:</p>

<pre>  access-log-format &quot;%h %l %u %t \&quot;%r\&quot; %&gt;s %b&quot;;
</pre> <h2>GENERAL SETTINGS</h2>
<dl> 
<dt><b>initial-banner-text</b><i> TEXT</i></dt> 
<dd>Display <i>TEXT</i> in the textual part of the initial server reply.</dd> 
<dt><b>hostname</b><i> STRING</i></dt> 
<dd>Sets the hostname. By default it is determined automatically. <p>The server hostname is used, among others, in the initial reply after the <b>220</b> and may also be displayed in the access log file using the <b>%v</b> escape (see <b>ACCESS LOG</b>).</p> </dd> 
<dt><b>server-info</b><i> TEXT</i></dt> 
<dd>Sets the server description to be shown in reply to the <b>SHOW</b> <b>SERVER</b> command. <p>It is common for <i>TEXT</i> to use the <i>here-document</i> syntax, e.g.:</p> <pre>  server-info &lt;&lt;EOT
    Welcome to the FOO dictionary service.
    Contact &lt;dict@foo.example.org&gt; if you have questions or
    suggestions.
  EOT;
    </pre> </dd> 
<dt><b>help-text</b><i> TEXT</i></dt> 
<dd>Sets the text to be displayed in reply to the <b>HELP</b> command. <p>The default reply displays a list of commands understood by the server with a short description of each.</p> <p>If <i>TEXT</i> begins with a plus sign, it will be appended to the default reply.</p> </dd> 
<dt><b>default-strategy NAME</b></dt> 
<dd>Sets the name of the default matching strategy (*note MATCH::). By default, Levenshtein matching is used, which is equivalent to <b>default-strategy lev;</b></dd>
</dl> <h2>CAPABILITIES</h2>
<dl> 
<dt><b>capability</b><i> LIST</i></dt> 
<dd>Requests additional capabilities from the <i>LIST</i>.</dd>
</dl>
<p>Capabilities are certain server features that can be enabled or disabled at the system administrator's will. The following capabilities are defined:</p>
<dl> 
<dt><b>auth</b></dt> 
<dd>The <b>AUTH</b> command is supported. See the section <b>AUTHENTICATION</b>, for its configuration.</dd> 
<dt><b>mime</b></dt> 
<dd>The <b>OPTION MIME</b> command is supported. Notice that <b>RFC 2229</b> requires all servers to support that command, so you should always specify this capability.</dd> 
<dt><b>xversion</b></dt> 
<dd>The <b>XVERSION</b> command is supported. It is a GNU extension that displays the <b>dicod</b> implementation and version number.</dd> 
<dt><b>xlev</b></dt> 
<dd>The <b>XLEV</b> command is supported. This command allows the remote party to set and query maximal Levenshtein distance for the <b>lev</b> matching strategy.</dd>
</dl>
<p>The capabilities set using this directive are displayed in the initial server reply, and their descriptions are added to the <b>HELP</b> command output (unless specified otherwise by the <b>help-text</b> statement).</p> <h2>DATABASE MODULES</h2>
<p>A <i>database module</i> is an external piece of software designed to handle a particular format of dictionary databases. This piece of software is built as a shared library that `dicod' loads at run time.</p>
<p>A <b>handler</b> is an instance of the database module loaded by <b>dicod</b> and configured for a specific database or a set of databases.</p>
<p>Database handlers are defined using the following block statement:</p>

<pre><b>load-module </b><i>NAME</i> <b>{</b>
    <b>command</b> <i>CMD</i><b>;</b>
<b>}</b>
</pre>
<p>The <b>load-module</b> statement creates an instance of a database module. The <i>NAME</i> argument specifies a unique name which will be used by subsequent parts of the configuration to refer to this handler. The command line for this handler is supplied with the <b>command</b> statement. It must begin with the name of the module (without the library suffix) and can contain any additional arguments. If the module name is not an absolute file name, the module will be searched in the module load path.</p>
<p>For example:</p>

<pre>load-module dict {
   command &quot;dictorg dbdir=/var/dicodb&quot;;
}
</pre>
<p>A simplified form of this statement:</p>

<pre>    load-module <i>NAME</i>;
</pre>
<p>is equivalent to:</p>

<pre>    load-module <i>NAME</i> {
        command <i>NAME</i>;
    }
</pre>
<p>A <i>module load path</i> is an internal list of directories which <b>dicod</b> scans in order to find a loadable file name specified in the <b>command</b> statement. By default the search order is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Optional <i>prefix</i> search directories specified in the <b>prepend-load-path</b> statement (see below);</dd> 
<dt>2.</dt> 
<dd><b>GNU Dico</b> module directory <b>/usr/lib/aarch64-linux-gnu/dico</b>;</dd> 
<dt>3.</dt> 
<dd>Additional search directories specified in the <b>module-load-path</b> statement (see below);</dd> 
<dt>4.</dt> 
<dd>The value of the environment variable <b>LTDL_LIBRARY_PATH</b>;</dd> 
<dt>5.</dt> 
<dd>The system dependent library search path (e.g. on GNU/Linux it is defined by the file <b>/etc/ld.so.conf</b> and the environment variable <b>LD_LIBRARY_PATH</b>).</dd>
</dl>
<p>The value of <b>LTDL_LIBRARY_PATH</b> and <b>LD_LIBRARY_PATH</b> must be a colon-separated list of absolute directory names.</p>
<p>In each of these directories, <b>dicod</b> first attempts to find and load the given filename. If this fails, it tries to append the following suffixes to it:</p>
<dl> 
<dt>1.</dt> 
<dd>the libtool archive suffix <b>.la</b>;</dd> 
<dt>2.</dt> 
<dd>the suffix used for native dynamic libraries on the host platform, e.g., <b>.so</b>, <b>.sl</b>, etc.</dd>
</dl>
<dl> 
<dt><b>module-load-path</b><i> LIST</i></dt> 
<dd>Add directories from <i>LIST</i> to the end of the module load path.</dd> 
<dt><b>prepend-load-path</b><i> LIST</i></dt> 
<dd>Add directories from <i>LIST</i> to the beginning of the module load path.</dd>
</dl> <h2>DATABASES</h2>
<pre><b>database {</b>
    <b>name </b><i>WORD</i><b>;</b>
    <b>description</b> <i>STRING</i><b>;</b>
    <b>info</b> <i>TEXT</i><b>;</b>
    <b>languages-from</b> <i>LANGLIST</i><b>;</b>
    <b>languages-to</b> <i>LANGLIST</i><b>;</b>
    <b>handler</b> <i>NAME</i><b>;</b>
    <b>visibility-acl</b> <i>NAME</i><b>;</b>
    <b>mime-headers</b> <i>TEXT</i><b>;</b>
<b>}</b>
</pre>
<dl> 
<dt><b>name</b><i> STRING</i></dt> 
<dd>Sets the name of this database (a single word). This name will be used to identify this database in <b>DICT</b> commands.</dd> 
<dt><b>handler</b><i> STRING</i></dt> 
<dd>Specifies the handler name for this database and optional arguments for it. This handler must be previously defined using the <b>load-module</b> statement (see above).</dd> 
<dt><b>description</b><i> STRING</i></dt> 
<dd>Supplies a short description, to be shown in reply to the <b>SHOW DB</b> command. The <i>STRING</i> may not contain newlines.</dd> 
<dt><b>info</b><i> STRING</i></dt> 
<dd>Defines a full description of the database. This description is shown in reply to the <b>SHOW INFO</b> command. It is usually a multi-line text, so it is common to use here-document syntax.</dd> 
<dt><b>content-type</b><i> STRING</i></dt> 
<dd>Sets the content type of the reply (for use in MIME headers).</dd> 
<dt><b>content-transfer-encoding</b><i> VALUE</i></dt> 
<dd>Sets transfer encoding to use when sending MIME replies for this database. <i>VALUE</i> is one of: <b>base64</b>, <b>quoted-printable</b>.</dd> 
<dt><b>visibility-acl</b><i> NAME</i></dt> 
<dd>Sets name of the ACL that controls that database visibility.</dd>
</dl> <h2>STRATEGIES AND SEARCHES</h2>
<p>A <i>default search</i> is a <b>MATCH</b> request with <b>*</b> or <b>!</b> as the database argument. The former means search in all available databases, and the latter means search in all databases until a match is found.</p>
<p>Default searches cabd be quite expensive and can cause considerable strain on the server. For example, the command <b>MATCH * priefix &quot;&quot;</b> returns all entries from all available databases, which would consume a lot of resources both on the server and on the client side.</p>
<p>To minimize harmful effects from such potentially dangerous requests, the following statement makes it possible to limit the use of certain strategies in default searches:</p>

<pre><b>strategy</b> <i>NAME</i> <b>{</b>
    <b>deny-all</b> <i>BOOL</i><b>;</b>
    <b>deny-word</b> <i>CONDLIST</i><b>;</b>
    <b>deny-length-lt</b> <i>NUMBER</i><b>;</b>
    <b>deny-length-le</b> <i>NUMBER</i><b>;</b>
    <b>deny-length-gt</b> <i>NUMBER</i><b>;</b>
    <b>deny-length-ge</b> <i>NUMBER</i><b>;</b>
    <b>deny-length-eq</b> <i>NUMBER</i><b>;</b>
    <b>deny-length-ne</b> <i>NUMBER</i><b>;</b>
<b>}</b>
</pre>
<dl> 
<dt><b>deny-all</b><i> BOOL</i></dt> 
<dd>Unconditionally deny the use of this strategy in default searches.</dd> 
<dt><b>deny-word</b><i> LIST</i></dt> 
<dd>Deny this strategy if the search word matches one of the words from <i>LIST</i>.</dd> 
<dt><b>deny-length-lt</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is less than <i>NUMBER</i>.</dd> 
<dt><b>deny-length-le</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is less than or equal to <i>NUMBER</i>.</dd> 
<dt><b>deny-length-gt</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is greater than <i>NUMBER</i>.</dd> 
<dt><b>deny-length-ge</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is greater than or equal to <i>NUMBER</i>.</dd> 
<dt><b>deny-length-eq</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is equal to <i>NUMBER</i>.</dd> 
<dt><b>deny-length-ne</b><i> NUMBER</i></dt> 
<dd>Deny if length of the search word is not equal to <i>NUMBER</i>.</dd>
</dl>
<p>For example, the following statement denies the use of <b>prefix</b> strategy in default searches if its argument is an empty string:</p>

<pre>strategy prefix {
    deny-length-eq 0;
}
</pre> <h2>TUNING</h2>
<p>While tuning your server, it is often necessary to get timing information which shows how much time is spent serving certain requests. This can be achieved using the following configuration directive:</p>
<dl> 
<dt><b>timing</b><i> BOOLEAN</i></dt> 
<dd>Provide timing information after successful completion of an operation.</dd>
</dl>
<p>This information is displayed after replies to the following requests: <b>MATCH</b>, <b>DEFINE</b>, and <b>QUIT</b>. The format is:</p>

<pre><b>[d/m/c = </b><i>ND</i><b>/</b><i>NM</i><b>/</b><i>NC</i><b> </b><i>RT</i><b>r</b><i> UT</i><b>u</b><i> ST</i><b>s]</b>
</pre>
<p>where:</p>
<dl> 
<dt><i>ND</i></dt> 
<dd>Number of processed define requests.</dd> 
<dt><i>NM</i></dt> 
<dd>Number of processed match requests.</dd> 
<dt><i>NC</i></dt> 
<dd>Number of comparisons made. This value may be inaccurate if the underlying database module does not provide such information.</dd> 
<dt><i>RT</i></dt> 
<dd>Real time spent serving the request.</dd> 
<dt><i>UT</i></dt> 
<dd>Time in user space spent serving the request.</dd> 
<dt><i>ST</i></dt> 
<dd>Time in kernel space spent serving the request.</dd>
</dl>
<p>You can also add timing information to your access log files. See the <b>%T</b> conversuion in section <b>ACCESS LOG</b>.</p> <h2>COMMAND ALIASES</h2>
<p>Aliases allow a string to be substituted for a word when it is used as the first word of a command. The daemon maintains a list of aliases that are created using the <b>alias</b> configuration file statement:</p>
<dl> 
<dt><b>alias</b> <i>WORD</i> <i>COMMAND</i></dt> 
<dd>Creates a new alias.</dd>
</dl>
<p>Aliases may be recursive, i.e. the first word of <i>COMMAND</i> may refer to another alias. To prevent endless loops, recursive expansion is stopped if the first word of the replacement text is identical to an alias expanded earlier.</p>
<p>Aliases are useful to facilitate manual interaction with the server, as they allow the administrator to create abbreviations for some frequently typed commands. For example, the following alias creates new command <b>d</b> which is equivalent to <b>DEFINE *</b>:</p>

<pre>alias d DEFINE &quot;*&quot;;
</pre> <h2>SEE ALSO</h2>
<p><b>dicod</b>(1), <b>RFC 2229</b>.</p>
<p>Complete <b>GNU Dico</b> manual: run <b>info dico</b> or use <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) info mode to read it.</p>
<p>Online copies of <b>GNU Dico</b> documentation in various formats can be found at:</p>
<p> <br/> <b>http://www.gnu.org.ua/software/dico/manual</b></p> <h2>AUTHORS</h2>
<p>Sergey Poznyakoff</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-dico@gnu.org.ua&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2018 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
