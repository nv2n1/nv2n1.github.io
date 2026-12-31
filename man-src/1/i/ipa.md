---

title: "ipa(1)"
name: "ipa"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipa/"
description: "ipa – IPA command-line interface"
---

<p>ipa – IPA command-line interface</p> <h2>SYNOPSIS</h2>
<pre><code>ipa [options] [-c FILE] [-e KEY=VAL] COMMAND [parameters]</code></pre><h2>DESCRIPTION</h2>
<p>IPA is an integrated security information management solution based on 389 Directory Server (formerly know as Fedora Directory Server), MIT Kerberos, Dogtag Certificate System and DNS. It includes a web interface and command-line administration tools for managing identity data.</p>
<p>This manual page focuses on the <i>ipa</i> script that serves as the main command-line interface (CLI) for IPA administration.</p>
<p>More information about the project is available on its homepage located at http://www.freeipa.org.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>FILE</i></dt> 
<dd>Load configuration from <i>FILE</i>.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Produce full debugging output.</dd> 
<dt><b>--delegate</b></dt> 
<dd>Delegate the user's TGT to the IPA server</dd> 
<dt><b>-e</b> <i>KEY=VAL</i></dt> 
<dd>Set environmental variable <i>KEY</i> to the value <i>VAL</i>. This option overrides configuration files.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message with a list of options.</dd> 
<dt><b>-n</b>, <b>--no-prompt</b></dt> 
<dd>Don't prompt for any parameters of <b>COMMAND</b>, even if they are required.</dd> 
<dt><b>-a</b>, <b>--prompt-all</b></dt> 
<dd>Prompt for all parameters of <i>COMMAND</i>, even if they are optional.</dd> 
<dt><b>-f</b>, <b>--no-fallback</b></dt> 
<dd>Don't fall back to other IPA servers if the default doesn't work.</dd> 
<dt><b>--force-server</b> <i>fqdn</i></dt> 
<dd>Specify the IPA server to connect to. Overrides the default server in <i>/etc/ipa/default.conf</i>, does not fall back to SRV if server doesn´t reply. Requires fully-qualified domain name.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output. A second -v pretty-prints the JSON request and response. A third -v displays the HTTP request and response.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the IPA version and API version.</dd>
</dl> <h2>COMMANDS</h2>
<p>The principal function of the CLI is to execute administrative commands specified by the <i>COMMAND</i> argument. The majority of commands are executed remotely over XML-RPC on a IPA server listed in the configuration file (see FILES section of this manual page).</p>
<p>From the implementation perspective, the CLI distinguishes two types of commands - built-ins and plugin provided.</p>
<p>Built-in commands are static and are all available in all installations of IPA. There are two of them:</p>
<dl> 
<dt><b>console</b></dt> 
<dd>Start the IPA interactive Python console.</dd> 
<dt><b>help</b> [<i>TOPIC</i> | <i>COMMAND</i> | <b>topics</b> | <b>commands</b>]</dt> 
<dd>Display help for a command or topic. <p>The <b>help</b> command invokes the built-in documentation system. Without parameters a list of built-in commands and help topics is displayed. Help topics are generated from loaded IPA plugin modules. Executing <b>help</b> with the name of an available topic displays a help message provided by the corresponding plugin module and list of commands it contains.</p> </dd>
</dl>
<p>Plugin provided commands, as the name suggests, originate from IPA plugin modules. The available set may vary depending on your configuration and can be listed using the built-in <b>help</b> command (see above).</p>
<p>Most plugin provided commands are tied to a certain type of IPA object. IPA objects encompass common abstractions such as users (user identities/accounts), hosts (machine identities), services, password policies, etc. Commands associated with an object are easily identified thanks to the enforced naming convention; the command names are composed of two parts separated with a dash: the name of the corresponding IPA object type and the name of action performed on it. For example all commands used to manage user identities start with &quot;user-&quot; (e.g. user-add, user-del).</p>
<p>The following actions are available for most IPA object types:</p>
<dl> 
<dt><b>add</b> [<i>PRIMARYKEY</i>] [options]</dt> 
<dd>Create a new object.</dd> 
<dt><b>show</b> [<i>PRIMARYKEY</i>] [options]</dt> 
<dd>Display an existing object.</dd> 
<dt><b>mod</b> [<i>PRIMARYKEY</i>] [options]</dt> 
<dd>Modify an existing object.</dd> 
<dt><b>del</b> [<i>PRIMARYKEY</i>]</dt> 
<dd>Delete an existing object.</dd> 
<dt><b>find</b> [<i>CRITERIA</i>] [options]</dt> 
<dd>Search for existing objects.</dd>
</dl>
<p>The above types of commands except <b>find</b> take the objects primary key (e.g. user name for users) as their only positional argument unless there can be only one object of the given type. They can also take a number of options (some of which might be required in the case of <b>add</b>) that represent the objects attributes.</p>
<p><b>find</b> commands take an optional criteria string as their only positional argument. If present, all objects with an attribute that contains the criteria string are displayed. If an option representing an attribute is set, only object with the attribute exactly matching the specified value are displayed. Options with empty values are ignored. Without parameters all objects of the corresponding type are displayed.</p>
<p>For IPA objects with attributes that can contain references to other objects (e.g. groups), the following action are usually available:</p>
<dl> 
<dt><b>add-member</b> [<i>PRIMARYKEY</i>] [options]</dt> 
<dd>Add references to other objects.</dd> 
<dt><b>remove-member</b> [<i>PRIMARYKEY</i>] [options]</dt> 
<dd>Remove references to other objects.</dd>
</dl>
<p>The above types of commands take the objects primary key as their only positional argument unless there can be only one object of the given type. They also take a number of options that represent lists of other object primary keys. Each of these options represent one type of object.</p>
<p>For some types of objects, these commands might need to take more than one primary key. This applies to IPA objects organized in hierarchies where the parent object needs to be identified first. Parent primary keys are always aligned to the left (higher in the hierarchy = more to the left). For example the automount IPA plugin enables users to manage automount maps per location, as a result all automount commands take an automountlocation primary key as their first positional argument.</p>
<p>All commands that display objects have three special options for controlling output:</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>Display all attributes. Without this option only the most relevant attributes are displayed.</dd> 
<dt><b>--raw</b></dt> 
<dd>Display objects as they are stored in the backing store. Disables formatting and attribute labels.</dd> 
<dt><b>--rights</b></dt> 
<dd>Display effective rights on all attributes of the entry. You also have to specify <b>--all</b> for this to work. User rights are returned as Python dictionary where index is the name of an attribute and value is a unicode string composed (hence the u'xxxx' format) of letters specified below. Note that user rights are primarily used for internal purposes of CLI and WebUI. <p>r - read s - search w - write o - obliterate (delete) c - compare W - self-write O - self-obliterate</p>  </dd>
</dl> <h2>AUDIT AND LOGGING</h2>
<p>The IPA API logs audit messages to systemd journal about each command executed through IPA API on the IPA server. These messages can be found by grepping systemd journal with <b>journalctl -g IPA.API</b> command. The message includes following information:</p>
<p>May 21 11:31:33 master1.ipa1.test /usr/bin/ipa[247422]: [IPA.API] [autobind]: user_del: SUCCESS [ldap2_140328582446688] {&quot;uid&quot;: [&quot;foobar&quot;], &quot;continue&quot;: false, &quot;version&quot;: &quot;2.253&quot;}</p>

<dl> 
<dt><b>/usr/bin/ipa[247422]</b></dt> 
<dd>executable name and PID (`/mod_wsgi` for HTTP end-point)</dd> 
<dt><b>[IPA.API]</b></dt> 
<dd>marker to allow searches with <b>journalctl -g IPA.API</b></dd> 
<dt><b>username@REALM</b></dt> 
<dd>authenticated Kerberos principal or <b>[autobind]</b> marker for LDAP-based operations done as root</dd> 
<dt><b>user_del</b></dt> 
<dd>name of the command executed</dd> 
<dt><b>SUCCESS</b></dt> 
<dd>result of execution: <b>SUCCESS</b> or an exception name</dd> 
<dt><b>[ldap2_140328582446688]</b></dt> 
<dd>LDAP backend connection instance identifier. The identifier will be the same for all operations performed under the same request. This allows to identify operations which were executed using the same LDAP connection. For API operations that didn't result in LDAP access, there will be <b>[no_connection_id]</b> marker.</dd> 
<dt><b>{&quot;uid&quot;: [&quot;foobar&quot;], &quot;continue&quot;: false, &quot;version&quot;: &quot;2.253&quot;}</b></dt> 
<dd>a list of arguments and options passed to the IPA API command, provided in JSON format. Credentials are filtered out.  </dd>
</dl>
<p>All explicitly requested operations logged. Internal operations, initiated as part of execution of the explicitly requested IPA API calls, aren't logged. For HTTP end-point operations will be logged as performed by the '/mod_wsgi' executable binary. Remaining details can be inspected through the systemd journal as journald records execution context. See <a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a>(7) for details.</p>
<p>The details of the individual logged messages can be explained with the help of <b>journalctl -x</b> command, while full set of logged properties can be retrieved with <b>journalctl -o json-pretty</b>. See <a href="/docs/linux/man/1-journalctl/">journalctl</a>(1) for details on the systemd journal viewer.</p>
<p>For the sample message above, an explanation could be requested with <b>journalctl -x -g ldap2_140328582446688</b> where LDAP backend connection instance identifier can be used to uniquely fetch that individual message.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>ipa help commands</b></dt> 
<dd>Display a list of available commands</dd> 
<dt><b>ipa help topics</b></dt> 
<dd>Display a high-level list of help topics</dd> 
<dt><b>ipa help user</b></dt> 
<dd>Display documentation and list of commands in the &quot;user&quot; topic.</dd> 
<dt><b>ipa env</b></dt> 
<dd>List IPA environmental variables and their values.</dd> 
<dt><b>ipa user-add foo --first foo --last bar</b></dt> 
<dd>Create a new user with username &quot;foo&quot;, first name &quot;foo&quot; and last name &quot;bar&quot;.</dd> 
<dt><b>ipa group-add bar --desc &quot;this is an example group&quot;</b></dt> 
<dd>Create a new group with name &quot;bar&quot; and description &quot;this is an example group&quot;.</dd> 
<dt><b>ipa group-add-member bar --users=foo</b></dt> 
<dd>Add user &quot;foo&quot; to the group &quot;bar&quot;.</dd> 
<dt><b>ipa group-add-member bar --users={admin,foo}</b></dt> 
<dd>Add users &quot;admin&quot; and &quot;foo&quot; to the group &quot;bar&quot;. This approach depends on shell expansion feature.</dd> 
<dt><b>ipa user-show foo --raw</b></dt> 
<dd>Display user &quot;foo&quot; as (s)he is stored on the server.</dd> 
<dt><b>ipa group-show bar --all</b></dt> 
<dd>Display group &quot;bar&quot; and all of its attributes.</dd> 
<dt><b>ipa config-mod --maxusername 20</b></dt> 
<dd>Set maximum user name length to 20 characters.</dd> 
<dt><b>ipa user-find foo</b></dt> 
<dd>Search for all users with &quot;foo&quot; in either uid, first name, last name, full name, etc. A user with uid &quot;foobar&quot; would match the search criteria.</dd> 
<dt><b>ipa user-find foo --first bar</b></dt> 
<dd>Same as the previous example, except this time the users first name has to be exactly &quot;bar&quot;. A user with uid &quot;foobar&quot; and first name &quot;bar&quot; would match the search criteria.</dd> 
<dt><b>ipa user-find foo --first bar --last foo</b></dt> 
<dd>A user with uid &quot;foobar&quot;, first name &quot;bar&quot; and last name &quot;foo&quot; would match the search criteria.</dd> 
<dt><b>ipa user-find</b></dt> 
<dd>All users would match the search criteria (as there are none).</dd>
</dl> <h2>SERVERS</h2>
<p>The ipa client will determine which server to connect to in this order:</p>

<dl> 
<dt>1. The server configured in <b>/etc/ipa/default.conf</b> in the <i>xmlrpc_uri</i> directive.</dt> 
 
<dt>2. An unordered list of servers from the ldap DNS SRV records.</dt> 
 
<dt>If a kerberos error is raised by any of the requests then it will stop processing and display the error message.</dt> 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>IPA_CONFDIR</b></dt> 
<dd>Override path to confdir (default: <b>/etc/ipa</b>).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/ipa/default.conf</b></dt> 
<dd>IPA default configuration file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 if the command was successful</p>
<p>1 if an error occurred</p>
<p>2 if an entry is not found</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ipa-client-install/">ipa-client-install</a>(1), <a href="/docs/linux/man/1-ipa-compat-manage/">ipa-compat-manage</a>(1), ipactl(1), <a href="/docs/linux/man/1-ipa-dns-install/">ipa-dns-install</a>(1), <a href="/docs/linux/man/1-ipa-getcert/">ipa-getcert</a>(1), <a href="/docs/linux/man/1-ipa-getkeytab/">ipa-getkeytab</a>(1), <a href="/docs/linux/man/1-ipa-join/">ipa-join</a>(1), <a href="/docs/linux/man/1-ipa-ldap-updater/">ipa-ldap-updater</a>(1), <a href="/docs/linux/man/1-ipa-nis-manage/">ipa-nis-manage</a>(1), <a href="/docs/linux/man/1-ipa-replica-install/">ipa-replica-install</a>(1), <a href="/docs/linux/man/1-ipa-replica-manage/">ipa-replica-manage</a>(1), <a href="/docs/linux/man/1-ipa-replica-prepare/">ipa-replica-prepare</a>(1), <a href="/docs/linux/man/1-ipa-rmkeytab/">ipa-rmkeytab</a>(1), ipa-server-certinstall(2), <a href="/docs/linux/man/1-ipa-server-install/">ipa-server-install</a>(1), <a href="/docs/linux/man/1-ipa-server-upgrade/">ipa-server-upgrade</a>(1), <a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a>(7), <a href="/docs/linux/man/1-journalctl/">journalctl</a>(1)</p>
