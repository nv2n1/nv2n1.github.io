---

title: "sudoers(5)"
name: "sudoers"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sudoers/"
description: "sudoers – default sudo security policy plugin"
---

<p><code>sudoers</code> – default sudo security policy plugin</p> <h2>DESCRIPTION</h2>
<p>The <code>sudoers</code> policy plugin determines a user's <code>sudo</code> privileges. It is the default <code>sudo</code> policy plugin. The policy is driven by the /etc/sudoers file or, optionally, in LDAP. The policy format is described in detail in the SUDOERS FILE FORMAT section. For information on storing <code>sudoers</code> policy information in LDAP, see sudoers.ldap(5).</p> <h3>Configuring sudo.conf for sudoers</h3>
<p><code>sudo</code> consults the sudo.conf(5) file to determine which plugins to load. If no sudo.conf(5) file is present, or if it contains no <i>Plugin</i> lines, <code>sudoers</code> will be used for auditing, policy decisions and I/O logging. To explicitly configure sudo.conf(5) to use the <code>sudoers</code> plugin, the following configuration can be used.</p> <pre>Plugin sudoers_audit sudoers.so
Plugin sudoers_policy sudoers.so
Plugin sudoers_io sudoers.so</pre> <p>Starting with <code>sudo</code> 1.8.5, it is possible to specify optional arguments to the <code>sudoers</code> plugin in the sudo.conf(5) file. Plugin arguments, if any, should be listed after the path to the plugin (i.e., after sudoers.so). The arguments are only effective for the plugin that opens (and parses) the <i>sudoers</i> file.</p>
<p>For <code>sudo</code> version 1.9.1 and higher, this is the <i>sudoers_audit</i> plugin. For older versions, it is the <i>sudoers_policy</i> plugin. Multiple arguments may be specified, separated by white space. For example:</p> <pre>Plugin sudoers_audit sudoers.so sudoers_mode=0400 error_recovery=false</pre> <p>The following plugin arguments are supported:</p>
<dl> 
<dt>error_recovery=bool</dt> 
<dd>The <i>error_recovery</i> argument can be used to control whether <code>sudoers</code> should attempt to recover from syntax errors in the <i>sudoers</i> file. If set to <i>true</i> (the default), <code>sudoers</code> will try to recover from a syntax error by discarding the portion of the line that contains the error until the end of the line. A value of <i>false</i> will disable error recovery. Prior to version 1.9.3, no error recovery was performed.</dd> 
<dt>ignore_perms=bool</dt> 
<dd>The <i>ignore_perms</i> argument can be used to disable security checks when loading the <i>sudoers</i> file. If enabled, the <i>sudoers</i> file will be loaded regardless of the owner or file mode. This argument is intended to be used for testing purposes and should not be enabled on production systems.</dd> 
<dt>ldap_conf=pathname</dt> 
<dd>The <i>ldap_conf</i> argument can be used to override the default path to the ldap.conf file.</dd> 
<dt>ldap_secret=pathname</dt> 
<dd>The <i>ldap_secret</i> argument can be used to override the default path to the ldap.secret file.</dd> 
<dt>sudoers_file=pathname</dt> 
<dd>The <i>sudoers_file</i> argument can be used to override the default path to the <i>sudoers</i> file.</dd> 
<dt>sudoers_uid=user-ID</dt> 
<dd>The <i>sudoers_uid</i> argument can be used to override the default owner of the sudoers file. It should be specified as a numeric user-ID.</dd> 
<dt>sudoers_gid=group-ID</dt> 
<dd>The <i>sudoers_gid</i> argument can be used to override the default group of the sudoers file. It must be specified as a numeric group-ID (not a group name).</dd> 
<dt>sudoers_mode=mode</dt> 
<dd>The <i>sudoers_mode</i> argument can be used to override the default file mode for the sudoers file. It should be specified as an octal value.</dd>
</dl>
<p>For more information on configuring sudo.conf(5), refer to its manual.</p> <h3>User Authentication</h3>
<p>The <code>sudoers</code> security policy requires that most users authenticate themselves before they can use <code>sudo</code>. A password is not required if the invoking user is <b>root</b>, if the target user is the same as the invoking user, or if the policy has disabled authentication for the user or command. Unlike <a href="/docs/linux/man/1-su/">su</a>(1), when <code>sudoers</code> requires authentication, it validates the invoking user's credentials, not the target user's (or <b>root</b>'s) credentials. This can be changed via the <i>rootpw</i>, <i>targetpw</i> and <i>runaspw</i> flags, described later.</p>
<p>If a user who is not listed in the policy tries to run a command via <code>sudo</code>, mail is sent to the proper authorities. The address used for such mail is configurable via the <i>mailto</i> Defaults entry (described later) and defaults to <i>root</i>.</p>
<p>No mail will be sent if an unauthorized user tries to run <code>sudo</code> with the <code>-l</code> or <code>-v</code> option unless there is an authentication error and either the <i>mail_always</i> or <i>mail_badpass</i> flags are enabled. This allows users to determine for themselves whether or not they are allowed to use <code>sudo</code>. By default, all attempts to run <code>sudo</code> (successful or not) are logged, regardless of whether or not mail is sent.</p>
<p>If <code>sudo</code> is run by <b>root</b> and the <code>SUDO_USER</code> environment variable is set, the <code>sudoers</code> policy will use this value to determine who the actual user is. This can be used by a user to log commands through sudo even when a <b>root</b> shell has been invoked. It also allows the <code>-e</code> option to remain useful even when invoked via a sudo-run script or program. Note, however, that the <i>sudoers</i> file lookup is still done for <b>root</b>, not the user specified by <code>SUDO_USER</code>.</p>
<p><code>sudoers</code> uses per-user time stamp files for credential caching. Once a user has been authenticated, a record is written containing the user-ID that was used to authenticate, the terminal session ID, the start time of the session leader (or parent process) and a time stamp (using a monotonic clock if one is available). The user may then use <code>sudo</code> without a password for a short period of time (15 minutes unless overridden by the <i>timestamp_timeout</i> option). By default, <code>sudoers</code> uses a separate record for each terminal, which means that a user's login sessions are authenticated separately. The <i>timestamp_type</i> option can be used to select the type of time stamp record <code>sudoers</code> will use.</p>
<p>The <code>tsdump</code> utility, included with the sudo source distribution, can be used to display the contents of a time stamp file. See <a href="/docs/linux/man/5-sudoers_timestamp/">sudoers_timestamp</a>(5) for details of the time stamp file format.</p> <h3>Logging</h3>
<p>By default, <code>sudoers</code> logs both successful and unsuccessful attempts (as well as errors). The <i>log_allowed</i> and <i>log_denied</i> flags can be used to control this behavior. Messages can be logged to <a href="/docs/linux/man/3-syslog/">syslog</a>(3), a log file, or both. The default is to log to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) but this is configurable via the <i>syslog</i> and <i>logfile</i> settings. See EVENT LOGGING for a description of the log file format.</p>
<p><code>sudoers</code> is also capable of running a command in a pseudo-terminal and logging input and/or output. The standard input, standard output, and standard error can be logged even when not associated with a terminal. For more information about I/O logging, see the I/O LOGGING section.</p>
<p>Starting with version 1.9, the <i>log_servers</i> setting may be used to send event and I/O log data to a remote server running <code>sudo_logsrvd</code> or another service that implements the protocol described by sudo_logsrv.proto(5).</p> <h3>Command environment</h3>
<p>Since environment variables can influence program behavior, <code>sudoers</code> provides a means to restrict which variables from the user's environment are inherited by the command to be run. There are two distinct ways <code>sudoers</code> can deal with environment variables.</p>
<p>By default, the <i>env_reset</i> flag is enabled. This causes commands to be executed with a new, minimal environment. On AIX (and Linux systems without PAM), the environment is initialized with the contents of the /etc/environment file. The <code>HOME</code>, <code>MAIL</code>, <code>SHELL</code>, <code>LOGNAME</code> and <code>USER</code> environment variables are initialized based on the target user and the <code>SUDO_*</code> variables are set based on the invoking user. Additional variables, such as <code>DISPLAY</code>, <code>PATH</code> and <code>TERM</code>, are preserved from the invoking user's environment if permitted by the <i>env_check</i>, or <i>env_keep</i> options. A few environment variables are treated specially. If the <code>PATH</code> and <code>TERM</code> variables are not preserved from the user's environment, they will be set to default values. The <code>LOGNAME</code> and <code>USER</code> are handled as a single entity. If one of them is preserved (or removed) from the user's environment, the other will be as well. If <code>LOGNAME</code> and <code>USER</code> are to be preserved but only one of them is present in the user's environment, the other will be set to the same value. This avoids an inconsistent environment where one of the variables describing the user name is set to the invoking user and one is set to the target user. Environment variables with a value beginning with ‘<code>()</code>’ are removed unless both the name and value parts are matched by <i>env_keep</i> or <i>env_check</i>, as they may be interpreted as functions by the <b>bash</b> shell. Prior to version 1.8.11, such variables were always removed.</p>
<p>If, however, the <i>env_reset</i> flag is disabled, any variables not explicitly denied by the <i>env_check</i> and <i>env_delete</i> options are allowed and their values are inherited from the invoking process. Prior to version 1.8.21, environment variables with a value beginning with ‘<code>()</code>’ were always removed. Beginning with version 1.8.21, a pattern in <i>env_delete</i> is used to match <b>bash</b> shell functions instead. Since it is not possible to block all potentially dangerous environment variables, use of the default <i>env_reset</i> behavior is encouraged.</p>
<p>Environment variables specified by <i>env_check</i>, <i>env_delete</i>, or <i>env_keep</i> may include one or more ‘<code>*</code>’ characters which will match zero or more characters. No other wildcard characters are supported.</p>
<p>By default, environment variables are matched by name. However, if the pattern includes an equal sign (‘<code>=</code>’), both the variables name and value must match. For example, a <b>bash</b> shell function could be matched as follows:</p> <pre>env_keep += &quot;BASH_FUNC_my_func%%=()*&quot;</pre> <p>Without the ‘<code>=()*</code>’ suffix, this would not match, as <b>bash</b> shell functions are not preserved by default.</p>
<p>The complete list of environment variables that are preserved or removed, as modified by global Defaults parameters in <i>sudoers</i>, is displayed when <code>sudo</code> is run by <b>root</b> with the <code>-V</code> option. The list of environment variables to remove varies based on the operating system <code>sudo</code> is running on.</p>
<p>Other settings may influence the command environment:</p>
<ul> <li><code>sudoers</code> options such as <i>always_set_home</i>, <i>secure_path</i>, <i>set_logname</i>, <i>set_home</i>, and <i>setenv</i>.</li> <li>Command tags, such as <code>SETENV</code> and <code>NOSETENV</code>. Note that <code>SETENV</code> is implied if the command matched is <b>ALL</b>.</li> <li><code>sudo</code> options, such as <code>-E</code> and <code>-i</code>.</li>
</ul>
<p>On systems that support PAM where the <b>pam_env</b> module is enabled for <code>sudo</code>, variables in the PAM environment may be merged in to the environment. If a variable in the PAM environment is already present in the user's environment, the value will only be overridden if the variable was not preserved by <code>sudoers</code>. When <i>env_reset</i> is enabled, variables preserved from the invoking user's environment by the <i>env_keep</i> list take precedence over those in the PAM environment. When <i>env_reset</i> is disabled, variables present the invoking user's environment take precedence over those in the PAM environment unless they match a pattern in the <i>env_delete</i> list.</p>
<p>The dynamic linker on most operating systems will remove variables that can control dynamic linking from the environment of set-user-ID executables, including <code>sudo</code>. Depending on the operating system this may include <code>_RLD*</code>, <code>DYLD_*</code>, <code>LD_*</code>, <code>LDR_*</code>, <code>LIBPATH</code>, <code>SHLIB_PATH</code>, and others. These type of variables are removed from the environment before <code>sudo</code> even begins execution and, as such, it is not possible for <code>sudo</code> to preserve them.</p>
<p>As a special case, if the <code>-i</code> option (initial login) is specified, <code>sudoers</code> will initialize the environment regardless of the value of <i>env_reset</i>. The <code>DISPLAY</code>, <code>PATH</code> and <code>TERM</code> variables remain unchanged; <code>HOME</code>, <code>MAIL</code>, <code>SHELL</code>, <code>USER</code>, and <code>LOGNAME</code> are set based on the target user. On AIX (and Linux systems without PAM), the contents of /etc/environment are also included. All other environment variables are removed unless permitted by <i>env_keep</i> or <i>env_check</i>, described above.</p>
<p>Finally, the <i>restricted_env_file</i> and <i>env_file</i> files are applied, if present. The variables in <i>restricted_env_file</i> are applied first and are subject to the same restrictions as the invoking user's environment, as detailed above. The variables in <i>env_file</i> are applied last and are not subject to these restrictions. In both cases, variables present in the files will only be set to their specified values if they would not conflict with an existing environment variable.</p> <h2>SUDOERS FILE FORMAT</h2>
<p>The <i>sudoers</i> file is composed of two types of entries: aliases (basically variables) and user specifications (which specify who may run what).</p>
<p>When multiple entries match for a user, they are applied in order. Where there are multiple matches, the last match is used (which is not necessarily the most specific match).</p>
<p>The <i>sudoers</i> file grammar will be described below in Extended Backus-Naur Form (EBNF). Don't despair if you are unfamiliar with EBNF; it is fairly simple, and the definitions below are annotated.</p> <h3>Resource limits</h3>
<p>By default, <code>sudoers</code> uses the operating system's native method of setting resource limits for the target user. On Linux systems, resource limits are usually set by the pam_limits.so PAM module. On some BSD systems, the /etc/login.conf file specifies resource limits for the user. On AIX systems, resource limits are configured in the /etc/security/limits file. If there is no system mechanism to set per-user resource limits, the command will run with the same limits as the invoking user. The one exception to this is the core dump file size, which is set by <code>sudoers</code> to 0 by default. Disabling core dumps by default makes it possible to avoid potential security problems where the core file is treated as trusted input.</p>
<p>Resource limits may also be set in the <i>sudoers</i> file itself, in which case they override those set by the system. See the <i>rlimit_as</i>, <i>rlimit_core</i>, <i>rlimit_cpu</i>, <i>rlimit_data</i>, <i>rlimit_fsize</i>, <i>rlimit_locks</i>, <i>rlimit_memlock</i>, <i>rlimit_nofile</i>, <i>rlimit_nproc</i>, <i>rlimit_rss</i>, <i>rlimit_stack</i> options described below. Resource limits in <code>sudoers</code> may be specified in one of the following formats:</p>
<dl> 
<dt>“value”</dt> 
<dd>Both the soft and hard resource limits are set to the same value. The special value “infinity” can be used to indicate that the value is unlimited.</dd> 
<dt>“soft,hard”</dt> 
<dd>Two comma-separated values. The soft limit is set to the first value and the hard limit is set to the second. Both values must either be enclosed in a set of double quotes, or the comma must be escaped with a backslash (‘<code>\</code>’). The special value “infinity” may be used in place of either value.</dd> 
<dt>“default”</dt> 
<dd>The default resource limit for the user will be used. This may be a user-specific value (see above) or the value of the resource limit when <code>sudo</code> was invoked for systems that don't support per-user limits.</dd> 
<dt>“user”</dt> 
<dd>The invoking user's resource limits will be preserved when running the command.</dd>
</dl>
<p>For example, to restore the historic core dump file size behavior, a line like the following may be used.</p>

<p><code>Defaults rlimit_core=default</code></p>
<p>Resource limits in <code>sudoers</code> are only supported by version 1.8.7 or higher.</p> <h3>Quick guide to EBNF</h3>
<p>EBNF is a concise and exact way of describing the grammar of a language. Each EBNF definition is made up of <i>production rules</i>. For example:</p> <pre>symbol ::= definition | alternate1 | alternate2 ...</pre> <p>Each <i>production rule</i> references others and thus makes up a grammar for the language. EBNF also contains the following operators, which many readers will recognize from regular expressions. Do not, however, confuse them with “wildcard” characters, which have different meanings.</p>
<dl> 
<dt>?</dt> 
<dd>Means that the preceding symbol (or group of symbols) is optional. That is, it may appear once or not at all.</dd> 
<dt>*</dt> 
<dd>Means that the preceding symbol (or group of symbols) may appear zero or more times.</dd> 
<dt>+</dt> 
<dd>Means that the preceding symbol (or group of symbols) may appear one or more times.</dd>
</dl>
<p>Parentheses may be used to group symbols together. For clarity, we will use single quotes ('') to designate what is a verbatim character string (as opposed to a symbol name).</p> <h3>Aliases</h3>
<p>There are four kinds of aliases: <i>User_Alias</i>, <i>Runas_Alias</i>, <i>Host_Alias</i> and <i>Cmnd_Alias</i>. Beginning with <code>sudo</code> 1.9.0, <i>Cmd_Alias</i> may be used in place of <i>Cmnd_Alias</i> if desired.</p> <pre>Alias ::= 'User_Alias'  User_Alias_Spec (':' User_Alias_Spec)* |
          'Runas_Alias' Runas_Alias_Spec (':' Runas_Alias_Spec)* |
          'Host_Alias'  Host_Alias_Spec (':' Host_Alias_Spec)* |
          'Cmnd_Alias'  Cmnd_Alias_Spec (':' Cmnd_Alias_Spec)* |
          'Cmd_Alias'   Cmnd_Alias_Spec (':' Cmnd_Alias_Spec)*

User_Alias ::= NAME

User_Alias_Spec ::= User_Alias '=' User_List

Runas_Alias ::= NAME

Runas_Alias_Spec ::= Runas_Alias '=' Runas_List

Host_Alias ::= NAME

Host_Alias_Spec ::= Host_Alias '=' Host_List

Cmnd_Alias ::= NAME

Cmnd_Alias_Spec ::= Cmnd_Alias '=' Cmnd_List

NAME ::= [A–Z]([A–Z][0–9]_)*</pre> <p>Each <i>alias</i> definition is of the form</p> <pre>Alias_Type NAME = item1, item2, ...</pre> <p>where <i>Alias_Type</i> is one of <i>User_Alias</i>, <i>Runas_Alias</i>, <i>Host_Alias</i>, or <i>Cmnd_Alias</i>. A <code>NAME</code> is a string of uppercase letters, numbers, and underscore characters (‘<code>_</code>’). A <code>NAME</code> <b>must</b> start with an uppercase letter. It is possible to put several alias definitions of the same type on a single line, joined by a colon (‘<code>:</code>’). For example:</p> <pre>Alias_Type NAME = item1, item2, item3 : NAME = item4, item5</pre> <p>It is a syntax error to redefine an existing <i>alias</i>. It is possible to use the same name for <i>aliases</i> of different types, but this is not recommended.</p>
<p>The definitions of what constitutes a valid <i>alias</i> member follow.</p> <pre>User_List ::= User |
              User ',' User_List

User ::= '!'* user name |
         '!'* #user-ID |
         '!'* %group |
         '!'* %#group-ID |
         '!'* +netgroup |
         '!'* %:nonunix_group |
         '!'* %:#nonunix_gid |
         '!'* User_Alias</pre> <p>A <i>User_List</i> is made up of one or more user names, user-IDs (prefixed with ‘<code>#</code>’), system group names and IDs (prefixed with ‘<code>%</code>’ and ‘<code>%#</code>’ respectively), netgroups (prefixed with ‘<code>+</code>’), non-Unix group names and IDs (prefixed with ‘<code>%:</code>’ and ‘<code>%:#</code>’ respectively), and <i>User_Alias</i>es. Each list item may be prefixed with zero or more ‘<code>!</code>’ operators. An odd number of ‘<code>!</code>’ operators negate the value of the item; an even number just cancel each other out. User netgroups are matched using the user and domain members only; the host member is not used when matching.</p>
<p>A <i>user name</i>, <i>user-ID</i>, <i>group</i>, <i>group-ID</i>, <i>netgroup</i>, <i>nonunix_group</i> or <i>nonunix_gid</i> may be enclosed in double quotes to avoid the need for escaping special characters. Alternately, special characters may be specified in escaped hex mode, e.g., \x20 for space. When using double quotes, any prefix characters must be included inside the quotes.</p>
<p>The actual <i>nonunix_group</i> and <i>nonunix_gid</i> syntax depends on the underlying group provider plugin. For instance, the QAS AD plugin supports the following formats:</p>
<ul> <li>Group in the same domain: &quot;%:Group Name&quot;</li> <li>Group in any domain: &quot;%:Group Name@FULLY.QUALIFIED.DOMAIN&quot;</li> <li>Group SID: &quot;%:S-1-2-34-5678901234-5678901234-5678901234-567&quot;</li>
</ul>
<p>See GROUP PROVIDER PLUGINS for more information.</p>
<p>Quotes around group names are optional. Unquoted strings must use a backslash (‘<code>\</code>’) to escape spaces and special characters. See Other special characters and reserved words for a list of characters that need to be escaped.</p> <pre>Runas_List ::= Runas_Member |
               Runas_Member ',' Runas_List

Runas_Member ::= '!'* user name |
                 '!'* #user-ID |
                 '!'* %group |
                 '!'* %#group-ID |
                 '!'* %:nonunix_group |
                 '!'* %:#nonunix_gid |
                 '!'* +netgroup |
                 '!'* Runas_Alias |
                 '!'* ALL</pre> <p>A <i>Runas_List</i> is similar to a <i>User_List</i> except that instead of <i>User_Alias</i>es it can contain <i>Runas_Alias</i>es. User names and groups are matched as strings. In other words, two users (groups) with the same user (group) ID are considered to be distinct. If you wish to match all user names with the same user-ID (e.g., <b>root</b> and <b>toor</b>), you can use a user-ID instead of a name (#0 in the example given). The user-ID or group-ID specified in a <i>Runas_Member</i> need not be listed in the password or group database.</p> <pre>Host_List ::= Host |
              Host ',' Host_List

Host ::= '!'* host name |
         '!'* ip_addr |
         '!'* network(/netmask)? |
         '!'* +netgroup |
         '!'* Host_Alias |
         '!'* ALL</pre> <p>A <i>Host_List</i> is made up of one or more host names, IP addresses, network numbers, netgroups (prefixed with ‘<code>+</code>’), and other aliases. Again, the value of an item may be negated with the ‘<code>!</code>’ operator. Host netgroups are matched using the host (both qualified and unqualified) and domain members only; the user member is not used when matching. If you specify a network number without a netmask, <code>sudo</code> will query each of the local host's network interfaces and, if the network number corresponds to one of the hosts's network interfaces, will use the netmask of that interface. The netmask may be specified either in standard IP address notation (e.g., 255.255.255.0 or ffff:ffff:ffff:ffff::), or CIDR notation (number of bits, e.g., 24 or 64). A host name may include shell-style wildcards (see the Wildcards section below), but unless the <i>hostname</i> command on your machine returns the fully qualified host name, you'll need to use the <i>fqdn</i> flag for wildcards to be useful. <code>sudo</code> only inspects actual network interfaces; this means that IP address 127.0.0.1 (localhost) will never match. Also, the host name “localhost” will only match if that is the actual host name, which is usually only the case for non-networked systems.</p> <pre>digest ::= [A–Fa–f0–9]+ |
           [A–Za–z0–9\+/=]+

Digest_Spec ::= &quot;sha224&quot; ':' digest |
                &quot;sha256&quot; ':' digest |
                &quot;sha384&quot; ':' digest |
                &quot;sha512&quot; ':' digest

Digest_List ::= Digest_Spec |
                Digest_Spec ',' Digest_List

Cmnd_List ::= Cmnd |
              Cmnd ',' Cmnd_List

command name ::= regex |
                 file name

command ::= command name |
            command name args |
            command name regex |
            command name '&quot;&quot;' |
            ALL

Edit_Spec ::= &quot;sudoedit&quot; file name+ |
              &quot;sudoedit&quot; regex |
              &quot;sudoedit&quot;

List_Spec ::= &quot;list&quot;

Cmnd ::= Digest_List? '!'* command |
         '!'* directory |
         '!'* Edit_Spec |
         '!'* List_Spec |
         '!'* Cmnd_Alias</pre> <p>A <i>Cmnd_List</i> is a list of one or more commands, directories, or aliases. A command is a fully qualified file name, which may include shell-style wildcards (see the Wildcards section below), or a regular expression that starts with ‘<code>^</code>’ and ends with ‘<code>$</code>’ (see the Regular expressions section below). A directory is a fully qualified path name ending in a ‘<code>/</code>’. When you specify a directory in a <i>Cmnd_List</i>, the user will be able to run any file within that directory (but not in any sub-directories therein). If no command line arguments are specified, the user may run the command with any arguments they choose. Command line arguments can include wildcards or be a regular expression that starts with ‘<code>^</code>’ and ends with ‘<code>$</code>’. If the command line arguments consist of ‘<code>&quot;&quot;</code>’, the command may only be run with <i>no</i> arguments.</p>
<p>If a <i>Cmnd</i> has associated command line arguments, the arguments in the <i>Cmnd</i> must match those given by the user on the command line. If the arguments in a <i>Cmnd</i> begin with the ‘<code>^</code>’ character, they will be interpreted as a regular expression and matched accordingly. Otherwise, shell-style wildcards are used when matching. Unless a regular expression is specified, the following characters must be escaped with a ‘<code>\</code>’ if they are used in command arguments: ‘<code>,</code>’, ‘<code>:</code>’, ‘<code>=</code>’, ‘<code>\</code>’. To prevent arguments in a <i>Cmnd</i> that begin with a ‘<code>^</code>’ character from being interpreted as a regular expression, the ‘<code>^</code>’ must be escaped with a ‘<code>\</code>’.</p>
<p>There are two commands built into <code>sudo</code> itself: “list” and “sudoedit”. Unlike other commands, these two must be specified in the <i>sudoers</i> file <i>without</i> a leading path.</p>
<p>The “list” built-in can be used to permit a user to list another user's privileges with <code>sudo</code>'s <code>-U</code> option. For example, “sudo -l -U otheruser”. A user with the “list” privilege is able to list another user's privileges even if they don't have permission to run commands as that user. By default, only root or a user with the ability to run any command as either root or the specified <var>user</var> on the current host may use the <code>-U</code> option. No command line arguments may be specified with the “list” built-in.</p>
<p>The “sudoedit” built-in is used to permit a user to run <code>sudo</code> with the <code>-e</code> option (or as <code>sudoedit</code>). It may take command line arguments just as a normal command does. Unlike other commands, “sudoedit” is built into <code>sudo</code> itself and must be specified in the <i>sudoers</i> file <i>without</i> a leading path. If a leading path is present, for example /usr/bin/sudoedit, the path name will be silently converted to “sudoedit”. A fully-qualified path for <code>sudoedit</code> is treated as an error by <code>visudo</code>.</p>
<p>A <i>command</i> may be preceded by a <i>Digest_List</i>, a comma-separated list of one or more <i>Digest_Spec</i> entries. If a <i>Digest_List</i> is present, the command will only match successfully if it can be verified using one of the SHA-2 digests in the list. Starting with version 1.9.0, the <b>ALL</b> reserved word can be used in conjunction with a <i>Digest_List</i>. The following digest formats are supported: sha224, sha256, sha384, and sha512. The string may be specified in either hex or base64 format (base64 is more compact). There are several utilities capable of generating SHA-2 digests in hex format such as openssl, shasum, sha224sum, sha256sum, sha384sum, sha512sum.</p>
<p>For example, using openssl:</p> <pre>$ openssl dgst -sha224 /bin/ls
SHA224(/bin/ls)= 118187da8364d490b4a7debbf483004e8f3e053ec954309de2c41a25</pre> <p>It is also possible to use openssl to generate base64 output:</p> <pre>$ openssl dgst -binary -sha224 /bin/ls | openssl base64
EYGH2oNk1JC0p9679IMATo8+BT7JVDCd4sQaJQ==</pre> <p>Warning, if the user has write access to the command itself (directly or via a <code>sudo</code> command), it may be possible for the user to replace the command after the digest check has been performed but before the command is executed. A similar race condition exists on systems that lack the fexecve(2) system call when the directory in which the command is located is writable by the user. See the description of the <i>fdexec</i> setting for more information on how <code>sudo</code> executes commands that have an associated digest.</p>
<p>Command digests are only supported by version 1.8.7 or higher.</p> <h3>Defaults</h3>
<p>Certain configuration options may be changed from their default values at run-time via one or more <i>Default_Entry</i> lines. These may affect all users on any host (‘Defaults’), all users on a specific host (‘Defaults@host’), a specific user (‘Defaults:user’), a specific command (‘Defaults!cmnd’), or commands being run as a specific user (‘Defaults&gt;runasuser’).</p>
<p>White space is not permitted between ‘Defaults’ and the ‘<code>@</code>’, ‘<code>:</code>’, ‘<code>!</code>’, or ‘<code>&gt;</code>’ characters. While a comma-separated list may be used in place of a single value after the ‘<code>@</code>’, ‘<code>:</code>’, ‘<code>!</code>’, or ‘<code>&gt;</code>’ character, using an alias instead of a list is often improve readability. Per-command entries may not include command line arguments. If you need to specify arguments, define a <i>Cmnd_Alias</i> and reference that instead.</p> <pre>Default_Type ::= 'Defaults' |
                 'Defaults@' Host_List |
                 'Defaults:' User_List |
                 'Defaults!' Cmnd_List |
                 'Defaults&gt;' Runas_List

Default_Entry ::= Default_Type Parameter_List

Parameter_List ::= Parameter |
                   Parameter ',' Parameter_List

Parameter ::= Parameter '=' Value |
              Parameter '+=' Value |
              Parameter '-=' Value |
              '!'* Parameter</pre> <p>Parameters may be <b>flags</b>, <b>integer</b> values, <b>strings</b>, or <b>lists</b>. Flags are implicitly boolean and can be turned off via the ‘<code>!</code>’ operator. Some integer, string and list parameters may also be used in a boolean context to disable them. Values may be enclosed in double quotes (&quot;&quot;) when they contain multiple words. Special characters may be escaped with a backslash (‘<code>\</code>’).</p>
<p>To include a literal backslash character in a command line argument you must escape the backslash twice. For example, to match ‘<code>\n</code>’ as part of a command line argument, you must use ‘<code>\\\\n</code>’ in the <i>sudoers</i> file. This is due to there being two levels of escaping, one in the <i>sudoers</i> parser itself and another when command line arguments are matched by the <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) or <a href="/docs/linux/man/3-regexec/">regexec</a>(3) function.</p>
<p>Lists have two additional assignment operators, ‘<code>+=</code>’ and ‘<code>-=</code>’. These operators are used to add to and delete from a list respectively. It is not an error to use the ‘<code>-=</code>’ operator to remove an element that does not exist in a list.</p>
<p>In general Defaults settings are applied in order, later entries will override earlier ones. However, command-specific Defaults settings are applied later, once the command's path is known. In addition, the following Defaults settings must be applied before all others since they may affect subsequent entries: <i>fqdn</i>, <i>group_plugin</i>, <i>ignore_unknown_defaults</i>, <i>match_group_by_gid</i>, <i>runas_default</i>, <i>sudoers_locale</i>.</p>
<p>See SUDOERS OPTIONS for a list of supported Defaults parameters.</p> <h3>User specification</h3> <pre>User_Spec ::= User_List Host_List '=' Cmnd_Spec_List \
              (':' Host_List '=' Cmnd_Spec_List)*

Cmnd_Spec_List ::= Cmnd_Spec |
                   Cmnd_Spec ',' Cmnd_Spec_List

Cmnd_Spec ::= Runas_Spec? Option_Spec* (Tag_Spec ':')* Cmnd

Runas_Spec ::= '(' Runas_List? (':' Runas_List)? ')'

Option_Spec ::= (SELinux_Spec | Date_Spec | Timeout_Spec | Chdir_Spec | Chroot_Spec)

SELinux_Spec ::= ('ROLE=role' | 'TYPE=type')

AppArmor_Spec ::= 'APPARMOR_PROFILE=profile'

Date_Spec ::= ('NOTBEFORE=timestamp' | 'NOTAFTER=timestamp')

Timeout_Spec ::= 'TIMEOUT=timeout'

Chdir_Spec ::= 'CWD=directory'

Chroot_Spec ::= 'CHROOT=directory'

Tag_Spec ::= ('EXEC' | 'NOEXEC' | 'FOLLOW' | 'NOFOLLOW' |
              'LOG_INPUT' | 'NOLOG_INPUT' | 'LOG_OUTPUT' |
              'NOLOG_OUTPUT' | 'MAIL' | 'NOMAIL' | 'INTERCEPT' |
              'NOINTERCEPT' | 'PASSWD' | 'NOPASSWD' | 'SETENV' |
              'NOSETENV')</pre> <p>A <b>user specification</b> determines which commands a user may run (and as what user) on specified hosts. By default, commands are run as <b>root</b> (unless <i>runas_default</i> has been set to a different value) but this can also be changed on a per-command basis.</p>
<p>The basic structure of a user specification is “who where = (as_whom) what”. Let's break that down into its constituent parts:</p> <h3>Runas_Spec</h3>
<p>A <i>Runas_Spec</i> determines the user and/or the group that a command may be run as. A fully-specified <i>Runas_Spec</i> consists of two <i>Runas_List</i>s (as defined above) separated by a colon (‘<code>:</code>’) and enclosed in a set of parentheses. The first <i>Runas_List</i> indicates which users the command may be run as via the <code>-u</code> option. The second defines a list of groups that may be specified via the <code>-g</code> option (in addition to any of the target user's groups). If both <i>Runas_List</i>s are specified, the command may be run with any combination of users and groups listed in their respective <i>Runas_List</i>s. If only the first is specified, the command may be run as any user in the list and, optionally, with any group the target user belongs to. If the first <i>Runas_List</i> is empty but the second is specified, the command may be run as the invoking user with the group set to any listed in the <i>Runas_List</i>. If both <i>Runas_List</i>s are empty, the command may only be run as the invoking user and the group, if specified, must be one that the invoking user is a member of. If no <i>Runas_Spec</i> is specified, the command may only be run as the <i>runas_default</i> user (<b>root</b> by default) and the group, if specified, must be one that the <i>runas_default</i> user is a member of.</p>
<p>A <i>Runas_Spec</i> sets the default for the commands that follow it. What this means is that for the entry:</p> <pre>dgb	boulder = (operator) /bin/ls, /bin/kill, /usr/bin/lprm</pre> <p>The user <b>dgb</b> may run /bin/ls, /bin/kill, and /usr/bin/lprm on the host boulder—but only as <b>operator</b>. For example:</p> <pre>$ sudo -u operator /bin/ls</pre> <p>It is also possible to override a <i>Runas_Spec</i> later on in an entry. If we modify the entry like so:</p> <pre>dgb	boulder = (operator) /bin/ls, (root) /bin/kill, /usr/bin/lprm</pre> <p>Then user <b>dgb</b> is now allowed to run /bin/ls as <b>operator</b>, but /bin/kill and /usr/bin/lprm as <b>root</b>.</p>
<p>We can extend this to allow <b>dgb</b> to run /bin/ls with either the user or group set to <b>operator</b>:</p> <pre>dgb	boulder = (operator : operator) /bin/ls, (root) /bin/kill,\
	/usr/bin/lprm</pre> <p>While the group portion of the <i>Runas_Spec</i> permits the user to run as command with that group, it does not force the user to do so. If no group is specified on the command line, the command will run with the group listed in the target user's password database entry. The following would all be permitted by the sudoers entry above:</p> <pre>$ sudo -u operator /bin/ls
$ sudo -u operator -g operator /bin/ls
$ sudo -g operator /bin/ls</pre> <p>In the following example, user <b>tcm</b> may run commands that access a modem device file with the dialer group.</p> <pre>tcm	boulder = (:dialer) /usr/bin/tip, /usr/bin/cu,\
	/usr/local/bin/minicom</pre> <p>In this example only the group will be set, the command still runs as user <b>tcm</b>. For example:</p> <pre>$ sudo -g dialer /usr/bin/cu</pre> <p>Multiple users and groups may be present in a <i>Runas_Spec</i>, in which case the user may select any combination of users and groups via the <code>-u</code> and <code>-g</code> options. In this example:</p> <pre>alan	ALL = (root, bin : operator, system) ALL</pre> <p>user <b>alan</b> may run any command as either user <b>root</b> or <b>bin</b>, optionally setting the group to operator or system.</p> <h3>Option_Spec</h3>
<p>A <i>Cmnd</i> may have zero or more options associated with it. Options may consist of SELinux roles and/or types, AppArmor profiles, start and/or end dates and command timeouts. Once an option is set for a <i>Cmnd</i>, subsequent <i>Cmnd</i>s in the <i>Cmnd_Spec_List</i>, inherit that option unless it is overridden by another option. Option names are reserved words in <i>sudoers</i>. This means that none of the valid option names (see below) can be used when declaring an alias.</p> <h3>SELinux_Spec</h3>
<p>On systems with SELinux support, <i>sudoers</i> file entries may optionally have an SELinux role and/or type associated with a command. This can be used to implement a form of role-based access control (RBAC). If a role or type is specified with the command it will override any default values specified in <i>sudoers</i>. A role or type specified on the command line, however, will supersede the values in <i>sudoers</i>.</p> <h3>AppArmor_Spec</h3>
<p>On systems supporting AppArmor, <i>sudoers</i> file entries may optionally specify an AppArmor profile that should be used to confine a command. If an AppArmor profile is specified with the command, it will override any default values specified in <i>sudoers</i>. Appropriate profile transition rules must be defined to support the profile change specified for a user.</p>
<p>AppArmor profiles can be specified in any way that complies with the rules of aa_change_profile(2). For instance, in the following <i>sudoers</i> entry</p> <pre>alice	ALL = (root)	APPARMOR_PROFILE=my-profile	ALL</pre> <p>the user <b>alice</b> may run any command as <b>root</b> under confinement by the profile ‘<code>my-profile</code>’. You can also stack profiles, or allow a user to run commands unconfined by any profile. For example:</p> <pre>bob	ALL = (root)	APPARMOR_PROFILE=foo//&amp;bar	/usr/bin/vi
cathy	ALL = (root)	APPARMOR_PROFILE=unconfined	/bin/ls</pre> <p>These <i>sudoers</i> entries allow user <b>bob</b> to run /usr/bin/vi as <b>root</b> under the stacked profiles ‘<code>foo</code>’ and ‘<code>bar</code>’, and user <b>cathy</b> to run /bin/ls without any confinement at all.</p> <h3>Date_Spec</h3>
<p><code>sudoers</code> rules can be specified with a start and end date via the <code>NOTBEFORE</code> and <code>NOTAFTER</code> settings. The time stamp must be specified in “Generalized Time” as defined by RFC 4517. The format is effectively ‘<code>yyyymmddHHMMSSZ</code>’ where the minutes and seconds are optional. The ‘<code>Z</code>’ suffix indicates that the time stamp is in Coordinated Universal Time (UTC). It is also possible to specify a timezone offset from UTC in hours and minutes instead of a ‘<code>Z</code>’. For example, ‘<code>-0500</code>’ would correspond to Eastern Standard time in the US. As an extension, if no ‘<code>Z</code>’ or timezone offset is specified, local time will be used.</p>
<p>The following are all valid time stamps:</p> <pre>20170214083000Z
2017021408Z
20160315220000-0500
20151201235900</pre> <h3>Timeout_Spec</h3>
<p>A command may have a timeout associated with it. If the timeout expires before the command has exited, the command will be terminated. The timeout may be specified in combinations of days, hours, minutes, and seconds with a single-letter case-insensitive suffix that indicates the unit of time. For example, a timeout of 7 days, 8 hours, 30 minutes, and 10 seconds would be written as ‘<code>7d8h30m10s</code>’. If a number is specified without a unit, seconds are assumed. Any of the days, minutes, hours, or seconds may be omitted. The order must be from largest to smallest unit and a unit may not be specified more than once.</p>
<p>The following are all <i>valid</i> timeout values: ‘<code>7d8h30m10s</code>’, ‘<code>14d</code>’, ‘<code>8h30m</code>’, ‘<code>600s</code>’, ‘<code>3600</code>’. The following are <i>invalid</i> timeout values: ‘<code>12m2w1d</code>’, ‘<code>30s10m4h</code>’, ‘<code>1d2d3h</code>’.</p>
<p>This setting is only supported by version 1.8.20 or higher.</p> <h3>Chdir_Spec</h3>
<p>The working directory that the command will be run in can be specified using the <code>CWD</code> setting. The <var>directory</var> must be a fully-qualified path name beginning with a ‘/’ or ‘~’ character, or the special value “*”. A value of “*” indicates that the user may specify the working directory by running <code>sudo</code> with the <code>-D</code> option. By default, commands are run from the invoking user's current working directory, unless the <code>-i</code> option is given. Path names of the form ~user/path/name are interpreted as being relative to the named user's home directory. If the user name is omitted, the path will be relative to the runas user's home directory.</p>
<p>This setting is only supported by version 1.9.3 or higher.</p> <h3>Chroot_Spec</h3>
<p>Support for setting the root directory is deprecated and will be removed in a future version of <code>sudo</code>.</p>
<p>The root directory that the command will be run in can be specified using the <code>CHROOT</code> setting. The <var>directory</var> must be a fully-qualified path name beginning with a ‘/’ or ‘~’ character, or the special value “*”. A value of “*” indicates that the user may specify the root directory by running <code>sudo</code> with the <code>-R</code> option. This setting can be used to run the command in a <a href="/docs/linux/man/2-chroot/">chroot</a>(2) “sandbox” similar to the <a href="/docs/linux/man/8-chroot/">chroot</a>(8) utility. Path names of the form ~user/path/name are interpreted as being relative to the named user's home directory. If the user name is omitted, the path will be relative to the runas user's home directory.</p>
<p>This setting is only supported by version 1.9.3 or higher.</p> <h3>Tag_Spec</h3>
<p>A command may have zero or more tags associated with it. The following tag values are supported: <code>EXEC</code>, <code>NOEXEC</code>, <code>FOLLOW</code>, <code>NOFOLLOW</code>, <code>LOG_INPUT</code>, <code>NOLOG_INPUT</code>, <code>LOG_OUTPUT</code>, <code>NOLOG_OUTPUT</code>, <code>MAIL</code>, <code>NOMAIL</code>, <code>INTERCEPT</code>, <code>NOINTERCEPT</code>, <code>PASSWD</code>, <code>NOPASSWD</code>, <code>SETENV</code>, and <code>NOSETENV</code>. Once a tag is set on a <i>Cmnd</i>, subsequent <i>Cmnd</i>s in the <i>Cmnd_Spec_List</i>, inherit the tag unless it is overridden by the opposite tag (in other words, <code>PASSWD</code> overrides <code>NOPASSWD</code> and <code>NOEXEC</code> overrides <code>EXEC</code>).</p>
<dl> 
<dt><code>EXEC</code> and <code>NOEXEC</code></dt> 
<dd> <p>If <code>sudo</code> has been compiled with <i>noexec</i> support and the underlying operating system supports it, the <code>NOEXEC</code> tag can be used to prevent a dynamically-linked executable from running further commands itself.</p> <p>In the following example, user <b>aaron</b> may run /usr/bin/more and /usr/bin/vi on the host shanty, but shell escapes will be disabled.</p> <pre>aaron	shanty = NOEXEC: /usr/bin/more, /usr/bin/vi</pre> <p>See the Preventing shell escapes section below for more details on how <code>NOEXEC</code> works and whether or not it will work on your system.</p> </dd> 
<dt><code>FOLLOW</code> and <code>NOFOLLOW</code></dt> 
<dd> <p>Starting with version 1.8.15, <code>sudoedit</code> will not open a file that is a symbolic link unless the <i>sudoedit_follow</i> flag is enabled. The <code>FOLLOW</code> and <code>NOFOLLOW</code> tags override the value of <i>sudoedit_follow</i> and can be used to permit (or deny) the editing of symbolic links on a per-command basis. These tags are only effective for the <i>sudoedit</i> command and are ignored for all other commands.</p> </dd> 
<dt><code>LOG_INPUT</code> and <code>NOLOG_INPUT</code></dt> 
<dd> <p>These tags override the value of the <i>log_input</i> flag on a per-command basis. For more information, see I/O LOGGING.</p> </dd> 
<dt><code>LOG_OUTPUT</code> and <code>NOLOG_OUTPUT</code></dt> 
<dd> <p>These tags override the value of the <i>log_output</i> flag on a per-command basis. For more information, see I/O LOGGING.</p> </dd> 
<dt><code>MAIL</code> and <code>NOMAIL</code></dt> 
<dd> <p>These tags provide fine-grained control over whether mail will be sent when a user runs a command by overriding the value of the <i>mail_all_cmnds</i> flag on a per-command basis. They have no effect when <code>sudo</code> is run with the <code>-l</code> or <code>-v</code> options. A <code>NOMAIL</code> tag will also override the <i>mail_always</i> and <i>mail_no_perms</i> options. For more information, see the descriptions of <i>mail_all_cmnds</i>, <i>mail_always</i>, and <i>mail_no_perms</i> in the SUDOERS OPTIONS section below.</p> </dd> 
<dt><code>PASSWD</code> and <code>NOPASSWD</code></dt> 
<dd> <p>By default, <code>sudo</code> requires that a user authenticate before running a command. This behavior can be modified via the <code>NOPASSWD</code> tag. Like a <i>Runas_Spec</i>, the <code>NOPASSWD</code> tag sets a default for the commands that follow it in the <i>Cmnd_Spec_List</i>. Conversely, the <code>PASSWD</code> tag can be used to reverse things. For example:</p> <pre>ray	rushmore = NOPASSWD: /bin/kill, /bin/ls, /usr/bin/lprm</pre> <p>would allow the user <b>ray</b> to run /bin/kill, /bin/ls, and /usr/bin/lprm as <b>root</b> on the machine “rushmore” without authenticating himself. If we only want <b>ray</b> to be able to run /bin/kill without a password the entry would be:</p> <pre>ray	rushmore = NOPASSWD: /bin/kill, PASSWD: /bin/ls, /usr/bin/lprm</pre> <p>Note, however, that the <code>PASSWD</code> tag has no effect on users who are in the group specified by the <i>exempt_group</i> setting.</p> <p>By default, if the <code>NOPASSWD</code> tag is applied to any of a user's entries for the current host, the user will be able to run ‘<code>sudo -l</code>’ without a password. Additionally, a user may only run ‘<code>sudo -v</code>’ without a password if all of the user's entries for the current host have the <code>NOPASSWD</code> tag. This behavior may be overridden via the <i>verifypw</i> and <i>listpw</i> options.</p> </dd> 
<dt><code>SETENV</code> and <code>NOSETENV</code></dt> 
<dd> <p>These tags override the value of the <i>setenv</i> flag on a per-command basis. If <code>SETENV</code> has been set for a command, the user may disable the <i>env_reset</i> flag from the command line via the <code>-E</code> option. Additionally, environment variables set on the command line are not subject to the restrictions imposed by <i>env_check</i>, <i>env_delete</i>, or <i>env_keep</i>. As such, only trusted users should be allowed to set variables in this manner. If the command matched is <b>ALL</b>, the <code>SETENV</code> tag is implied for that command; this default may be overridden by use of the <code>NOSETENV</code> tag.</p> </dd> 
<dt><code>INTERCEPT</code> and <code>NOINTERCEPT</code></dt> 
<dd> <p>If <code>sudo</code> has been compiled with <i>intercept</i> support and the underlying operating system supports it, the <code>INTERCEPT</code> tag can be used to cause programs spawned by a command to be validated against <i>sudoers</i> and logged just like they would be if run through <code>sudo</code> directly. This is useful in conjunction with commands that allow shell escapes such as editors, shells, and paginators. There is additional overhead due to the policy check that may add latency when running commands such as shell scripts that execute a large number of sub-commands. For interactive commands, such as a shell or editor, the overhead is not usually noticeable.</p> <p>In the following example, user <b>chuck</b> may run any command on the machine “research” in intercept mode.</p> <pre>chuck	research = INTERCEPT: ALL</pre> <p>See the Preventing shell escapes section below for more details on how <code>INTERCEPT</code> works and whether or not it will work on your system.</p> </dd>
</dl> <h3>Wildcards</h3>
<p><code>sudo</code> allows shell-style <i>wildcards</i> (aka meta or glob characters) to be used in host names, path names, and command line arguments in the <i>sudoers</i> file. Wildcard matching is done via the <a href="/docs/linux/man/3-glob/">glob</a>(3) and <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) functions as specified by IEEE Std 1003.1 (“POSIX.1”).</p>
<dl> 
<dt>*</dt> 
<dd>Matches any set of zero or more characters (including white space).</dd> 
<dt>?</dt> 
<dd>Matches any single character (including white space).</dd> 
<dt>[...]</dt> 
<dd>Matches any character in the specified range.</dd> 
<dt>[!...]</dt> 
<dd>Matches any character <i>not</i> in the specified range.</dd> 
<dt>\x</dt> 
<dd>For any character ‘x’, evaluates to ‘x’. This is used to escape special characters such as: ‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’, and ‘<code>]</code>’.</dd>
</dl>

<p>These are not regular expressions.</p><p>Unlike a regular expression there is no way to match one or more characters within a range.</p><p>Character classes may be used if your system's <a href="/docs/linux/man/3-glob/">glob</a>(3) and <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) functions support them. However, because the ‘<code>:</code>’ character has special meaning in <i>sudoers</i>, it must be escaped. For example:</p> <pre>/bin/ls [[\:alpha\:]]*</pre> <p>Would match any file name beginning with a letter.</p>
<p>A forward slash (‘<code>/</code>’) will <i>not</i> be matched by wildcards used in the file name portion of the command. This is to make a path like:</p> <pre>/usr/bin/*</pre> <p>match /usr/bin/who but not /usr/bin/X11/xterm.</p>
<p>When matching the command line arguments, however, a slash <i>does</i> get matched by wildcards since command line arguments may contain arbitrary strings and not just path names.</p>

<p>Wildcards in command line arguments should be used with care.</p><p><br/>
Wildcards can match any character, including white space. In most cases, it is safer to use a regular expression to match command line arguments. For more information, see Wildcards in command arguments below.</p><h3>Exceptions to wildcard rules</h3>
<p>The following exceptions apply to the above rules:</p>
<dl> 
<dt>&quot;&quot;</dt> 
<dd>If the empty string ‘<code>&quot;&quot;</code>’ is the only command line argument in the <i>sudoers</i> file entry it means that command is not allowed to be run with <i>any</i> arguments.</dd> 
<dt>sudoedit</dt> 
<dd>Command line arguments to the <i>sudoedit</i> built-in command should always be path names, so a forward slash (‘<code>/</code>’) will not be matched by a wildcard.</dd>
</dl> <h3>Regular expressions</h3>
<p>Starting with version 1.9.10, it is possible to use regular expressions for path names and command line arguments. Regular expressions are more expressive than shell-style <i>wildcards</i> and are usually safer because they provide a greater degree of control when matching. The type of regular expressions supported by <code>sudoers</code> are POSIX extended regular expressions, similar to those used by the <a href="/docs/linux/man/1-egrep/">egrep</a>(1) utility. They are usually documented in the <a href="/docs/linux/man/7-regex/">regex</a>(7) or <a href="/docs/linux/man/7-re_format/">re_format</a>(7) manual, depending on the system. As an extension, if the regular expression begins with “(?i)”, it will be matched in a case-insensitive manner.</p>
<p>In <i>sudoers</i>, regular expressions must start with a ‘<code>^</code>’ character and end with a ‘<code>$</code>’. This makes it explicit what is, or is not, a regular expression. Either the path name, the command line arguments or both may be regular expressions. Because the path name and arguments are matched separately, it is even possible to use wildcards for the path name and regular expressions for the arguments. It is not possible to use a single regular expression to match both the command and its arguments. Regular expressions in <i>sudoers</i> are limited to 1024 characters.</p>
<p>There is no need to escape <i>sudoers</i> special characters in a regular expression other than the pound sign (‘<code>#</code>’).</p>
<p>In the following example, user <b>john</b> can run the <a href="/docs/linux/man/1-passwd/">passwd</a>(1) command as <b>root</b> on any host but is not allowed to change <b>root</b>'s password. This kind of rule is impossible to express safely using wildcards.</p> <pre>john	ALL = /usr/bin/passwd ^[a-zA-Z0-9_]+$,\
              !/usr/bin/passwd root</pre> <p>It is also possible to use a regular expression in conjunction with <code>sudoedit</code> rules. The following rule would give user bob the ability to edit the /etc/motd, /etc/issue, and /etc/hosts files only.</p> <pre>bob    ALL = sudoedit ^/etc/(motd|issue|hosts)$</pre> <p>Regular expressions may also be used to match the command itself. In this example, a regular expression is used to allow user <b>sid</b> to run the /usr/sbin/groupadd, /usr/sbin/groupmod, /usr/sbin/groupdel, /usr/sbin/useradd, /usr/sbin/usermod, and /usr/sbin/userdel commands as <b>root</b>.</p> <pre>sid    ALL = ^/usr/sbin/(group|user)(add|mod|del)$</pre> <p>One disadvantage of using a regular expression to match the command name is that it is not possible to match relative paths such as ./useradd or ../sbin/useradd. This has security implications when a regular expression is used for the command name in conjunction with the negation operator, ‘<code>!</code>’, as such rules can be trivially bypassed. Because of this, using a negated regular expression for the command name is <b>strongly discouraged</b>. This does not apply to negated commands that only use a regular expression to match the command arguments. See Regular expressions in command names below for more information.</p> <h3>Including other files from within sudoers</h3>
<p>It is possible to include other <i>sudoers</i> files from within the <i>sudoers</i> file currently being parsed using the <i>@include</i> and <i>@includedir</i> directives. For compatibility with sudo versions prior to 1.9.1, <i>#include</i> and <i>#includedir</i> are also accepted.</p>
<p>An include file can be used, for example, to keep a site-wide <i>sudoers</i> file in addition to a local, per-machine file. For the sake of this example the site-wide <i>sudoers</i> file will be /etc/sudoers and the per-machine one will be /etc/sudoers.local. To include /etc/sudoers.local from within /etc/sudoers one would use the following line in /etc/sudoers:</p> <pre>@include /etc/sudoers.local</pre> <p>When <code>sudo</code> reaches this line it will suspend processing of the current file (/etc/sudoers) and switch to /etc/sudoers.local. Upon reaching the end of /etc/sudoers.local, the rest of /etc/sudoers will be processed. Files that are included may themselves include other files. A hard limit of 128 nested include files is enforced to prevent include file loops.</p>
<p>Starting with version 1.9.1, the path to the include file may contain white space if it is escaped with a backslash (‘<code>\</code>’). Alternately, the entire path may be enclosed in double quotes (&quot;&quot;), in which case no escaping is necessary. To include a literal backslash in the path, ‘<code>\\</code>’ should be used.</p>
<p>If the path to the include file is not fully-qualified (does not begin with a ‘<code>/</code>’), it must be located in the same directory as the sudoers file it was included from. For example, if /etc/sudoers contains the line:</p> <pre>@include sudoers.local</pre> <p>the file that will be included is /etc/sudoers.local.</p>
<p>The file name may also include the ‘<code>%h</code>’ escape, signifying the short form of the host name. In other words, if the machine's host name is “xerxes”, then</p> <pre>@include /etc/sudoers.%h</pre> <p>will cause <code>sudo</code> to include the file /etc/sudoers.xerxes. Any path name separator characters (‘<code>/</code>’) present in the host name will be replaced with an underbar (‘<code>_</code>’) during expansion.</p>
<p>The <i>@includedir</i> directive can be used to create a sudoers.d directory that the system package manager can drop <i>sudoers</i> file rules into as part of package installation. For example, given:</p> <pre>@includedir /etc/sudoers.d</pre> <p><code>sudo</code> will suspend processing of the current file and read each file in /etc/sudoers.d, skipping file names that end in ‘<code>~</code>’ or contain a ‘<code>.</code>’ character to avoid causing problems with package manager or editor temporary/backup files.</p>
<p>Files are parsed in sorted lexical order. That is, /etc/sudoers.d/01_first will be parsed before /etc/sudoers.d/10_second. Be aware that because the sorting is lexical, not numeric, /etc/sudoers.d/1_whoops would be loaded <i>after</i> /etc/sudoers.d/10_second. Using a consistent number of leading zeroes in the file names can be used to avoid such problems. After parsing the files in the directory, control returns to the file that contained the <i>@includedir</i> directive.</p>
<p>Unlike files included via <i>@include</i>, <code>visudo</code> will not edit the files in a <i>@includedir</i> directory unless one of them contains a syntax error. It is still possible to run <code>visudo</code> with the <code>-f</code> flag to edit the files directly, but this will not catch the redefinition of an <i>alias</i> that is also present in a different file.</p> <h3>Other special characters and reserved words</h3>
<p>The pound sign (‘<code>#</code>’) is used to indicate a comment (unless it is part of a #include directive or unless it occurs in the context of a user name and is followed by one or more digits, in which case it is treated as a user-ID). Both the comment character and any text after it, up to the end of the line, are ignored.</p>
<p>The reserved word <b>ALL</b> is a built-in <i>alias</i> that always causes a match to succeed. It can be used wherever one might otherwise use a <i>Cmnd_Alias</i>, <i>User_Alias</i>, <i>Runas_Alias</i>, or <i>Host_Alias</i>. Attempting to define an <i>alias</i> named <b>ALL</b> will result in a syntax error. Using <b>ALL</b> can be dangerous since in a command context, it allows the user to run <i>any</i> command on the system.</p>
<p>The following option names permitted in an <i>Option_Spec</i> are also considered reserved words: <code>CHROOT</code>, <code>ROLE</code>, <code>TYPE</code>, <code>TIMEOUT</code>, <code>CWD</code>, <code>NOTBEFORE</code> and <code>NOTAFTER</code>. Attempting to define an <i>alias</i> with the same name as one of the options will result in a syntax error.</p>
<p>An exclamation point (‘<code>!</code>’) can be used as a logical <i>not</i> operator in a list or <i>alias</i> as well as in front of a <i>Cmnd</i>. This allows one to exclude certain values. For the ‘<code>!</code>’ operator to be effective, there must be something for it to exclude. For example, to match all users except for <b>root</b> one would use:</p> <pre>ALL, !root</pre> <p>If the <b>ALL</b>, is omitted, as in:</p> <pre>!root</pre> <p>it would explicitly deny <b>root</b> but not match any other users. This is different from a true “negation” operator.</p>
<p>Note, however, that using a ‘<code>!</code>’ in conjunction with the built-in <b>ALL</b> alias to allow a user to run “all but a few” commands rarely works as intended (see SECURITY NOTES below).</p>
<p>Long lines can be continued with a backslash (‘<code>\</code>’) as the last character on the line.</p>
<p>White space between elements in a list as well as special syntactic characters in a <i>User Specification</i> (‘<code>=</code>’, ‘<code>:</code>’, ‘<code>(</code>’, ‘<code>)</code>’) is optional.</p>
<p>The following characters must be escaped with a backslash (‘<code>\</code>’) when used as part of a word (e.g., a user name or host name): ‘<code>!</code>’, ‘<code>=</code>’, ‘<code>:</code>’, ‘<code>,</code>’, ‘<code>(</code>’, ‘<code>)</code>’, ‘<code>\</code>’.</p> <h2>SUDOERS OPTIONS</h2>
<p><code>sudo</code>'s behavior can be modified by <i>Default_Entry</i> lines, as explained earlier. A list of all supported Defaults parameters, grouped by type, are listed below.</p>
<p><b>Boolean Flags</b>:</p>
<dl> 
<dt>always_query_group_plugin</dt> 
<dd>If a <i>group_plugin</i> is configured, use it to resolve groups of the form ‘<code>%group</code>’ as long as there is not also a system group of the same name. Normally, only groups of the form ‘<code>%:group</code>’ are passed to the <i>group_plugin</i>. This flag is <i>off</i> by default.</dd> 
<dt>always_set_home</dt> 
<dd>If enabled, <code>sudo</code> will set the <code>HOME</code> environment variable to the home directory of the target user (which is the <i>runas_default</i> user unless the <code>-u</code> option is used). This flag is largely obsolete and has no effect unless the <i>env_reset</i> flag has been disabled or <code>HOME</code> is present in the <i>env_keep</i> list, both of which are strongly discouraged. This flag is <i>off</i> by default.</dd> 
<dt>authenticate</dt> 
<dd>If set, users must authenticate themselves via a password (or other means of authentication) before they may run commands. This default may be overridden via the <code>PASSWD</code> and <code>NOPASSWD</code> tags. This flag is <i>on</i> by default.</dd> 
<dt>case_insensitive_group</dt> 
<dd>If enabled, group names in <i>sudoers</i> will be matched in a case insensitive manner. This may be necessary when users are stored in LDAP or AD. This flag is <i>on</i> by default.</dd> 
<dt>case_insensitive_user</dt> 
<dd>If enabled, user names in <i>sudoers</i> will be matched in a case insensitive manner. This may be necessary when groups are stored in LDAP or AD. This flag is <i>on</i> by default.</dd> 
<dt>closefrom_override</dt> 
<dd>If set, the user may use the <code>-C</code> option which overrides the default starting point at which <code>sudo</code> begins closing open file descriptors. This flag is <i>off</i> by default.</dd> 
<dt>compress_io</dt> 
<dd>If set, and <code>sudo</code> is configured to log a command's input or output, the I/O logs will be compressed using <b>zlib</b>. This flag is <i>on</i> by default when <code>sudo</code> is compiled with <b>zlib</b> support.</dd> 
<dt>exec_background</dt> 
<dd>By default, <code>sudo</code> runs a command as the foreground process as long as <code>sudo</code> itself is running in the foreground. When the <i>exec_background</i> flag is enabled and the command is being run in a pseudo-terminal (due to I/O logging or the <i>use_pty</i> flag), the command will be run as a background process. Attempts to read from the controlling terminal (or to change terminal settings) will result in the command being suspended with the <code>SIGTTIN</code> signal (or <code>SIGTTOU</code> in the case of terminal settings). If this happens when <code>sudo</code> is a foreground process, the command will be granted the controlling terminal and resumed in the foreground with no user intervention required. The advantage of initially running the command in the background is that <code>sudo</code> need not read from the terminal unless the command explicitly requests it. Otherwise, any terminal input must be passed to the command, whether it has required it or not (the kernel buffers terminals so it is not possible to tell whether the command really wants the input). This is different from historic <i>sudo</i> behavior or when the command is not being run in a pseudo-terminal. <p>For this to work seamlessly, the operating system must support the automatic restarting of system calls. Unfortunately, not all operating systems do this by default, and even those that do may have bugs. For example, macOS fails to restart the <a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a>(3) and <a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a>(3) functions (this is a bug in macOS). Furthermore, because this behavior depends on the command stopping with the <code>SIGTTIN</code> or <code>SIGTTOU</code> signals, programs that catch these signals and suspend themselves with a different signal (usually <code>SIGTOP</code>) will not be automatically foregrounded. Some versions of the linux <a href="/docs/linux/man/1-su/">su</a>(1) command behave this way. This flag is <i>off</i> by default.</p> <p>This setting is only supported by version 1.8.7 or higher. It has no effect unless I/O logging is enabled or the <i>use_pty</i> flag is enabled.</p> </dd> 
<dt>env_editor</dt> 
<dd>If set, <code>visudo</code> will use the value of the <code>SUDO_EDITOR</code>, <code>VISUAL</code> or <code>EDITOR</code> environment variables before falling back on the default editor list. <code>visudo</code> is typically run as <b>root</b> so this flag may allow a user with <code>visudo</code> privileges to run arbitrary commands as <b>root</b> without logging. An alternative is to place a colon-separated list of “safe” editors int the <i>editor</i> setting. <code>visudo</code> will then only use <code>SUDO_EDITOR</code>, <code>VISUAL</code> or <code>EDITOR</code> if they match a value specified in <i>editor</i>. If the <i>env_reset</i> flag is enabled, the <code>SUDO_EDITOR</code>, <code>VISUAL</code> and/or <code>EDITOR</code> environment variables must be present in the <i>env_keep</i> list for the <i>env_editor</i> flag to function when <code>visudo</code> is invoked via <code>sudo</code>. This flag is <i>on</i> by default.</dd> 
<dt>env_reset</dt> 
<dd>If set, <code>sudo</code> will run the command in a minimal environment containing the <code>TERM</code>, <code>PATH</code>, <code>HOME</code>, <code>MAIL</code>, <code>SHELL</code>, <code>LOGNAME</code>, <code>USER</code> and <code>SUDO_*</code> variables. Any variables in the caller's environment or in the file specified by the <i>restricted_env_file</i> setting that match the <i>env_keep</i> and <i>env_check</i> lists are then added, followed by any variables present in the file specified by the <i>env_file</i> setting (if any). The contents of the <i>env_keep</i> and <i>env_check</i> lists, as modified by global Defaults parameters in <i>sudoers</i>, are displayed when <code>sudo</code> is run by <b>root</b> with the <code>-V</code> option. If the <i>secure_path</i> setting is enabled, its value will be used for the <code>PATH</code> environment variable. This flag is <i>on</i> by default.</dd> 
<dt>fast_glob</dt> 
<dd>Normally, <code>sudo</code> uses the <a href="/docs/linux/man/3-glob/">glob</a>(3) function to do shell-style globbing when matching path names. However, since it accesses the file system, <a href="/docs/linux/man/3-glob/">glob</a>(3) can take a long time to complete for some patterns, especially when the pattern references a network file system that is mounted on demand (auto mounted). The <i>fast_glob</i> flag causes <code>sudo</code> to use the <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) function, which does not access the file system to do its matching. The disadvantage of <i>fast_glob</i> is that it is unable to match relative paths such as ./ls or ../bin/ls. This has security implications when path names that include globbing characters are used with the negation operator, ‘<code>!</code>’, as such rules can be trivially bypassed. As such, this flag should not be used when the <i>sudoers</i> file contains rules that contain negated path names which include globbing characters. This flag is <i>off</i> by default.</dd> 
<dt>log_passwords</dt> 
<dd>Most programs that require a user's password will disable echo before reading the password to avoid displaying the plaintext password on the screen. However, if terminal input is being logged (see I/O LOGGING), the password will still be present in the I/O log. If the <i>log_passwords</i> option is disabled, <code>sudoers</code> will attempt to prevent passwords from being logged. It does this by using the regular expressions in <i>passprompt_regex</i> to match a password prompt in the terminal output buffer. When a match is found, input characters in the I/O log will be replaced with ‘<code>*</code>’ until either a line feed or carriage return is found in the terminal input or a new terminal output buffer is received. If, however, a program displays characters as the user types (such as <code>sudo</code> when <i>pwfeedback</i> is set), only the first character of the password will be replaced in the I/O log. This option has no effect unless <i>log_input</i> or <i>log_ttyin</i> are also set. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.9.10 or higher.</p> </dd> 
<dt>fqdn</dt> 
<dd>Set this flag if you want to put fully qualified host names in the <i>sudoers</i> file when the local host name (as returned by the ‘<code>hostname</code>’ command) does not contain the domain name. In other words, instead of myhost you would use myhost.mydomain.edu. You may still use the short form if you wish (and even mix the two). This flag is only effective when the “canonical” host name, as returned by the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) or <a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3) function, is a fully-qualified domain name. This is usually the case when the system is configured to use DNS for host name resolution. <p>If the system is configured to use the /etc/hosts file in preference to DNS, the “canonical” host name may not be fully-qualified. The order that sources are queried for host name resolution is usually specified in the /etc/nsswitch.conf, /etc/netsvc.conf, /etc/host.conf, or, in some cases, /etc/resolv.conf file. In the /etc/hosts file, the first host name of the entry is considered to be the “canonical” name; subsequent names are aliases that are not used by <code>sudoers</code>. For example, the following hosts file line for the machine “xyzzy” has the fully-qualified domain name as the “canonical” host name, and the short version as an alias.</p>  <p><code>192.168.1.1 xyzzy.sudo.ws xyzzy</code></p> <p>If the machine's hosts file entry is not formatted properly, the <i>fqdn</i> flag will not be effective if it is queried before DNS.</p> <p>Beware that when using DNS for host name resolution, turning on <i>fqdn</i> requires <code>sudoers</code> to make DNS lookups which renders <code>sudo</code> unusable if DNS stops working (for example if the machine is disconnected from the network). Just like with the hosts file, you must use the “canonical” name as DNS knows it. That is, you may not use a host alias (CNAME entry) due to performance issues and the fact that there is no way to get all aliases from DNS.</p> <p>This flag is <i>on</i> by default.</p> </dd> 
<dt>ignore_audit_errors</dt> 
<dd>Allow commands to be run even if <code>sudoers</code> cannot write to the audit log. If enabled, an audit log write failure is not treated as a fatal error. If disabled, a command may only be run after the audit event is successfully written. This flag is only effective on systems for which <code>sudoers</code> supports audit logging, including FreeBSD, Linux, macOS, and Solaris. This flag is <i>on</i> by default.</dd> 
<dt>ignore_dot</dt> 
<dd>If set, <code>sudo</code> will ignore &quot;.&quot; or &quot;&quot; (both denoting the current directory) in the <code>PATH</code> environment variable; the <code>PATH</code> itself is not modified. This flag is <i>on</i> by default.</dd> 
<dt>ignore_iolog_errors</dt> 
<dd>Allow commands to be run even if <code>sudoers</code> cannot write to the I/O log (local or remote). If enabled, an I/O log write failure is not treated as a fatal error. If disabled, the command will be terminated if the I/O log cannot be written to. This flag is <i>off</i> by default.</dd> 
<dt>ignore_logfile_errors</dt> 
<dd>Allow commands to be run even if <code>sudoers</code> cannot write to the log file. If enabled, a log file write failure is not treated as a fatal error. If disabled, a command may only be run after the log file entry is successfully written. This flag only has an effect when <code>sudoers</code> is configured to use file-based logging via the <i>logfile</i> setting. This flag is <i>on</i> by default.</dd> 
<dt>ignore_local_sudoers</dt> 
<dd>If set via LDAP, parsing of /etc/sudoers will be skipped. This is intended for sites that wish to prevent the usage of local sudoers files so that only LDAP is used. This thwarts the efforts of rogue operators who would attempt to add roles to /etc/sudoers. When this flag is enabled, /etc/sudoers does not even need to exist. Since this flag tells <code>sudo</code> how to behave when no specific LDAP entries have been matched, this sudoOption is only meaningful for the ‘<code>cn=defaults</code>’ section. This flag is <i>off</i> by default.</dd> 
<dt>ignore_unknown_defaults</dt> 
<dd>If set, <code>sudo</code> will not produce a warning if it encounters an unknown Defaults entry in the <i>sudoers</i> file or an unknown sudoOption in LDAP. This flag is <i>off</i> by default.</dd> 
<dt>insults</dt> 
<dd>If set, <code>sudo</code> will insult users when they enter an incorrect password. This flag is <i>off</i> by default.</dd> 
<dt>log_allowed</dt> 
<dd>If set, <code>sudoers</code> will log commands allowed by the policy to the system audit log (where supported) as well as to syslog and/or a log file. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.8.29 or higher.</p> </dd> 
<dt>log_denied</dt> 
<dd>If set, <code>sudoers</code> will log commands denied by the policy to the system audit log (where supported) as well as to syslog and/or a log file. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.8.29 or higher.</p> </dd> 
<dt>log_exit_status</dt> 
<dd>If set, <code>sudoers</code> will log the exit value of commands that are run to syslog and/or a log file. If a command was terminated by a signal, the signal name is logged as well. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.9.8 or higher.</p> </dd> 
<dt>log_host</dt> 
<dd>If set, the host name will be included in log entries written to the file configured by the <i>logfile</i> setting. This flag is <i>off</i> by default.</dd> 
<dt>log_input</dt> 
<dd>If set, <code>sudo</code> will run the command in a pseudo-terminal (if <code>sudo</code> was run from a terminal) and log all user input. If the standard input is not connected to the user's terminal, due to I/O redirection or because the command is part of a pipeline, that input is also logged. For more information about I/O logging, see the I/O LOGGING section. This flag is <i>off</i> by default.</dd> 
<dt>log_output</dt> 
<dd>If set, <code>sudo</code> will run the command in a pseudo-terminal (if <code>sudo</code> was run from a terminal) and log all output that is sent to the user's terminal, the standard output or the standard error. If the standard output or standard error is not connected to the user's terminal, due to I/O redirection or because the command is part of a pipeline, that output is also logged. For more information about I/O logging, see the I/O LOGGING section. This flag is <i>off</i> by default.</dd> 
<dt>log_server_keepalive</dt> 
<dd>If set, <code>sudo</code> will enable the TCP keepalive socket option on the connection to the log server. This enables the periodic transmission of keepalive messages to the server. If the server does not respond to a message, the connection will be closed and the running command will be terminated unless the <i>ignore_iolog_errors</i> flag (I/O logging enabled) or the <i>ignore_log_errors</i> flag (I/O logging disabled) is set. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>log_server_verify</dt> 
<dd>If set, the server certificate received during the TLS handshake must be valid and it must contain either the server name (from <i>log_servers</i>) or its IP address. If either of these conditions is not met, the TLS handshake will fail. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>log_stderr</dt> 
<dd>If set, <code>sudo</code> will log the standard error if it is not connected to the user's terminal. This can be used to log output to a pipe or redirected to a file. This flag is <i>off</i> by default but is enabled when either the <i>log_output</i> flag or the <code>LOG_OUTPUT</code> command tag is set.</dd> 
<dt>log_stdin</dt> 
<dd>If set, <code>sudo</code> will log the standard input if it is not connected to the user's terminal. This can be used to log input from a pipe or redirected from a file. This flag is <i>off</i> by default but is enabled when either the <i>log_input</i> flag or the <code>LOG_INPUT</code> command tag is set.</dd> 
<dt>log_stdout</dt> 
<dd>If set, <code>sudo</code> will log the standard output if it is not connected to the user's terminal. This can be used to log output to a pipe or redirected to a file. This flag is <i>off</i> by default but is enabled when either the <i>log_output</i> flag or the <code>LOG_OUTPUT</code> command tag is set.</dd> 
<dt>log_subcmds</dt> 
<dd>If set, <code>sudoers</code> will log when a command spawns a child process and executes a program using the <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/3-execl/">execl</a>(3), <a href="/docs/linux/man/3-execle/">execle</a>(3), <a href="/docs/linux/man/3-execlp/">execlp</a>(3), <a href="/docs/linux/man/3-execv/">execv</a>(3), <a href="/docs/linux/man/3-execvp/">execvp</a>(3), <a href="/docs/linux/man/3-execvpe/">execvpe</a>(3), or <a href="/docs/linux/man/3-system/">system</a>(3) library functions. For example, if a shell is run by <code>sudo</code>, the individual commands run via the shell will be logged. This flag is <i>off</i> by default. <p>The <i>log_subcmds</i> flag uses the same underlying mechanism as the <i>intercept</i> setting. Some commands may not work properly when <i>log_subcmds</i> is enabled, due to the way it intercepts sub-commands. See Preventing shell escapes for more information on what systems support this option and its limitations. This setting is only supported by version 1.9.8 or higher and is incompatible with SELinux RBAC support unless the system supports <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filter mode.</p> </dd> 
<dt>log_ttyin</dt> 
<dd>If set, <code>sudo</code> will run the command in a pseudo-terminal and log user keystrokes sent to the user's terminal, if one is present. This flag is <i>off</i> by default but is enabled when either the <i>log_input</i> flag or the <code>LOG_INPUT</code> command tag is set. If no terminal is present, for example when running a remote command using <a href="/docs/linux/man/1-ssh/">ssh</a>(1), this flag will have no effect.</dd> 
<dt>log_ttyout</dt> 
<dd>If set, <code>sudo</code> will run the command in a pseudo-terminal and log all output displayed on the user's terminal, if one is present. This flag is <i>off</i> by default but is enabled when either the <i>log_output</i> flag or the <code>LOG_OUTPUT</code> command tag is set. If no terminal is present, for example when running a remote command using <a href="/docs/linux/man/1-ssh/">ssh</a>(1), this flag will have no effect.</dd> 
<dt>log_year</dt> 
<dd>If set, the four-digit year will be logged in the (non-syslog) <code>sudo</code> log file. This flag is <i>off</i> by default.</dd> 
<dt>long_otp_prompt</dt> 
<dd>When validating with a One Time Password (OTP) scheme such as <b>S/Key</b> or <b>OPIE</b>, a two-line prompt is used to make it easier to cut and paste the challenge to a local window. It's not as pretty as the default but some people find it more convenient. This flag is <i>off</i> by default.</dd> 
<dt>mail_all_cmnds</dt> 
<dd>Send mail to the <i>mailto</i> user every time a user attempts to run a command via <code>sudo</code> (this includes <code>sudoedit</code>). No mail will be sent if the user runs <code>sudo</code> with the <code>-l</code> or <code>-v</code> option unless there is an authentication error and the <i>mail_badpass</i> flag is also set. This flag is <i>off</i> by default.</dd> 
<dt>mail_always</dt> 
<dd>Send mail to the <i>mailto</i> user every time a user runs <code>sudo</code>. This flag is <i>off</i> by default.</dd> 
<dt>mail_badpass</dt> 
<dd>Send mail to the <i>mailto</i> user if the user running <code>sudo</code> does not enter the correct password. If the command the user is attempting to run is not permitted by <code>sudoers</code> and one of the <i>mail_all_cmnds</i>, <i>mail_always</i>, <i>mail_no_host</i>, <i>mail_no_perms</i> or <i>mail_no_user</i> flags are set, this flag will have no effect. This flag is <i>off</i> by default.</dd> 
<dt>mail_no_host</dt> 
<dd>If set, mail will be sent to the <i>mailto</i> user if the invoking user exists in the <i>sudoers</i> file, but is not allowed to run commands on the current host. This flag is <i>off</i> by default.</dd> 
<dt>mail_no_perms</dt> 
<dd>If set, mail will be sent to the <i>mailto</i> user if the invoking user is allowed to use <code>sudo</code> but the command they are trying is not listed in their <i>sudoers</i> file entry or is explicitly denied. This flag is <i>off</i> by default.</dd> 
<dt>mail_no_user</dt> 
<dd>If set, mail will be sent to the <i>mailto</i> user if the invoking user is not in the <i>sudoers</i> file. This flag is <i>on</i> by default.</dd> 
<dt>match_group_by_gid</dt> 
<dd>By default, <code>sudoers</code> will look up each group the user is a member of by group-ID to determine the group name (this is only done once). The resulting list of the user's group names is used when matching groups listed in the <i>sudoers</i> file. This works well on systems where the number of groups listed in the <i>sudoers</i> file is larger than the number of groups a typical user belongs to. On systems where group lookups are slow, where users may belong to a large number of groups, or where the number of groups listed in the <i>sudoers</i> file is relatively small, it may be prohibitively expensive and running commands via <code>sudo</code> may take longer than normal. On such systems it may be faster to use the <i>match_group_by_gid</i> flag to avoid resolving the user's group-IDs to group names. In this case, <code>sudoers</code> must look up any group name listed in the <i>sudoers</i> file and use the group-ID instead of the group name when determining whether the user is a member of the group. <p>If <i>match_group_by_gid</i> is enabled, group database lookups performed by <code>sudoers</code> will be keyed by group name as opposed to group-ID. On systems where there are multiple sources for the group database, it is possible to have conflicting group names or group-IDs in the local /etc/group file and the remote group database. On such systems, enabling or disabling <i>match_group_by_gid</i> can be used to choose whether group database queries are performed by name (enabled) or ID (disabled), which may aid in working around group entry conflicts.</p> <p>The <i>match_group_by_gid</i> flag has no effect when <i>sudoers</i> data is stored in LDAP. This flag is <i>off</i> by default.</p> <p>This setting is only supported by version 1.8.18 or higher.</p> </dd> 
<dt>intercept</dt> 
<dd>If set, all commands run via <code>sudo</code> will behave as if the <code>INTERCEPT</code> tag has been set, unless overridden by an <code>NOINTERCEPT</code> tag. Some commands may not work properly when <i>intercept</i> is enabled, due to the way it intercept sub-commands. See the description of <code>INTERCEPT and NOINTERCEPT</code> above as well as the Preventing shell escapes section at the end of this manual. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.9.8 or higher and is incompatible with SELinux RBAC support unless the system supports <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filter mode.</p> </dd> 
<dt>intercept_allow_setid</dt> 
<dd>On most systems, the dynamic loader will ignore <code>LD_PRELOAD</code> (or the equivalent) when running set-user-ID and set-group-ID programs, effectively disabling intercept mode. To prevent this from happening, <code>sudoers</code> will not permit a set-user-ID or set-group-ID program to be run in intercept mode unless <i>intercept_allow_setid</i> is enable. This flag has no effect unless the <i>intercept</i> flag is enabled or the <code>INTERCEPT</code> tag has been set for the command. This flag is <i>on</i> by default when the <i>intercept_type</i> option is set to <i>trace</i>, otherwise it default to <i>off</i>. <p>This setting is only supported by version 1.9.8 or higher.</p> </dd> 
<dt>intercept_authenticate</dt> 
<dd>If set, commands run by an intercepted process must be authenticated when the user's time stamp is not current. For example, if a shell is run with <i>intercept</i> enabled, as soon as the invoking user's time stamp is out of date, subsequent commands will need to be authenticated. This flag has no effect unless the <i>intercept</i> flag is enabled or the <code>INTERCEPT</code> tag has been set for the command. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.9.8 or higher.</p> </dd> 
<dt>intercept_verify</dt> 
<dd>If set, <code>sudo</code> will attempt to verify that a command run in intercept mode has the expected path name, command line arguments and environment. <p>The process will be stopped after <a href="/docs/linux/man/2-execve/">execve</a>(2) has completed but before the new command has had a chance to run. To verify the command, <code>sudo</code> will read the command's path from /proc/PID/exe, the command line arguments and environment from the process's memory, and compare them against the arguments that were passed to <a href="/docs/linux/man/2-execve/">execve</a>(2). In the event of a mismatch, the command will be sent a <code>SIGKILL</code> signal and terminated.</p> <p>This can help prevent a time of check versus time of use issue with intercept mode where the <a href="/docs/linux/man/2-execve/">execve</a>(2) arguments could be altered after the <code>sudoers</code> policy check. The checks can only be performed if the <a href="/docs/linux/man/5-proc/">proc</a>(5) file system is available. This flag has no effect unless the <i>intercept</i> flag is enabled or the <code>INTERCEPT</code> tag has been set for the command and the <i>intercept_type</i> option is set to <i>trace</i>.</p> <p>This setting is incompatible with programs that change their root directory via <a href="/docs/linux/man/2-chroot/">chroot</a>(2). If a program changes its root directory, path names will no longer match those seen by the <code>sudo</code> parent process and sub-commands will be terminated before they have a chance to run. This flag is <i>on</i> by default.</p> <p>This setting is only supported by version 1.9.12 or higher.</p> </dd> 
<dt>netgroup_tuple</dt> 
<dd>If set, netgroup lookups will be performed using the full netgroup tuple: host name, user name, and domain (if one is set). Historically, <code>sudo</code> only matched the user name and domain for netgroups used in a <i>User_List</i> and only matched the host name and domain for netgroups used in a <i>Host_List</i>. This flag is <i>off</i> by default.</dd> 
<dt>noexec</dt> 
<dd>If set, all commands run via <code>sudo</code> will behave as if the <code>NOEXEC</code> tag has been set, unless overridden by an <code>EXEC</code> tag. See the description of <code>EXEC and NOEXEC</code> above as well as the Preventing shell escapes section at the end of this manual. This flag is <i>off</i> by default.</dd> 
<dt>noninteractive_auth</dt> 
<dd>If set, authentication will be attempted even in non-interactive mode (when <code>sudo</code>'s <code>-n</code> option is specified). This allows authentication methods that don't require user interaction to succeed. Authentication methods that require input from the user's terminal will still fail. If disabled, authentication will not be attempted in non-interactive mode. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.9.10 or higher.</p> </dd> 
<dt>pam_acct_mgmt</dt> 
<dd>On systems that use PAM for authentication, <code>sudo</code> will perform PAM account validation for the invoking user by default. The actual checks performed depend on which PAM modules are configured. If enabled, account validation will be performed regardless of whether or not a password is required. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.8.28 or higher.</p> </dd> 
<dt>pam_rhost</dt> 
<dd>On systems that use PAM for authentication, <code>sudo</code> will set the PAM remote host value to the name of the local host when the <i>pam_rhost</i> flag is enabled. On Linux systems, enabling <i>pam_rhost</i> may result in DNS lookups of the local host name when PAM is initialized. On Solaris versions prior to Solaris 8, <i>pam_rhost</i> must be enabled if <i>pam_ruser</i> is also enabled to avoid a crash in the Solaris PAM implementation. <p>This flag is <i>off</i> by default on systems other than Solaris.</p> <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>pam_ruser</dt> 
<dd>On systems that use PAM for authentication, <code>sudo</code> will set the PAM remote user value to the name of the user that invoked sudo when the <i>pam_ruser</i> flag is enabled. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>pam_session</dt> 
<dd>On systems that use PAM for authentication, <code>sudo</code> will create a new PAM session for the command to be run in. Unless <code>sudo</code> is given the <code>-i</code> or <code>-s</code> options, PAM session modules are run with the “silent” flag enabled. This prevents last login information from being displayed for every command on some systems. Disabling <i>pam_session</i> may be needed on older PAM implementations or on operating systems where opening a PAM session changes the utmp or wtmp files. If PAM session support is disabled, resource limits may not be updated for the command being run. If <i>pam_session</i>, <i>pam_setcred</i>, and <i>use_pty</i> are disabled, <i>log_servers</i> has not been set and I/O logging has not been configured, <code>sudo</code> will execute the command directly instead of running it as a child process. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.8.7 or higher.</p> </dd> 
<dt>pam_setcred</dt> 
<dd>On systems that use PAM for authentication, <code>sudo</code> will attempt to establish credentials for the target user by default, if supported by the underlying authentication system. One example of a credential is a Kerberos ticket. If <i>pam_session</i>, <i>pam_setcred</i>, and <i>use_pty</i> are disabled, <i>log_servers</i> has not been set and I/O logging has not been configured, <code>sudo</code> will execute the command directly instead of running it as a child process. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.8.8 or higher.</p> </dd> 
<dt>pam_silent</dt> 
<dd>If set, PAM authentication will be performed in silent mode. This prevents PAM authentication modules from generating output. In some cases, this may suppress important information about why authentication failed. For example, PAM modules such as <i>pam_faillock</i> will only display a warning if <i>pam_silent</i> is disabled. This flag is <i>on</i> by default. <p>This setting is only supported by version 1.9.16 or higher.</p> </dd> 
<dt>passprompt_override</dt> 
<dd>If set, the prompt specified by <i>passprompt</i> or the <code>SUDO_PROMPT</code> environment variable will always be used and will replace the prompt provided by a PAM module or other authentication method. This flag is <i>off</i> by default.</dd> 
<dt>path_info</dt> 
<dd>Normally, <code>sudo</code> will tell the user when a command could not be found in their <code>PATH</code> environment variable. Some sites may wish to disable this as it could be used to gather information on the location of executables that the normal user does not have access to. The disadvantage is that if the executable is simply not in the user's <code>PATH</code>, <code>sudo</code> will tell the user that they are not allowed to run it, which can be confusing. This flag is <i>on</i> by default.</dd> 
<dt>preserve_groups</dt> 
<dd>By default, <code>sudo</code> will initialize the group vector to the list of groups the target user is in. When <i>preserve_groups</i> is set, the user's existing group vector is left unaltered. The real and effective group-IDs, however, are still set to match the target user. This flag is <i>off</i> by default.</dd> 
<dt>pwfeedback</dt> 
<dd>By default, <code>sudo</code> reads the password like most other Unix programs, by turning off echo until the user hits the return (or enter) key. Some users become confused by this as it appears to them that <code>sudo</code> has hung at this point. When <i>pwfeedback</i> is set, <code>sudo</code> will provide visual feedback when the user presses a key. This does have a security impact as an onlooker may be able to determine the length of the password being entered. This flag is <i>off</i> by default.</dd> 
<dt>requiretty</dt> 
<dd>If set, <code>sudo</code> will only run when the user is logged in to a real tty. When this flag is set, <code>sudo</code> can only be run from a login session and not via other means such as <a href="/docs/linux/man/8-cron/">cron</a>(8) or cgi-bin scripts. This flag is <i>off</i> by default.</dd> 
<dt>root_sudo</dt> 
<dd>If set, <b>root</b> is allowed to run <code>sudo</code> too. Disabling this prevents users from “chaining” <code>sudo</code> commands to get a <b>root</b> shell by doing something like ‘<code>sudo sudo /bin/sh</code>’. Note, however, that turning off <i>root_sudo</i> will also prevent <b>root</b> from running <code>sudoedit</code>. Disabling <i>root_sudo</i> provides no real additional security; it exists purely for historical reasons. This flag is <i>on</i> by default.</dd> 
<dt>rootpw</dt> 
<dd>If set, <code>sudo</code> will prompt for the <b>root</b> password instead of the password of the invoking user when running a command or editing a file. This flag is <i>off</i> by default.</dd> 
<dt>runas_allow_unknown_id</dt> 
<dd>If enabled, allow matching of runas user and group IDs that are not present in the password or group databases. In addition to explicitly matching unknown user or group IDs in a <i>Runas_List</i>, this option also allows the <b>ALL</b> alias to match unknown IDs. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.30 or higher. Older versions of <code>sudo</code> always allowed matching of unknown user and group IDs.</p> </dd> 
<dt>runas_check_shell</dt> 
<dd>If enabled, <code>sudo</code> will only run commands as a user whose shell appears in the /etc/shells file, even if the invoking user's <i>Runas_List</i> would otherwise permit it. If no /etc/shells file is present, a system-dependent list of built-in default shells is used. On many operating systems, system users such as “bin”, do not have a valid shell and this flag can be used to prevent commands from being run as those users. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.30 or higher.</p> </dd> 
<dt>runaspw</dt> 
<dd>If set, <code>sudo</code> will prompt for the password of the user defined by the <i>runas_default</i> option (defaults to <b>root</b>) instead of the password of the invoking user when running a command or editing a file. This flag is <i>off</i> by default.</dd> 
<dt>selinux</dt> 
<dd>If enabled, the user may specify an SELinux role and/or type to use when running the command, as permitted by the SELinux policy. If SELinux is disabled on the system, this flag has no effect. This flag is <i>on</i> by default.</dd> 
<dt>set_home</dt> 
<dd>If enabled and <code>sudo</code> is invoked with the <code>-s</code> option, the <code>HOME</code> environment variable will be set to the home directory of the target user (which is the <i>runas_default</i> user unless the <code>-u</code> option is used). This flag is largely obsolete and has no effect unless the <i>env_reset</i> flag has been disabled or <code>HOME</code> is present in the <i>env_keep</i> list, both of which are strongly discouraged. This flag is <i>off</i> by default.</dd> 
<dt>set_logname</dt> 
<dd>Normally, <code>sudo</code> will set the <code>LOGNAME</code> and <code>USER</code> environment variables to the name of the target user (the user specified by <i>runas_default</i> unless the <code>-u</code> option is given). However, since some programs (including the RCS revision control system) use <code>LOGNAME</code> to determine the real identity of the user, it may be desirable to change this behavior. This can be done by negating the set_logname option. The <i>set_logname</i> option will have no effect if the <i>env_reset</i> option has not been disabled and the <i>env_keep</i> list contains <code>LOGNAME</code> or <code>USER</code>. This flag is <i>on</i> by default.</dd> 
<dt>set_utmp</dt> 
<dd>When enabled, <code>sudo</code> will create an entry in the utmp (or utmpx) file when a pseudo-terminal is allocated. A pseudo-terminal is allocated by <code>sudo</code> when it is running in a terminal and one or more of the <i>log_input</i>, <i>log_output</i>, <i>log_stdin</i>, <i>log_stdout</i>, <i>log_stderr</i>, <i>log_ttyin</i>, <i>log_ttyout</i>, or <i>use_pty</i> flags is enabled. By default, the new entry will be a copy of the user's existing utmp entry (if any), with the tty, time, type, and pid fields updated. This flag is <i>on</i> by default.</dd> 
<dt>setenv</dt> 
<dd>Allow the user to disable the <i>env_reset</i> option from the command line via the <code>-E</code> option. Additionally, environment variables set via the command line are not subject to the restrictions imposed by <i>env_check</i>, <i>env_delete</i>, or <i>env_keep</i>. As such, only trusted users should be allowed to set variables in this manner. This flag is <i>off</i> by default.</dd> 
<dt>shell_noargs</dt> 
<dd>If set and <code>sudo</code> is invoked with no arguments it acts as if the <code>-s</code> option had been given. That is, it runs a shell as <b>root</b> (the shell is determined by the <code>SHELL</code> environment variable if it is set, falling back on the shell listed in the invoking user's /etc/passwd entry if not). This flag is <i>off</i> by default.</dd> 
<dt>stay_setuid</dt> 
<dd>Normally, when <code>sudo</code> executes a command the real and effective user-IDs are set to the target user (<b>root</b> by default). This option changes that behavior such that the real user-ID is left as the invoking user's user-ID. In other words, this makes <code>sudo</code> act as a set-user-ID wrapper. This can be useful on systems that disable some potentially dangerous functionality when a program is run set-user-ID. This option is only effective on systems that support either the <a href="/docs/linux/man/2-setreuid/">setreuid</a>(2) or <a href="/docs/linux/man/2-setresuid/">setresuid</a>(2) system call. This flag is <i>off</i> by default.</dd> 
<dt>sudoedit_checkdir</dt> 
<dd>If set, <code>sudoedit</code> will check all directory components of the path to be edited for writability by the invoking user. Symbolic links will not be followed in writable directories and <code>sudoedit</code> will refuse to edit a file located in a writable directory. These restrictions are not enforced when <code>sudoedit</code> is run by <b>root</b>. On some systems, if all directory components of the path to be edited are not readable by the target user, <code>sudoedit</code> will be unable to edit the file. This flag is <i>on</i> by default. <p>This setting was first introduced in version 1.8.15 but initially suffered from a race condition. The check for symbolic links in writable intermediate directories was added in version 1.8.16.</p> </dd> 
<dt>sudoedit_follow</dt> 
<dd>By default, <code>sudoedit</code> will not follow symbolic links when opening files. The <i>sudoedit_follow</i> option can be enabled to allow <code>sudoedit</code> to open symbolic links. It may be overridden on a per-command basis by the <code>FOLLOW</code> and <code>NOFOLLOW</code> tags. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.15 or higher.</p> </dd> 
<dt>syslog_pid</dt> 
<dd>When logging via <a href="/docs/linux/man/3-syslog/">syslog</a>(3), include the process ID in the log entry. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.21 or higher.</p> </dd> 
<dt>targetpw</dt> 
<dd>If set, <code>sudo</code> will prompt for the password of the user specified by the <code>-u</code> option (defaults to the value of <i>runas_default</i>) instead of the password of the invoking user when running a command or editing a file. This flag precludes the use of a user-ID not listed in the passwd database as an argument to the <code>-u</code> option. This flag is <i>off</i> by default.</dd> 
<dt>tty_tickets</dt> 
<dd>If set, users must authenticate on a per-tty basis. With this flag enabled, <code>sudo</code> will use a separate record in the time stamp file for each terminal. If disabled, a single record is used for all login sessions. <p>This option has been superseded by the <i>timestamp_type</i> option.</p> </dd> 
<dt>umask_override</dt> 
<dd>If set, <code>sudo</code> will set the umask as specified in the <i>sudoers</i> file without modification. This makes it possible to specify a umask in the <i>sudoers</i> file that is more permissive than the user's own umask and matches historical behavior. If <i>umask_override</i> is not set, <code>sudo</code> will set the umask to be the union of the user's umask and what is specified in <i>sudoers</i>. This flag is <i>off</i> by default.</dd> 
<dt>use_netgroups</dt> 
<dd>If set, netgroups (prefixed with ‘<code>+</code>’), may be used in place of a user or host. For LDAP-based sudoers, netgroup support requires an expensive sub-string match on the server unless the <b>NETGROUP_BASE</b> directive is present in the /etc/ldap.conf file. If netgroups are not needed, this option can be disabled to reduce the load on the LDAP server. This flag is <i>on</i> by default.</dd> 
<dt>use_pty</dt> 
<dd>If set, and <code>sudo</code> is running in a terminal, the command will be run in a new pseudo-terminal. If the <code>sudo</code> process is not attached to a terminal, <i>use_pty</i> has no effect. <p>A malicious program run under <code>sudo</code> may be capable of injecting commands into the user's terminal or running a background process that retains access to the user's terminal device even after the main program has finished executing. By running the command in a separate pseudo-terminal, this attack is no longer possible.</p> <p>A side effect of running the command in a new pseudo-terminal is that input will be passed to the command even if it is non-interactive. This means that, for example, keys pressed while a non-interactive command is running will be consumed by <code>sudo</code> instead of being passed to the shell after the command exits.</p> <p>This flag is <i>on</i> by default for <code>sudo</code> 1.9.14 and above.</p> </dd> 
<dt>user_command_timeouts</dt> 
<dd>If set, the user may specify a timeout on the command line. If the timeout expires before the command has exited, the command will be terminated. If a timeout is specified both in the sudoers file and on the command line, the smaller of the two timeouts will be used. See the <i>Timeout_Spec</i> section for a description of the timeout syntax. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.20 or higher.</p> </dd> 
<dt>utmp_runas</dt> 
<dd>If set, <code>sudo</code> will store the name of the runas user when updating the utmp (or utmpx) file. By default, <code>sudo</code> stores the name of the invoking user. This flag is <i>off</i> by default.</dd> 
<dt>visiblepw</dt> 
<dd>By default, <code>sudo</code> will refuse to run if the user must enter a password but it is not possible to disable echo on the terminal. If the <i>visiblepw</i> flag is set, <code>sudo</code> will prompt for a password even when it would be visible on the screen. This makes it possible to run things like ‘<code>ssh somehost sudo ls</code>’ since by default, <a href="/docs/linux/man/1-ssh/">ssh</a>(1) does not allocate a tty when running a command. This flag is <i>off</i> by default.</dd>
</dl>
<p><b>Integers</b>:</p>
<dl> 
<dt>closefrom</dt> 
<dd>Before it executes a command, <code>sudo</code> will close all open file descriptors other than standard input, standard output, and standard error (file descriptors 0–2). The <i>closefrom</i> option can be used to specify a different file descriptor at which to start closing. The default is 3.</dd> 
<dt>command_timeout</dt> 
<dd>The maximum amount of time a command is allowed to run before it is terminated. See the <i>Timeout_Spec</i> section for a description of the timeout syntax. <p>This setting is only supported by version 1.8.20 or higher.</p> </dd> 
<dt>log_server_timeout</dt> 
<dd>The maximum amount of time to wait when connecting to a log server or waiting for a server response. See the <i>Timeout_Spec</i> section for a description of the timeout syntax. The default value is 30 seconds. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>maxseq</dt> 
<dd>The maximum sequence number that will be substituted for the ‘<code>%{seq}</code>’ escape in the I/O log file (see the <i>iolog_dir</i> description below for more information). While the value substituted for ‘<code>%{seq}</code>’ is in base 36, <i>maxseq</i> itself should be expressed in decimal. Values larger than 2176782336 (which corresponds to the base 36 sequence number “ZZZZZZ”) will be silently truncated to 2176782336. The default value is 2176782336. <p>Once the local sequence number reaches the value of <i>maxseq</i>, it will “roll over” to zero, after which <code>sudoers</code> will truncate and reuse any existing I/O log path names.</p> <p>This setting is only supported by version 1.8.7 or higher.</p> </dd> 
<dt>passwd_tries</dt> 
<dd>The number of tries a user gets to enter his/her password before <code>sudo</code> logs the failure and exits. The default is 3.</dd> 
<dt>syslog_maxlen</dt> 
<dd>On many systems, <a href="/docs/linux/man/3-syslog/">syslog</a>(3) has a relatively small log buffer. IETF RFC 5424 states that syslog servers must support messages of at least 480 bytes and should support messages up to 2048 bytes. By default, <code>sudoers</code> creates log messages up to 980 bytes which corresponds to the historic BSD syslog implementation which used a 1024 byte buffer to store the message, date, hostname, and program name. To prevent syslog messages from being truncated, <code>sudoers</code> will split up log messages that are larger than <i>syslog_maxlen</i> bytes. When a message is split, additional parts will include the string “(command continued)” after the user name and before the continued command line arguments. <p>This setting is only supported by version 1.8.19 or higher.</p> </dd>
</dl>
<p><b>Integers that can be used in a boolean context</b>:</p>
<dl> 
<dt>loglinelen</dt> 
<dd>Number of characters per line for the file log. This value is used to decide when to wrap lines for nicer log files. This has no effect on the syslog log file, only the file log. The default is 80 (use 0 or negate the option to disable word wrap).</dd> 
<dt>passwd_timeout</dt> 
<dd>Number of minutes before the <code>sudo</code> password prompt times out, or 0 for no timeout. The timeout may include a fractional component if minute granularity is insufficient, for example 2.5. The default is 0.</dd> 
<dt>timestamp_timeout</dt> 
<dd>Number of minutes that can elapse before <code>sudo</code> will ask for a password again. The timeout may include a fractional component if minute granularity is insufficient, for example 2.5. The default is 15. Set this to 0 to always prompt for a password. If set to a value less than 0 the user's time stamp will not expire until the system is rebooted. This can be used to allow users to create or delete their own time stamps via ‘<code>sudo -v</code>’ and ‘<code>sudo -k</code>’ respectively.</dd> 
<dt>umask</dt> 
<dd>File mode creation mask to use when running the command. Negate this option or set it to 0777 to prevent <code>sudoers</code> from changing the umask. Unless the <i>umask_override</i> flag is set, the actual umask will be the union of the user's umask and the value of the <i>umask</i> setting, which defaults to 0022. This guarantees that <code>sudo</code> never lowers the umask when running a command. <p>If <i>umask</i> is explicitly set in <i>sudoers</i>, it will override any umask setting in PAM or login.conf. If <i>umask</i> is not set in <i>sudoers</i>, the umask specified by PAM or login.conf will take precedence. The umask setting in PAM is not used for <code>sudoedit</code>, which does not create a new PAM session.</p> </dd>
</dl>
<p><b>Strings</b>:</p>
<dl> 
<dt>apparmor_profile</dt> 
<dd>The default AppArmor profile to transition into when executing the command. The default <i>apparmor_profile</i> can be overridden for individual <i>sudoers</i> entries by specifying the <code>APPARMOR_PROFILE</code> option. This option is only available when sudo is built with AppArmor support.</dd> 
<dt>cmddenial_message</dt> 
<dd>It set, <code>sudo</code> will display this message when a user is denied access to run the specified command, but is listed in the <i>sudoers</i> file for the host. This can be used to provide additional, site-specific information to the user when a command is denied by the security policy. It does not override the standard warning the user receives when a command is denied.</dd> 
<dt>authfail_message</dt> 
<dd>Message that is displayed after a user fails to authenticate. The message may include the ‘<code>%d</code>’ escape which will expand to the number of failed password attempts. If set, it overrides the default message, “%d incorrect password attempt(s)”.</dd> 
<dt>badpass_message</dt> 
<dd>Message that is displayed if a user enters an incorrect password. The default is “Sorry, try again.” unless insults are enabled.</dd> 
<dt>editor</dt> 
<dd>A colon (‘<code>:</code>’) separated list of editor path names used by <code>sudoedit</code> and <code>visudo</code>. For <code>sudoedit</code>, this list is used to find an editor when none of the <code>SUDO_EDITOR</code>, <code>VISUAL</code> or <code>EDITOR</code> environment variables are set to an editor that exists and is executable. For <code>visudo</code>, it is used as a white list of allowed editors; <code>visudo</code> will choose the editor that matches the user's <code>SUDO_EDITOR</code>, <code>VISUAL</code> or <code>EDITOR</code> environment variable if possible, or the first editor in the list that exists and is executable if not. Unless invoked as <code>sudoedit</code>, <code>sudo</code> does not preserve the <code>SUDO_EDITOR</code>, <code>VISUAL</code> or <code>EDITOR</code> environment variables unless they are present in the <i>env_keep</i> list or the <i>env_reset</i> option is disabled. The default is /usr/bin/editor.</dd> 
<dt>intercept_type</dt> 
<dd>The underlying mechanism used by the <i>intercept</i> and <i>log_subcmds</i> options. It has the following possible values: <dl> 
<dt>dso</dt> 
<dd>Preload a dynamic shared object (shared library) that intercepts the <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/3-execl/">execl</a>(3), <a href="/docs/linux/man/3-execle/">execle</a>(3), <a href="/docs/linux/man/3-execlp/">execlp</a>(3), <a href="/docs/linux/man/3-execv/">execv</a>(3), <a href="/docs/linux/man/3-execvp/">execvp</a>(3), <a href="/docs/linux/man/3-execvpe/">execvpe</a>(3), and <a href="/docs/linux/man/3-system/">system</a>(3) library functions. A value of <i>dso</i> is incompatible with <code>sudo</code>'s SELinux RBAC support.</dd> 
<dt>trace</dt> 
<dd>Use <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) to intercept the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call. This is only supported on Linux systems where <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filtering is enabled. If the /proc/sys/kernel/seccomp/actions_avail file is missing or does not contain a “trap” element, setting <i>intercept_type</i> to <i>trace</i> will have no effect and <i>dso</i> will be used instead.</dd> </dl> <p>The default is to use <i>trace</i> if it is supported by the system and <i>dso</i> if it is not.</p> </dd> 
<dt>iolog_dir</dt> 
<dd>The top-level directory to use when constructing the path name for the input/output log directory. Only used if the <i>log_input</i> or <i>log_output</i> options are enabled or when the <code>LOG_INPUT</code> or <code>LOG_OUTPUT</code> tags are present for a command. The session sequence number, if any, is stored in the directory. The default is /var/log/sudo-io. <p>The following percent (‘<code>%</code>’) escape sequences are supported:</p> <dl> 
<dt>%{seq}</dt> 
<dd>expanded to a monotonically increasing base-36 sequence number, such as 0100A5, where every two digits are used to form a new directory, e.g., 01/00/A5</dd> 
<dt>%{user}</dt> 
<dd>expanded to the invoking user's login name</dd> 
<dt>%{group}</dt> 
<dd>expanded to the name of the invoking user's real group-ID</dd> 
<dt>%{runas_user}</dt> 
<dd>expanded to the login name of the user the command will be run as (e.g., <b>root</b>)</dd> 
<dt>%{runas_group}</dt> 
<dd>expanded to the group name of the user the command will be run as (e.g., <b>wheel</b>)</dd> 
<dt>%{hostname}</dt> 
<dd>expanded to the local host name without the domain name</dd> 
<dt>%{command}</dt> 
<dd>expanded to the base name of the command being run</dd> </dl> <p>In addition, any escape sequences supported by the system's <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function will be expanded.</p> <p>To include a literal ‘<code>%</code>’ character, the string ‘<code>%%</code>’ should be used.</p> <p>Any path name separator characters (‘<code>/</code>’) present in the user, group or host name will be replaced with an underbar (‘<code>_</code>’) during expansion.</p> </dd> 
<dt>iolog_file</dt> 
<dd>The path name, relative to <i>iolog_dir</i>, in which to store input/output logs when the <i>log_input</i> or <i>log_output</i> options are enabled or when the <code>LOG_INPUT</code> or <code>LOG_OUTPUT</code> tags are present for a command. <i>iolog_file</i> may contain directory components. The default is ‘<code>%{seq}</code>’. <p>See the <i>iolog_dir</i> option above for a list of supported percent (‘<code>%</code>’) escape sequences.</p> <p>In addition to the escape sequences, path names that end in six or more <i>X</i>s will have the <i>X</i>s replaced with a unique combination of digits and letters, similar to the <a href="/docs/linux/man/3-mktemp/">mktemp</a>(3) function.</p> <p>If the path created by concatenating <i>iolog_dir</i> and <i>iolog_file</i> already exists, the existing I/O log file will be truncated and overwritten unless <i>iolog_file</i> ends in six or more <i>X</i>s.</p> </dd> 
<dt>iolog_flush</dt> 
<dd>If set, <code>sudo</code> will flush I/O log data to disk after each write instead of buffering it. This makes it possible to view the logs in real-time as the program is executing but may significantly reduce the effectiveness of I/O log compression. This flag is <i>off</i> by default. <p>This setting is only supported by version 1.8.20 or higher.</p> </dd> 
<dt>iolog_group</dt> 
<dd>The group name to look up when setting the group-ID on new I/O log files and directories. If <i>iolog_group</i> is not set, the primary group-ID of the user specified by <i>iolog_user</i> is used. If neither <i>iolog_group</i> nor <i>iolog_user</i> are set, I/O log files and directories are created with group-ID 0. <p>This setting is only supported by version 1.8.19 or higher.</p> </dd> 
<dt>iolog_mode</dt> 
<dd>The file mode to use when creating I/O log files. Mode bits for read and write permissions for owner, group, or other are honored, everything else is ignored. The file permissions will always include the owner read and write bits, even if they are not present in the specified mode. When creating I/O log directories, search (execute) bits are added to match the read and write bits specified by <i>iolog_mode</i>. Defaults to 0600 (read and write by user only). <p>This setting is only supported by version 1.8.19 or higher.</p> </dd> 
<dt>iolog_user</dt> 
<dd>The user name to look up when setting the user and group-IDs on new I/O log files and directories. If <i>iolog_group</i> is set, it will be used instead of the user's primary group-ID. By default, I/O log files and directories are created with user and group-ID 0. <p>This setting can be useful when the I/O logs are stored on a Network File System (NFS) share. Having a dedicated user own the I/O log files means that <code>sudoers</code> does not write to the log files as user-ID 0, which is usually not permitted by NFS.</p> <p>This setting is only supported by version 1.8.19 or higher.</p> </dd> 
<dt>lecture_status_dir</dt> 
<dd>The directory in which <code>sudo</code> stores per-user lecture status files. Once a user has received the lecture, a zero-length file is created in this directory so that <code>sudo</code> will not lecture the user again. This directory should <i>not</i> be cleared when the system reboots. The default is /var/lib/sudo/lectured.</dd> 
<dt>log_server_cabundle</dt> 
<dd>The path to a certificate authority bundle file, in PEM format, to use instead of the system's default certificate authority database when authenticating the log server. The default is to use the system's default certificate authority database. This setting has no effect unless <i>log_servers</i> is set and the remote log server is secured with TLS. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>log_server_peer_cert</dt> 
<dd>The path to the <code>sudo</code> client's certificate file, in PEM format. This setting is required when the remote log server is secured with TLS and client certificate validation is enabled. For <code>sudo_logsrvd</code>, client certificate validation is controlled by the <i>tls_checkpeer</i> option, which defaults to <i>false</i>. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>log_server_peer_key</dt> 
<dd>The path to the <code>sudo</code> client's private key file, in PEM format. This setting is required when the remote log server is secured with TLS and client certificate validation is enabled. For <code>sudo_logsrvd</code>, client certificate validation is controlled by the <i>tls_checkpeer</i> flag, which defaults to <i>false</i>. <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>mailsub</dt> 
<dd>Subject of the mail sent to the <i>mailto</i> user. The escape ‘<code>%h</code>’ will expand to the host name of the machine. Default is “*** SECURITY information for %h ***”.</dd> 
<dt>noexec_file</dt> 
<dd>As of <code>sudo</code> version 1.8.1 this option is no longer supported. The path to the noexec file should now be set in the sudo.conf(5) file.</dd> 
<dt>pam_askpass_service</dt> 
<dd>On systems that use PAM for authentication, this is the service name used when the <code>-A</code> option is specified. The default value is either ‘<code>sudo</code>’ or ‘<code>sudo-i</code>’, depending on whether or not the <code>-i</code> option is also specified. See the description of <i>pam_service</i> for more information. <p>This setting is only supported by version 1.9.9 or higher.</p> </dd> 
<dt>pam_login_service</dt> 
<dd>On systems that use PAM for authentication, this is the service name used when the <code>-i</code> option is specified. The default value is ‘<code>sudo-i</code>’. See the description of <i>pam_service</i> for more information. <p>This setting is only supported by version 1.8.8 or higher.</p> </dd> 
<dt>pam_service</dt> 
<dd>On systems that use PAM for authentication, the service name specifies the PAM policy to apply. This usually corresponds to an entry in the pam.conf file or a file in the /etc/pam.d directory. The default value is ‘<code>sudo</code>’. <p>This setting is only supported by version 1.8.8 or higher.</p> </dd> 
<dt>passprompt</dt> 
<dd>The default prompt to use when asking for a password; can be overridden via the <code>-p</code> option or the <code>SUDO_PROMPT</code> environment variable. The following percent (‘<code>%</code>’) escape sequences are supported: <dl> 
<dt>%H</dt> 
<dd>expanded to the local host name including the domain name (only if the machine's host name is fully qualified or the <i>fqdn</i> option is set)</dd> 
<dt>%h</dt> 
<dd>expanded to the local host name without the domain name</dd> 
<dt>%p</dt> 
<dd>expanded to the user whose password is being asked for (respects the <i>rootpw</i>, <i>targetpw</i> and <i>runaspw</i> flags in <i>sudoers</i>)</dd> 
<dt>%U</dt> 
<dd>expanded to the login name of the user the command will be run as (defaults to <b>root</b>)</dd> 
<dt>%u</dt> 
<dd>expanded to the invoking user's login name</dd> 
<dt>%%</dt> 
<dd>two consecutive ‘<code>%</code>’ characters are collapsed into a single ‘<code>%</code>’ character</dd> </dl> <p>On systems that use PAM for authentication, <i>passprompt</i> will only be used if the prompt provided by the PAM module matches the string “Password: ” or “username's Password: ”. This ensures that the <i>passprompt</i> setting does not interfere with challenge-response style authentication. The <i>passprompt_override</i> flag can be used to change this behavior.</p> <p>The default value is ‘<code>[sudo] password for %p: </code>’.</p> </dd> 
<dt>role</dt> 
<dd>The default SELinux role to use when constructing a new security context to run the command. The default role may be overridden on a per-command basis in the <i>sudoers</i> file or via command line options. This option is only available when <code>sudo</code> is built with SELinux support.</dd> 
<dt>runas_default</dt> 
<dd>The default user to run commands as if the <code>-u</code> option is not specified on the command line. This defaults to <b>root</b>.</dd> 
<dt>sudoers_locale</dt> 
<dd>Locale to use when parsing the sudoers file, logging commands, and sending email. Changing the locale may affect how sudoers is interpreted. Defaults to ‘<code>C</code>’.</dd> 
<dt>timestamp_type</dt> 
<dd><code>sudoers</code> uses per-user time stamp files for credential caching. The <i>timestamp_type</i> option can be used to specify the type of time stamp record used. It has the following possible values: <dl> 
<dt>global</dt> 
<dd>A single time stamp record is used for all of a user's login sessions, regardless of the terminal or parent process ID. An additional record is used to serialize password prompts when <code>sudo</code> is used multiple times in a pipeline, but this does not affect authentication.</dd> 
<dt>ppid</dt> 
<dd>A single time stamp record is used for all processes with the same parent process ID (usually the shell). Commands run from the same shell (or other common parent process) will not require a password for <i>timestamp_timeout</i> minutes (15 by default). Commands run via <code>sudo</code> with a different parent process ID, for example from a shell script, will be authenticated separately.</dd> 
<dt>tty</dt> 
<dd>One time stamp record is used for each terminal, which means that a user's login sessions are authenticated separately. If no terminal is present, the behavior is the same as <i>ppid</i>. Commands run from the same terminal will not require a password for <i>timestamp_timeout</i> minutes (15 by default).</dd> 
<dt>kernel</dt> 
<dd>The time stamp is stored in the kernel as an attribute of the terminal device. If no terminal is present, the behavior is the same as <i>ppid</i>. Negative <i>timestamp_timeout</i> values are not supported and positive values are limited to a maximum of 60 minutes. This is currently only supported on OpenBSD.</dd> </dl> <p>The default value is <i>tty</i>.</p> <p>This setting is only supported by version 1.8.21 or higher.</p> </dd> 
<dt>timestampdir</dt> 
<dd>The directory in which <code>sudo</code> stores its time stamp files. This directory should be cleared when the system reboots. The default is /run/sudo/ts.</dd> 
<dt>timestampowner</dt> 
<dd>The owner of the lecture status directory, time stamp directory and all files stored therein. The default is <b>root</b>.</dd> 
<dt>type</dt> 
<dd>The default SELinux type to use when constructing a new security context to run the command. The default type may be overridden on a per-command basis in the <i>sudoers</i> file or via command line options. This option is only available when <code>sudo</code> is built with SELinux support.</dd>
</dl>
<p><b>Strings that can be used in a boolean context</b>:</p>
<dl> 
<dt>admin_flag</dt> 
<dd>The <i>admin_flag</i> option specifies the path to a file that is created the first time a user that is a member of the <i>sudo</i> or <i>admin</i> groups runs <code>sudo</code>. Only available if <code>sudo</code> is configured with the <code>--enable-admin-flag</code> option. The default value is ~/.sudo_as_admin_successful.</dd> 
<dt>env_file</dt> 
<dd>The <i>env_file</i> option specifies the fully qualified path to a file containing variables to be set in the environment of the program being run. Entries in this file should either be of the form ‘<code>VARIABLE=value</code>’ or ‘<code>export VARIABLE=value</code>’. The value may optionally be enclosed in single or double quotes. Variables in this file are only added if the variable does not already exist in the environment. This file is considered to be part of the security policy, its contents are not subject to other <code>sudo</code> environment restrictions such as <i>env_keep</i> and <i>env_check</i>.</dd> 
<dt>exempt_group</dt> 
<dd>Users in this group are exempt from password and PATH requirements. The group name specified should not include a ‘<code>%</code>’ prefix. This is not set by default.</dd> 
<dt>fdexec</dt> 
<dd>Determines whether <code>sudo</code> will execute a command by its path or by an open file descriptor. It has the following possible values: <dl> 
<dt>always</dt> 
<dd>Always execute by file descriptor.</dd> 
<dt>never</dt> 
<dd>Never execute by file descriptor.</dd> 
<dt>digest_only</dt> 
<dd>Only execute by file descriptor if the command has an associated digest in the <i>sudoers</i> file.</dd> </dl> <p>The default value is <i>digest_only</i>. This avoids a time of check versus time of use race condition when the command is located in a directory writable by the invoking user.</p> <p><i>fdexec</i> will change the first element of the argument vector for scripts ($0 in the shell) due to the way the kernel runs script interpreters. Instead of being a normal path, it will refer to a file descriptor. For example, /dev/fd/4 on Solaris and /proc/self/fd/4 on Linux. A workaround is to use the <code>SUDO_COMMAND</code> environment variable instead.</p> <p>The <i>fdexec</i> setting is only used when the command is matched by path name. It has no effect if the command is matched by the built-in <b>ALL</b> alias.</p> <p>This setting is only supported by version 1.8.20 or higher. If the operating system does not support the fexecve(2) system call, this setting has no effect.</p> </dd> 
<dt>group_plugin</dt> 
<dd>A string containing a <code>sudoers</code> group plugin with optional arguments. The string should consist of the plugin path, either fully-qualified or relative to the /usr/libexec/sudo directory, followed by any configuration arguments the plugin requires. These arguments (if any) will be passed to the plugin's initialization function. If arguments are present, the string must be enclosed in double quotes (&quot;&quot;). <p>On 64-bit systems, if the plugin is present but cannot be loaded, <code>sudoers</code> will look for a 64-bit version and, if it exists, load that as a fallback. The exact rules for this vary by system. On Solaris, if the plugin is stored in a directory ending in “lib”, <code>sudoers</code> will create a fallback path by appending “/64” to the directory name; /usr/lib/group_plugin.so becomes /usr/lib/64/group_plugin.so. On Linux, a directory ending in “lib” will be transformed to “lib64” as the fallback path; /usr/lib/group_plugin.so becomes /usr/lib64/group_plugin.so. On all other systems, the fallback path is generated by adding a “64” before the file extension; group_plugin.so becomes group_plugin64.so.</p> <p>On AIX systems, the plugin may be either a shared object ending in ‘<code>.so</code>’ or an archive file containing a shared object ending in ‘<code>.a</code>’ with the name of the shared object in parentheses at the end.</p> <p>For more information see GROUP PROVIDER PLUGINS.</p> </dd> 
<dt>lecture</dt> 
<dd>This option controls when a short lecture will be printed along with the password prompt. It has the following possible values: <dl> 
<dt>always</dt> 
<dd>Always lecture the user.</dd> 
<dt>never</dt> 
<dd>Never lecture the user.</dd> 
<dt>once</dt> 
<dd>Only lecture the user the first time they run <code>sudo</code>.</dd> </dl> <p>If no value is specified, a value of <i>once</i> is implied. Negating the option results in a value of <i>never</i> being used. The default value is <i>never</i>.</p> </dd> 
<dt>lecture_file</dt> 
<dd>Path to a file containing an alternate <code>sudo</code> lecture that will be used in place of the standard lecture if the named file exists. By default, <code>sudo</code> uses a built-in lecture.</dd> 
<dt>listpw</dt> 
<dd>This option controls when a password will be required when a user runs <code>sudo</code> with the <code>-l</code> option. It has the following possible values: <dl> 
<dt>all</dt> 
<dd>All the user's <i>sudoers</i> file entries for the current host must have the <code>NOPASSWD</code> flag set to avoid entering a password.</dd> 
<dt>always</dt> 
<dd>The user must always enter a password to use the <code>-l</code> option.</dd> 
<dt>any</dt> 
<dd>At least one of the user's <i>sudoers</i> file entries for the current host must have the <code>NOPASSWD</code> flag set to avoid entering a password.</dd> 
<dt>never</dt> 
<dd>The user need never enter a password to use the <code>-l</code> option.</dd> </dl> <p>If no value is specified, a value of <i>any</i> is implied. Negating the option results in a value of <i>never</i> being used. The default value is <i>any</i>.</p> </dd> 
<dt>log_format</dt> 
<dd>The event log format. Supported log formats are: <dl> 
<dt>json</dt> 
<dd>Currently, this is an alias for <i>json_pretty</i>. In a future version of <code>sudo</code>, <i>json</i> will be equivalent to <i>json_compact</i>. JSON log entries contain the full user details as well as the execution environment if the command was allowed.</dd> 
<dt>json_compact</dt> 
<dd>Log events in “compact” (minified) JSON format. Each event is written as a separate JSON object on single line without extraneous white space. Due to limitations of the protocol, JSON events sent via <i>syslog</i> may be truncated.</dd> 
<dt>json_pretty</dt> 
<dd>Log events in “pretty” JSON format. When logging to a file, the entire file is treated as a single JSON object consisting of multiple events, each event spanning multiple lines. When logging via <i>syslog</i>, there is no difference between the <i>json_pretty</i> and <i>json_compact</i> formats.</dd> 
<dt>sudo</dt> 
<dd>Log events in traditional sudo-style format, see EVENT LOGGING for details.</dd> </dl> <p>This setting affects logs sent via <a href="/docs/linux/man/3-syslog/">syslog</a>(3) as well as the file specified by the <i>logfile</i> setting, if any. The default value is <i>sudo</i>.</p> </dd> 
<dt>logfile</dt> 
<dd>Path to the <code>sudo</code> log file (not the syslog log file). Setting a path turns on logging to a file; negating this option turns it off. By default, <code>sudo</code> logs via syslog.</dd> 
<dt>mailerflags</dt> 
<dd>Flags to use when invoking mailer. Defaults to <code>-t</code>.</dd> 
<dt>mailerpath</dt> 
<dd>Path to mail program used to send warning mail (negate to prevent <code>sudo</code> from sending mail). Defaults to the path to sendmail found at configure time.</dd> 
<dt>mailfrom</dt> 
<dd>Address to use for the “from” address when sending warning and error mail. The address should be enclosed in double quotes (&quot;&quot;) to protect against <code>sudo</code> interpreting the ‘<code>@</code>’ sign. Defaults to the name of the user running <code>sudo</code>.</dd> 
<dt>mailto</dt> 
<dd>Address to send warning and error mail to (negate to prevent <code>sudo</code> from sending mail). The address should be enclosed in double quotes (&quot;&quot;) to protect against <code>sudo</code> interpreting the ‘<code>@</code>’ sign. Defaults to root.</dd> 
<dt>rlimit_as</dt> 
<dd>The maximum size to which the process's address space may grow (in bytes), if supported by the operating system. See Resource limits for more information.</dd> 
<dt>rlimit_core</dt> 
<dd>The largest size core dump file that may be created (in bytes). See Resource limits for more information. Defaults to 0 (no core dump created).</dd> 
<dt>rlimit_cpu</dt> 
<dd>The maximum amount of CPU time that the process may use (in seconds). See Resource limits for more information.</dd> 
<dt>rlimit_data</dt> 
<dd>The maximum size of the data segment for the process (in bytes). See Resource limits for more information.</dd> 
<dt>rlimit_fsize</dt> 
<dd>The largest size file that the process may create (in bytes). See Resource limits for more information.</dd> 
<dt>rlimit_locks</dt> 
<dd>The maximum number of locks that the process may establish, if supported by the operating system. See Resource limits for more information.</dd> 
<dt>rlimit_memlock</dt> 
<dd>The maximum size that the process may lock in memory (in bytes), if supported by the operating system. See Resource limits for more information.</dd> 
<dt>rlimit_nofile</dt> 
<dd>The maximum number of files that the process may have open. See Resource limits for more information.</dd> 
<dt>rlimit_nproc</dt> 
<dd>The maximum number of processes that the user may run simultaneously. See Resource limits for more information.</dd> 
<dt>rlimit_rss</dt> 
<dd>The maximum size to which the process's resident set size may grow (in bytes). See Resource limits for more information.</dd> 
<dt>rlimit_stack</dt> 
<dd>The maximum size to which the process's stack may grow (in bytes). See Resource limits for more information.</dd> 
<dt>restricted_env_file</dt> 
<dd>The <i>restricted_env_file</i> option specifies the fully qualified path to a file containing variables to be set in the environment of the program being run. Entries in this file should be assignments in the form ‘<code>VARIABLE=value</code>’ or ‘<code>export VARIABLE=value</code>’, separated by newline characters. The value may optionally be enclosed in single or double quotes. Shell-style variable substitution is not supported. Empty lines and comments starting with a pound sign (‘<code>#</code>’) are ignored. Variables in this file are only added if the variable does not already exist in the environment. Unlike <i>env_file</i>, the file's contents are not trusted and are processed in a manner similar to that of the invoking user's environment. If <i>env_reset</i> is enabled, variables in the file will only be added if they are matched by either the <i>env_check</i> or <i>env_keep</i> list. If <i>env_reset</i> is disabled, variables in the file are added as long as they are not matched by the <i>env_delete</i> list. In either case, the contents of <i>restricted_env_file</i> are processed before the contents of <i>env_file</i>.</dd> 
<dt>runchroot</dt> 
<dd>If set, <code>sudo</code> will use this value for the root directory when running a command. The special value “*” will allow the user to specify the root directory via <code>sudo</code>'s <code>-R</code> option. See the Chroot_Spec section for more details. <p>It is only possible to use <i>runchroot</i> as a command-specific Defaults setting if the command exists with the same path both inside and outside the chroot jail. This restriction does not apply to global, host, or user-based Defaults settings or to a <i>Cmnd_Spec</i> that includes a <i>Chroot_Spec</i>.</p> <p>This setting is only supported by version 1.9.3 or higher.</p> <p>Support for setting the root directory is deprecated and will be removed in a future version of <code>sudo</code>.</p> </dd> 
<dt>runcwd</dt> 
<dd>If set, <code>sudo</code> will use this value for the working directory when running a command. The special value “*” will allow the user to specify the working directory via <code>sudo</code>'s <code>-D</code> option. See the Chdir_Spec section for more details. <p>This setting is only supported by version 1.9.3 or higher.</p> </dd> 
<dt>secure_path</dt> 
<dd>If set, <code>sudo</code> will use this value in place of the user's <code>PATH</code> environment variable. There are two basic use cases for <i>secure_path</i>: <ol> <li>To make it possible for <code>sudo</code> to find system administrator commands located in directories that may not be in the default user path, such as /usr/sbin.</li> <li>To help protect scripts and programs that execute other commands without first setting <code>PATH</code> to a safe value. Otherwise, a user with limited privileges may be able to run arbitrary commands by manipulating the <code>PATH</code> if the command being run executes other commands without using a fully-qualified path name.</li> </ol> <p>Users in the group specified by the <i>exempt_group</i> option are not affected by <i>secure_path</i>. This option is disabled by default.</p> </dd> 
<dt>syslog</dt> 
<dd>Syslog facility if syslog is being used for logging (negate to disable syslog logging). Defaults to authpriv. <p>The following syslog facilities are supported: <b>authpriv</b> (if your OS supports it), <b>auth</b>, <b>daemon</b>, <b>user</b>, <b>local0</b>, <b>local1</b>, <b>local2</b>, <b>local3</b>, <b>local4</b>, <b>local5</b>, <b>local6</b>, and <b>local7</b>.</p> </dd> 
<dt>syslog_badpri</dt> 
<dd>Syslog priority to use when the user is not allowed to run a command or when authentication is unsuccessful. Defaults to alert. <p>The following syslog priorities are supported: <b>alert</b>, <b>crit</b>, <b>debug</b>, <b>emerg</b>, <b>err</b>, <b>info</b>, <b>notice</b>, <b>warning</b>, and <b>none</b>. Negating the option or setting it to a value of <b>none</b> will disable logging of unsuccessful commands.</p> </dd> 
<dt>syslog_goodpri</dt> 
<dd>Syslog priority to use when the user is allowed to run a command and authentication is successful. Defaults to notice. <p>See <i>syslog_badpri</i> for the list of supported syslog priorities. Negating the option or setting it to a value of <b>none</b> will disable logging of successful commands.</p> </dd> 
<dt>verifypw</dt> 
<dd>This option controls when a password will be required when a user runs <code>sudo</code> with the <code>-v</code> option. It has the following possible values: <dl> 
<dt>all</dt> 
<dd>All the user's <i>sudoers</i> file entries for the current host must have the <code>NOPASSWD</code> flag set to avoid entering a password.</dd> 
<dt>always</dt> 
<dd>The user must always enter a password to use the <code>-v</code> option.</dd> 
<dt>any</dt> 
<dd>At least one of the user's <i>sudoers</i> file entries for the current host must have the <code>NOPASSWD</code> flag set to avoid entering a password.</dd> 
<dt>never</dt> 
<dd>The user need never enter a password to use the <code>-v</code> option.</dd> </dl> <p>If no value is specified, a value of <i>all</i> is implied. Negating the option results in a value of <i>never</i> being used. The default value is <i>all</i>.</p> </dd>
</dl>
<p><b>Lists that can be used in a boolean context</b>:</p>
<dl> 
<dt>env_check</dt> 
<dd>Environment variables to be removed from the user's environment unless they are considered “safe”. For all variables except <code>TZ</code>, “safe” means that the variable's value does not contain any ‘<code>%</code>’ or ‘<code>/</code>’ characters. This can be used to guard against printf-style format vulnerabilities in poorly-written programs. The <code>TZ</code> variable is considered unsafe if any of the following are true: <ul> <li>It consists of a fully-qualified path name, optionally prefixed with a colon (‘<code>:</code>’), that does not match the location of the zoneinfo directory.</li> <li>It contains a .. path element.</li> <li>It contains white space or non-printable characters.</li> <li>It is longer than the value of <code>PATH_MAX</code>.</li> </ul> <p>The argument may be a double-quoted, space-separated list or a single value without double-quotes. The list can be replaced, added to, deleted from, or disabled by using the ‘<code>=</code>’, ‘<code>+=</code>’, ‘<code>-=</code>’, and ‘<code>!</code>’ operators respectively. Regardless of whether the <i>env_reset</i> option is enabled or disabled, variables specified by <i>env_check</i> will be preserved in the environment if they pass the aforementioned check. The global list of environment variables to check is displayed when <code>sudo</code> is run by <b>root</b> with the <code>-V</code> option.</p> </dd> 
<dt>env_delete</dt> 
<dd>Environment variables to be removed from the user's environment when the <i>env_reset</i> option is not in effect. The argument may be a double-quoted, space-separated list or a single value without double-quotes. The list can be replaced, added to, deleted from, or disabled by using the ‘<code>=</code>’, ‘<code>+=</code>’, ‘<code>-=</code>’, and ‘<code>!</code>’ operators respectively. The global list of environment variables to remove is displayed when <code>sudo</code> is run by <b>root</b> with the <code>-V</code> option. Many operating systems will remove potentially dangerous variables from the environment of any set-user-ID process (such as <code>sudo</code>).</dd> 
<dt>env_keep</dt> 
<dd>Environment variables to be preserved in the user's environment when the <i>env_reset</i> option is in effect. This allows fine-grained control over the environment <code>sudo</code>-spawned processes will receive. The argument may be a double-quoted, space-separated list or a single value without double-quotes. The list can be replaced, added to, deleted from, or disabled by using the ‘<code>=</code>’, ‘<code>+=</code>’, ‘<code>-=</code>’, and ‘<code>!</code>’ operators respectively. The global list of variables to keep is displayed when <code>sudo</code> is run by <b>root</b> with the <code>-V</code> option. <p>Preserving the <code>HOME</code> environment variable has security implications since many programs use it when searching for configuration or data files. Adding <code>HOME</code> to <i>env_keep</i> may enable a user to run unrestricted commands via <code>sudo</code> and is strongly discouraged. Users wishing to edit files with <code>sudo</code> should run <code>sudoedit</code> (or <code>sudo</code> <code>-e</code>) to get their accustomed editor configuration instead of invoking the editor directly.</p> </dd> 
<dt>log_servers</dt> 
<dd>A list of one or more servers to use for remote event and I/O log storage, separated by white space. Log servers must be running <code>sudo_logsrvd</code> or another service that implements the protocol described by sudo_logsrv.proto(5). <p>Server addresses should be of the form “host[:port][(tls)]”. The host portion may be a host name, an IPv4 address, or an IPv6 address in square brackets.</p> <p>If the optional <i>tls</i> flag is present, the connection will be secured with Transport Layer Security (TLS) version 1.2 or 1.3. Versions of TLS prior to 1.2 are not supported.</p> <p>If a port is specified, it may either be a port number or a well-known service name as defined by the system service name database. If no port is specified, port 30343 will be used for plaintext connections and port 30344 will be used for TLS connections.</p> <p>When <i>log_servers</i> is set, event log data will be logged both locally (see the <i>syslog</i> and <i>log_file</i> settings) as well as remotely, but I/O log data will only be logged remotely. If multiple hosts are specified, they will be attempted in reverse order. If no log servers are available, the user will not be able to run a command unless either the <i>ignore_iolog_errors</i> flag (I/O logging enabled) or the <i>ignore_log_errors</i> flag (I/O logging disabled) is set. Likewise, if the connection to the log server is interrupted while <code>sudo</code> is running, the command will be terminated unless the <i>ignore_iolog_errors</i> flag (I/O logging enabled) or the <i>ignore_log_errors</i> flag (I/O logging disabled) is set.</p> <p>This setting is only supported by version 1.9.0 or higher.</p> </dd> 
<dt>passprompt_regex</dt> 
<dd>A list of POSIX extended regular expressions used to match password prompts in the terminal output. As an extension, if the regular expression begins with “(?i)”, it will be matched in a case-insensitive manner. Each regular expression is limited to 1024 characters. This option is only used when <i>log_passwords</i> has been disabled. The default value is “[Pp]assword[: ]*” <p>This setting is only supported by version 1.9.10 or higher.</p> </dd>
</dl> <h2>GROUP PROVIDER PLUGINS</h2>
<p>The <code>sudoers</code> plugin supports its own plugin interface to allow non-Unix group lookups which can query a group source other than the standard Unix group database. This can be used to implement support for the <i>nonunix_group</i> syntax described earlier.</p>
<p>Group provider plugins are specified via the <i>group_plugin</i> setting. The argument to <i>group_plugin</i> should consist of the plugin path, either fully-qualified or relative to the /usr/libexec/sudo directory, followed by any configuration options the plugin requires. These options (if specified) will be passed to the plugin's initialization function. If options are present, the string must be enclosed in double quotes (&quot;&quot;).</p>
<p>The following group provider plugins are installed by default:</p>
<dl> 
<dt>group_file</dt> 
<dd>The <i>group_file</i> plugin supports an alternate group file that uses the same syntax as the /etc/group file. The path to the group file should be specified as an option to the plugin. For example, if the group file to be used is /etc/sudo-group: <pre>Defaults group_plugin=&quot;group_file.so /etc/sudo-group&quot;</pre> </dd> 
<dt>system_group</dt> 
<dd>The <i>system_group</i> plugin supports group lookups via the standard C library functions <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3) and getgrid(3). This plugin can be used in instances where the user belongs to groups not present in the user's supplemental group vector. This plugin takes no options: <pre>Defaults group_plugin=system_group.so</pre> </dd>
</dl>
<p>The group provider plugin API is described in detail in sudo_plugin(5).</p> <h2>EVENT LOGGING</h2>
<p><code>sudoers</code> can log events in either JSON or <i>sudo</i> format, this section describes the <i>sudo</i> log format. Depending on <i>sudoers</i> configuration, <code>sudoers</code> can log events via <a href="/docs/linux/man/3-syslog/">syslog</a>(3), to a local log file, or both. The log format is almost identical in both cases. Any control characters present in the log data are formatted in octal with a leading ‘<code>#</code>’ character. For example, a horizontal tab is stored as ‘<code>#011</code>’ and an embedded carriage return is stored as ‘<code>#015</code>’. In addition, space characters in the command path are stored as ‘<code>#040</code>’. Command line arguments that contain spaces are enclosed in single quotes (''). This makes it possible to distinguish multiple command line arguments from a single argument that contains spaces. Literal single quotes and backslash characters (‘<code>\</code>’) in command line arguments are escaped with a backslash.</p> <h3>Accepted command log entries</h3>
<p>Commands that sudo runs are logged using the following format (split into multiple lines for readability):</p> <pre>date hostname progname: username : TTY=ttyname ; CHROOT=chroot ; \
    PWD=cwd ; USER=runasuser ; GROUP=runasgroup ; TSID=logid ; \
    ENV=env_vars COMMAND=command</pre> <p>Where the fields are as follows:</p>
<dl> 
<dt>date</dt> 
<dd>The date the command was run. Typically, this is in the format “MMM, DD, HH:MM:SS”. If logging via <a href="/docs/linux/man/3-syslog/">syslog</a>(3), the actual date format is controlled by the syslog daemon. If logging to a file and the <i>log_year</i> option is enabled, the date will also include the year.</dd> 
<dt>hostname</dt> 
<dd>The name of the host <code>sudo</code> was run on. This field is only present when logging via <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt>progname</dt> 
<dd>The name of the program, usually <i>sudo</i> or <i>sudoedit</i>. This field is only present when logging via <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt>username</dt> 
<dd>The login name of the user who ran <code>sudo</code>.</dd> 
<dt>ttyname</dt> 
<dd>The short name of the terminal (e.g., “console”, “tty01”, or “pts/0”) <code>sudo</code> was run on, or “unknown” if there was no terminal present.</dd> 
<dt>chroot</dt> 
<dd>The root directory that the command was run in, if one was specified.</dd> 
<dt>cwd</dt> 
<dd>The current working directory that <code>sudo</code> was run in.</dd> 
<dt>runasuser</dt> 
<dd>The user the command was run as.</dd> 
<dt>runasgroup</dt> 
<dd>The group the command was run as if one was specified on the command line.</dd> 
<dt>logid</dt> 
<dd>An I/O log identifier that can be used to replay the command's output. This is only present when the <i>log_input</i> or <i>log_output</i> option is enabled.</dd> 
<dt>env_vars</dt> 
<dd>A list of environment variables specified on the command line, if specified.</dd> 
<dt>command</dt> 
<dd>The actual command that was executed, including any command line arguments.</dd>
</dl>
<p>Messages are logged using the locale specified by <i>sudoers_locale</i>, which defaults to the ‘<code>C</code>’ locale.</p> <h3>Denied command log entries</h3>
<p>If the user is not allowed to run the command, the reason for the denial will follow the user name. Possible reasons include:</p>
<dl> 
<dt>user NOT in sudoers</dt> 
<dd>The user is not listed in the <i>sudoers</i> file.</dd> 
<dt>user NOT authorized on host</dt> 
<dd>The user is listed in the <i>sudoers</i> file but is not allowed to run commands on the host.</dd> 
<dt>command not allowed</dt> 
<dd>The user is listed in the <i>sudoers</i> file for the host but they are not allowed to run the specified command.</dd> 
<dt>3 incorrect password attempts</dt> 
<dd>The user failed to enter their password after 3 tries. The actual number of tries will vary based on the number of failed attempts and the value of the <i>passwd_tries</i> option.</dd> 
<dt>a password is required</dt> 
<dd>The <code>-n</code> option was specified but a password was required.</dd> 
<dt>sorry, you are not allowed to set the following environment variables</dt> 
<dd>The user specified environment variables on the command line that were not allowed by <i>sudoers</i>.</dd>
</dl> <h3>Error log entries</h3>
<p>If an error occurs, <code>sudoers</code> will log a message and, in most cases, send a message to the administrator via email. Possible errors include:</p>
<dl> 
<dt>parse error in /etc/sudoers near line N</dt> 
<dd><code>sudoers</code> encountered an error when parsing the specified file. In some cases, the actual error may be one line above or below the line number listed, depending on the type of error.</dd> 
<dt>problem with defaults entries</dt> 
<dd>The <i>sudoers</i> file contains one or more unknown Defaults settings. This does not prevent <code>sudo</code> from running, but the <i>sudoers</i> file should be checked using <code>visudo</code>.</dd> 
<dt>timestamp owner (username): No such user</dt> 
<dd>The time stamp directory owner, as specified by the <i>timestampowner</i> setting, could not be found in the password database.</dd> 
<dt>unable to open/read /etc/sudoers</dt> 
<dd>The <i>sudoers</i> file could not be opened for reading. This can happen when the <i>sudoers</i> file is located on a remote file system that maps user-ID 0 to a different value. Normally, <code>sudoers</code> tries to open the <i>sudoers</i> file using group permissions to avoid this problem. Consider either changing the ownership of /etc/sudoers or adding an argument like “sudoers_uid=N” (where ‘N’ is the user-ID that owns the <i>sudoers</i> file) to the end of the <code>sudoers</code> <i>Plugin</i> line in the sudo.conf(5) file.</dd> 
<dt>unable to open /etc/sudoers</dt> 
<dd>The /etc/sudoers file is missing.</dd> 
<dt>/etc/sudoers is not a regular file</dt> 
<dd>The /etc/sudoers file exists but is not a regular file or symbolic link.</dd> 
<dt>/etc/sudoers is owned by uid N, should be 0</dt> 
<dd>The <i>sudoers</i> file has the wrong owner. If you wish to change the <i>sudoers</i> file owner, add “sudoers_uid=N” (where ‘N’ is the user-ID that owns the <i>sudoers</i> file) to the <code>sudoers</code> <i>Plugin</i> line in the sudo.conf(5) file.</dd> 
<dt>/etc/sudoers is world writable</dt> 
<dd>The permissions on the <i>sudoers</i> file allow all users to write to it. The <i>sudoers</i> file must not be world-writable, the default file mode is 0440 (readable by owner and group, writable by none). The default mode may be changed via the “sudoers_mode” option to the <code>sudoers</code> <i>Plugin</i> line in the sudo.conf(5) file.</dd> 
<dt>/etc/sudoers is owned by gid N, should be 1</dt> 
<dd>The <i>sudoers</i> file has the wrong group ownership. If you wish to change the <i>sudoers</i> file group ownership, add “sudoers_gid=N” (where ‘N’ is the group-ID that owns the <i>sudoers</i> file) to the <code>sudoers</code> <i>Plugin</i> line in the sudo.conf(5) file.</dd> 
<dt>unable to open /run/sudo/ts/user-ID</dt> 
<dd><code>sudoers</code> was unable to read or create the user's time stamp file. This can happen when <i>timestampowner</i> is set to a user other than <b>root</b> and the mode on /run/sudo is not searchable by group or other. The default mode for /run/sudo is 0711.</dd> 
<dt>unable to write to /run/sudo/ts/user-ID</dt> 
<dd><code>sudoers</code> was unable to write to the user's time stamp file.</dd> 
<dt>/run/sudo/ts is owned by uid X, should be Y</dt> 
<dd>The time stamp directory is owned by a user other than <i>timestampowner</i>. This can occur when the value of <i>timestampowner</i> has been changed. <code>sudoers</code> will ignore the time stamp directory until the owner is corrected.</dd> 
<dt>/run/sudo/ts is group writable</dt> 
<dd>The time stamp directory is group-writable; it should be writable only by <i>timestampowner</i>. The default mode for the time stamp directory is 0700. <code>sudoers</code> will ignore the time stamp directory until the mode is corrected.</dd>
</dl> <h3>Notes on logging via syslog</h3>
<p>By default, <code>sudoers</code> logs messages via <a href="/docs/linux/man/3-syslog/">syslog</a>(3). The <i>date</i>, <i>hostname</i>, and <i>progname</i> fields are added by the system's <a href="/docs/linux/man/3-syslog/">syslog</a>(3) function, not <code>sudoers</code> itself. As such, they may vary in format on different systems.</p>
<p>The maximum size of syslog messages varies from system to system. The <i>syslog_maxlen</i> setting can be used to change the maximum syslog message size from the default value of 980 bytes. For more information, see the description of <i>syslog_maxlen</i>.</p> <h3>Notes on logging to a file</h3>
<p>If the <i>logfile</i> option is set, <code>sudoers</code> will log to a local file, such as /var/log/sudo. When logging to a file, <code>sudoers</code> uses a format similar to <a href="/docs/linux/man/3-syslog/">syslog</a>(3), with a few important differences:</p>
<ol> <li>The <i>progname</i> field is not present.</li> <li>The <i>hostname</i> is only logged if the <i>log_host</i> option is enabled.</li> <li>The date does not include the year unless the <i>log_year</i> option is enabled.</li> <li>Lines that are longer than <i>loglinelen</i> characters (80 by default) are word-wrapped and continued on the next line with a four character indent. This makes entries easier to read for a human being, but makes it more difficult to use <a href="/docs/linux/man/1-grep/">grep</a>(1) on the log files. If the <i>loglinelen</i> option is set to 0 (or negated with a ‘<code>!</code>’), word wrap will be disabled.</li>
</ol> <h2>I/O LOGGING</h2>
<p>When I/O logging is enabled, <code>sudo</code> will runs the command in a pseudo-terminal, logging user input and/or output, depending on which <code>sudoers</code> flags are enabled. There are five distinct types of I/O that can be logged, each with a corresponding <code>sudoers</code> flag.</p>
<table> <tr> <td><b>Type</b></td> <td><b>Flag</b></td> <td><b>Description</b></td> </tr> <tr> <td>terminal input</td> <td>log_ttyin</td> <td>keystrokes entered by the user</td> </tr> <tr> <td>terminal output</td> <td>log_ttyout</td> <td>command output displayed to the screen</td> </tr> <tr> <td>standard input</td> <td>log_stdin</td> <td>input from a pipe or a file</td> </tr> <tr> <td>standard output</td> <td>log_stdout</td> <td>output to a pipe or a file</td> </tr> <tr> <td>standard error</td> <td>log_stderr</td> <td>output to a pipe or a file</td> </tr>
</table>
<p>In addition to flags described the above, the <i>log_input</i> flag and <code>LOG_INPUT</code> command tag set both <i>log_ttyin</i> and <i>log_stdin</i>. The <i>log_output</i> flag and <code>LOG_OUTPUT</code> command tag set <i>log_ttyout</i>, <i>log_stdout</i>, and <i>log_stderr</i>.</p>
<p>To capture terminal input and output, <code>sudo</code> run the command in a pseudo-terminal, logging the input and output before passing it on to the user. To capture the standard input, standard output or standard error, <code>sudo</code> uses a pipe to interpose itself between the input or output stream, logging the I/O before passing it to the other end of the pipe.</p>
<p>I/O can be logged either to the local machine or to a remote log server. For local logs, I/O is logged to the directory specified by the <i>iolog_dir</i> option (/var/log/sudo-io by default) using a unique session ID that is included in the <code>sudo</code> log line, prefixed with ‘<code>TSID=</code>’. The <i>iolog_file</i> option may be used to control the format of the session ID. For remote logs, the <i>log_servers</i> setting is used to specify one or more log servers running <code>sudo_logsrvd</code> or another server that implements the protocol described by sudo_logsrv.proto(5).</p> <h3>I/O logging pitfals</h3>
<p>When logging standard input, anything sent to the standard input will be consumed, regardless of whether or not the command run via <code>sudo</code> is actively reading the standard input. This may have unexpected results when using <code>sudo</code> in a shell script that expects to process the standard input. For example, given the following shell script:</p> <pre>#!/bin/sh
sudo echo testing
echo done</pre> <p>It will behave as expected when the script is passed to the shell as a an argument:</p> <pre>$ sh test.sh
testing
done</pre> <p>However, if the script is passed to the shell on the standard input, the ‘<code>sudo echo testing</code>’ command will consume the rest of the script. This means that the ‘<code>echo done</code>’ statement is never executed.</p> <pre>$ sh -s &lt; test.sh
testing</pre> <p>There are several ways to work around this problem:</p>
<ol> <li>Redirect the standard input from /dev/null when running a command via <code>sudo</code> that does not need to read the standard input. <pre>sudo echo testing &lt; /dev/null</pre> </li> <li>Pass the script to the shell by path name instead of via the standard input. <pre>sh test.sh</pre> </li> <li>Disable logging the standard input for commands that do not need to read the standard input. <pre>Defaults!/bin/echo !log_stdin</pre> </li>
</ol>
<p>Depending on the command, it may not be desirable to log the standard input or standard output. For example, I/O logging of commands that send or receive large amount of data via the standard output or standard input such as <a href="/docs/linux/man/1-rsync/">rsync</a>(1) and <a href="/docs/linux/man/1-tar/">tar</a>(1) could fill up the log file system with superfluous data. It is possible to disable logging of the standard input and standard output for such commands as follows:</p> <pre>Cmnd_Alias COPY_CMDS = /usr/bin/tar, /usr/bin/cpio, /usr/bin/rsync

# Log input and output but omit stdin and stdout when copying files.
Defaults log_input, log_output
Defaults!COPY_CMDS !log_stdin, !log_stdout</pre> <p>However, be aware that using the <i>log_input</i> flag or the <code>LOG_INPUT</code> command tag will also enable <i>log_stdin</i>. Likewise, the <i>log_ouput</i> flag or the <code>LOG_OUTPUT</code> command tag will enable <i>log_stdout</i> and <i>log_stderr</i>. Careful ordering of rules may be necessary to achieve the results that you expect.</p> <h3>I/O log format</h3>
<p>For both local and remote I/O logs, each log is stored in a separate directory that contains the following files:</p>
<dl> 
<dt>log</dt> 
<dd>A text file containing information about the command. The first line consists of the following colon-delimited fields: the time the command was run, the name of the user who ran <code>sudo</code>, the name of the target user, the name of the target group (optional), the terminal that <code>sudo</code> was run from, and the number of lines and columns of the terminal. The second and third lines contain the working directory the command was run from and the path name of the command itself (with arguments if present).</dd> 
<dt>log.json</dt> 
<dd>A JSON-formatted file containing information about the command. This is similar to the log file but contains additional information and is easily extensible. The log.json file will be used by <a href="/docs/linux/man/8-sudoreplay/">sudoreplay</a>(8) in preference to the log file if it exists. The file may contain the following elements: <dl> 
<dt>timestamp</dt> 
<dd>A JSON object containing time the command was run. It consists of two values, <i>seconds</i> and <i>nanoseconds</i>.</dd> 
<dt>columns</dt> 
<dd>The number of columns of the terminal the command ran on, or zero if no terminal was present.</dd> 
<dt>command</dt> 
<dd>The fully-qualified path of the command that was run.</dd> 
<dt>lines</dt> 
<dd>The number of lines of the terminal the command ran on, or zero if no terminal was present.</dd> 
<dt>runargv</dt> 
<dd>A JSON array representing the command's argument vector as passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call.</dd> 
<dt>runenv</dt> 
<dd>A JSON array representing the command's environment as passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call.</dd> 
<dt>rungid</dt> 
<dd>The group ID the command ran as. This element is only present when the user specifies a group on the command line.</dd> 
<dt>rungroup</dt> 
<dd>The name of the group the command ran as. This element is only present when the user specifies a group on the command line.</dd> 
<dt>runuid</dt> 
<dd>The user ID the command ran as.</dd> 
<dt>runuser</dt> 
<dd>The name of the user the command ran as.</dd> 
<dt>submitcwd</dt> 
<dd>The current working directory at the time <code>sudo</code> was run.</dd> 
<dt>submithost</dt> 
<dd>The name of the host the command was run on.</dd> 
<dt>submituser</dt> 
<dd>The name of the user who ran the command via <code>sudo</code>.</dd> 
<dt>ttyname</dt> 
<dd>The path name of the terminal the user invoked <code>sudo</code> from. If the command was run in a pseudo-terminal, <i>ttyname</i> will be different from the terminal the command actually ran in.</dd> </dl> </dd> 
<dt>timing</dt> 
<dd>Timing information used to replay the session. Each line consists of the I/O log entry type and amount of time since the last entry, followed by type-specific data. The I/O log entry types and their corresponding type-specific data are:  <dl> 
<dt>0</dt> 
<dd>standard input, number of bytes in the entry</dd> 
<dt>1</dt> 
<dd>standard output, number of bytes in the entry</dd> 
<dt>2</dt> 
<dd>standard error, number of bytes in the entry</dd> 
<dt>3</dt> 
<dd>terminal input, number of bytes in the entry</dd> 
<dt>4</dt> 
<dd>terminal output, number of bytes in the entry</dd> 
<dt>5</dt> 
<dd>window change, new number lines and columns</dd> 
<dt>6</dt> 
<dd>bug compatibility for <code>sudo</code> 1.8.7 terminal output</dd> 
<dt>7</dt> 
<dd>command suspend or resume, signal received</dd> </dl> </dd> 
<dt>ttyin</dt> 
<dd>Raw input from the user's terminal, exactly as it was received. This file is only present if the <i>log_input</i> or <i>log_ttyin</i> flags are set and <code>sudo</code> was run from a terminal. No post-processing is performed. For manual viewing, you may wish to convert carriage return characters in the log to line feeds. For example: ‘<code>gunzip -c ttyin | tr &quot;\r&quot; &quot;\n&quot;</code>’</dd> 
<dt>stdin</dt> 
<dd>The standard input when no terminal is present, or input redirected from a pipe or file. This file is only present if the <i>log_input</i> or <i>log_stdin</i> flags are set and the standard input is not connected to a terminal.</dd> 
<dt>ttyout</dt> 
<dd>Output from the pseudo-terminal (what the command writes to the screen). Terminal-specific post-processing is performed before the data is logged. This means that, for example, line feeds are usually converted to line feed/carriage return pairs and tabs may be expanded to spaces. This file is only present if the <i>log_output</i> or <i>log_ttyout</i> flags are set and <code>sudo</code> was run from a terminal.</dd> 
<dt>stdout</dt> 
<dd>The standard output when no terminal is present, or output redirected to a pipe or file. This file is only present if the <i>log_output</i> or <i>log_stdout</i> flags are set and the standard output is not connected to a terminal.</dd> 
<dt>stderr</dt> 
<dd>The standard error when no terminal is present, or output redirected to a pipe or file. This file is only present if the <i>log_output</i> or <i>log_stderr</i> flags are set and the standard error is not connected to a terminal.</dd>
</dl>
<p>All files other than log are compressed in gzip format unless the <i>compress_io</i> flag has been disabled. Due to buffering, it is not normally possible to display the I/O logs in real-time as the program is executing. The I/O log data will not be complete until the program run by <code>sudo</code> has exited or has been terminated by a signal. The <i>iolog_flush</i> flag can be used to disable buffering, in which case I/O log data is written to disk as soon as it is available. The output portion of an I/O log file can be viewed with the <a href="/docs/linux/man/8-sudoreplay/">sudoreplay</a>(8) utility, which can also be used to list or search the available logs.</p>
<p>User input may contain sensitive information such as passwords (even if they are not echoed to the screen), which will be stored in the log file unencrypted. In most cases, logging the command output via <i>log_output</i> or <code>LOG_OUTPUT</code> is all that is required. When logging input, consider disabling the <i>log_passwords</i> flag.</p>
<p>Since each session's I/O logs are stored in a separate directory, traditional log rotation utilities cannot be used to limit the number of I/O logs. The simplest way to limit the number of I/O is by setting the <i>maxseq</i> option to the maximum number of logs you wish to store. Once the I/O log sequence number reaches <i>maxseq</i>, it will be reset to zero and <code>sudoers</code> will truncate and reuse any existing I/O logs.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/sudo.conf</dt> 
<dd>Sudo front-end configuration</dd> 
<dt>/etc/sudoers</dt> 
<dd>List of who can run what</dd> 
<dt>/etc/group</dt> 
<dd>Local groups file</dd> 
<dt>/etc/netgroup</dt> 
<dd>List of network groups</dd> 
<dt>/var/log/sudo-io</dt> 
<dd>I/O log files</dd> 
<dt>/run/sudo/ts</dt> 
<dd>Directory containing time stamps for the <code>sudoers</code> security policy</dd> 
<dt>/var/lib/sudo/lectured</dt> 
<dd>Directory containing lecture status files for the <code>sudoers</code> security policy</dd> 
<dt>/etc/environment</dt> 
<dd>Initial environment for <code>-i</code> mode on AIX and Linux systems</dd>
</dl> <h2>EXAMPLES</h2>
<p>Below are example <i>sudoers</i> file entries. Admittedly, some of these are a bit contrived. First, we allow a few environment variables to pass and then define our <i>aliases</i>:</p> <pre># Run X applications through sudo; HOME is used to find the
# .Xauthority file.  Other programs use HOME to locate configuration
# files and this may lead to privilege escalation!
Defaults env_keep += &quot;DISPLAY HOME&quot;

# User alias specification
User_Alias	FULLTIMERS = millert, mikef, dowdy
User_Alias	PARTTIMERS = bostley, jwfox, crawl
User_Alias	WEBADMIN = will, wendy, wim

# Runas alias specification
Runas_Alias	OP = root, operator
Runas_Alias	DB = oracle, sybase
Runas_Alias	ADMINGRP = adm, oper

# Host alias specification
Host_Alias	SPARC = bigtime, eclipse, moet, anchor :\
		SGI = grolsch, dandelion, black :\
		ALPHA = widget, thalamus, foobar :\
		HPPA = boa, nag, python
Host_Alias	CUNETS = 128.138.0.0/255.255.0.0
Host_Alias	CSNETS = 128.138.243.0, 128.138.204.0/24, 128.138.242.0
Host_Alias	SERVERS = primary, mail, www, ns
Host_Alias	CDROM = orion, perseus, hercules

# Cmnd alias specification
Cmnd_Alias	DUMPS = /usr/bin/mt, /usr/sbin/dump, /usr/sbin/rdump,\
			/usr/sbin/restore, /usr/sbin/rrestore,\
			sha224:0GomF8mNN3wlDt1HD9XldjJ3SNgpFdbjO1+NsQ== \
			/home/operator/bin/start_backups
Cmnd_Alias	KILL = /usr/bin/kill
Cmnd_Alias	PRINTING = /usr/sbin/lpc, /usr/bin/lprm
Cmnd_Alias	SHUTDOWN = /usr/sbin/shutdown
Cmnd_Alias	HALT = /usr/sbin/halt
Cmnd_Alias	REBOOT = /usr/sbin/reboot
Cmnd_Alias	SHELLS = /usr/bin/sh, /usr/bin/csh, /usr/bin/ksh,\
			 /usr/local/bin/tcsh, /usr/bin/rsh,\
			 /usr/local/bin/zsh
Cmnd_Alias	SU = /usr/bin/su
Cmnd_Alias	PAGERS = /usr/bin/more, /usr/bin/pg, /usr/bin/less</pre> <p>Here we override some of the compiled in default values. We want <code>sudo</code> to log via <a href="/docs/linux/man/3-syslog/">syslog</a>(3) using the <i>auth</i> facility in all cases and for commands to be run with the target user's home directory as the working directory. We don't want to subject the full time staff to the <code>sudo</code> lecture. User <b>millert</b> need not provide a password and we don't want to reset the <code>LOGNAME</code> or <code>USER</code> environment variables when running commands as <b>root</b>. Additionally, on the machines in the <code>SERVERS</code> <i>Host_Alias</i>, we keep an additional local log file and make sure we log the year in each log line since the log entries will be kept around for several years. Lastly, we disable shell escapes for the commands in the PAGERS <i>Cmnd_Alias</i> (/usr/bin/more, /usr/bin/pg and /usr/bin/less). This will not effectively constrain users with <code>sudo</code> <b>ALL</b> privileges.</p> <pre># Override built-in defaults
Defaults		syslog=auth,runcwd=~
Defaults&gt;root		!set_logname
Defaults:FULLTIMERS	!lecture
Defaults:millert	!authenticate
Defaults@SERVERS	log_year, logfile=/var/log/sudo.log
Defaults!PAGERS		noexec</pre> <p>The <i>User specification</i> is the part that actually determines who may run what.</p> <pre>root		ALL = (ALL) ALL
%wheel		ALL = (ALL) ALL</pre> <p>We let <b>root</b> and any user in group <b>wheel</b> run any command on any host as any user.</p> <pre>FULLTIMERS	ALL = NOPASSWD: ALL</pre> <p>Full time sysadmins (<b>millert</b>, <b>mikef</b>, and <b>dowdy</b>) may run any command on any host without authenticating themselves.</p> <pre>PARTTIMERS	ALL = ALL</pre> <p>Part time sysadmins <b>bostley</b>, <b>jwfox</b>, and <b>crawl</b>) may run any command on any host but they must authenticate themselves first (since the entry lacks the <code>NOPASSWD</code> tag).</p> <pre>jack		CSNETS = ALL</pre> <p>The user <b>jack</b> may run any command on the machines in the <code>CSNETS</code> alias (the networks 128.138.243.0, 128.138.204.0, and 128.138.242.0). Of those networks, only 128.138.204.0 has an explicit netmask (in CIDR notation) indicating it is a class C network. For the other networks in <code>CSNETS</code>, the local machine's netmask will be used during matching.</p> <pre>lisa		CUNETS = ALL</pre> <p>The user <b>lisa</b> may run any command on any host in the <code>CUNETS</code> alias (the class B network 128.138.0.0).</p> <pre>operator	ALL = DUMPS, KILL, SHUTDOWN, HALT, REBOOT, PRINTING,\
		sudoedit /etc/printcap, /usr/oper/bin/</pre> <p>The <b>operator</b> user may run commands limited to simple maintenance. Here, those are commands related to backups, killing processes, the printing system, shutting down the system, and any commands in the directory /usr/oper/bin/. One command in the <code>DUMPS</code> Cmnd_Alias includes a sha224 digest, /home/operator/bin/start_backups. This is because the directory containing the script is writable by the operator user. If the script is modified (resulting in a digest mismatch) it will no longer be possible to run it via <code>sudo</code>.</p> <pre>joe		ALL = /usr/bin/su operator</pre> <p>The user <b>joe</b> may only <a href="/docs/linux/man/1-su/">su</a>(1) to operator.</p> <pre>pete		HPPA = /usr/bin/passwd [A-Za-z]*, !/usr/bin/passwd *root*

%opers		ALL = (: ADMINGRP) /usr/sbin/</pre> <p>Users in the <b>opers</b> group may run commands in /usr/sbin/ as themselves with any group in the <code>ADMINGRP</code> <i>Runas_Alias</i> (the <b>adm</b> and <b>oper</b> groups).</p>
<p>The user <b>pete</b> is allowed to change anyone's password except for <b>root</b> on the <code>HPPA</code> machines. Because command line arguments are matched as a single, concatenated string, the ‘<code>*</code>’ wildcard will match <i>multiple</i> words. This example assumes that <a href="/docs/linux/man/1-passwd/">passwd</a>(1) does not take multiple user names on the command line. On systems with GNU <a href="/docs/linux/man/3-getopt/">getopt</a>(3), options to <a href="/docs/linux/man/1-passwd/">passwd</a>(1) may be specified after the user argument. As a result, this rule will also allow:</p> <pre>passwd username --expire</pre> <p>which may not be desirable.</p> <pre>bob		SPARC = (OP) ALL : SGI = (OP) ALL</pre> <p>The user <b>bob</b> may run anything on the <code>SPARC</code> and <code>SGI</code> machines as any user listed in the <code>OP</code> <i>Runas_Alias</i> (<b>root</b> and <b>operator</b>.)</p> <pre>jim		+biglab = ALL</pre> <p>The user <b>jim</b> may run any command on machines in the <i>biglab</i> netgroup. <code>sudo</code> knows that “biglab” is a netgroup due to the ‘<code>+</code>’ prefix.</p> <pre>+secretaries	ALL = PRINTING, /usr/bin/adduser, /usr/bin/rmuser</pre> <p>Users in the <b>secretaries</b> netgroup need to help manage the printers as well as add and remove users, so they are allowed to run those commands on all machines.</p> <pre>fred		ALL = (DB) NOPASSWD: ALL</pre> <p>The user <b>fred</b> can run commands as any user in the <code>DB</code> <i>Runas_Alias</i> (<b>oracle</b> or <b>sybase</b>) without giving a password.</p> <pre>john		ALPHA = /usr/bin/su [!-]*, !/usr/bin/su *root*</pre> <p>On the <code>ALPHA</code> machines, user <b>john</b> may su to anyone except <b>root</b> but he is not allowed to specify any options to the <a href="/docs/linux/man/1-su/">su</a>(1) command.</p> <pre>jen		ALL, !SERVERS = ALL</pre> <p>The user <b>jen</b> may run any command on any machine except for those in the <code>SERVERS</code> <i>Host_Alias</i> (primary, mail, www, and ns).</p> <pre>jill		SERVERS = /usr/bin/, !SU, !SHELLS</pre> <p>For any machine in the <code>SERVERS</code> <i>Host_Alias</i>, <b>jill</b> may run any commands in the directory /usr/bin/ except for those commands belonging to the <code>SU</code> and <code>SHELLS</code> <i>Cmnd_Aliases</i>. While not specifically mentioned in the rule, the commands in the <code>PAGERS</code> <i>Cmnd_Alias</i> all reside in /usr/bin and have the <i>noexec</i> option set.</p> <pre>steve		CSNETS = (operator) /usr/local/op_commands/</pre> <p>The user <b>steve</b> may run any command in the directory /usr/local/op_commands/ but only as user operator.</p> <pre>matt		valkyrie = KILL</pre> <p>On his personal workstation, valkyrie, <b>matt</b> needs to be able to kill hung processes.</p> <pre>WEBADMIN	www = (www) ALL, (root) /usr/bin/su www</pre> <p>On the host www, any user in the <code>WEBADMIN</code> <i>User_Alias</i> (will, wendy, and wim), may run any command as user www (which owns the web pages) or simply <a href="/docs/linux/man/1-su/">su</a>(1) to www.</p> <pre>ALL		CDROM = NOPASSWD: /sbin/umount /CDROM,\
		/sbin/mount -o nosuid\,nodev /dev/cd0a /CDROM</pre> <p>Any user may mount or unmount a CD-ROM on the machines in the CDROM <i>Host_Alias</i> (orion, perseus, hercules) without entering a password. This is a bit tedious for users to type, so it is a prime candidate for encapsulating in a shell script.</p> <h2>SECURITY NOTES</h2> <h3>Limitations of the ‘!’ operator</h3>
<p>It is generally not effective to “subtract” commands from <b>ALL</b> using the ‘<code>!</code>’ operator. A user can trivially circumvent this by copying the desired command to a different name and then executing that. For example:</p> <pre>bill	ALL = ALL, !SU, !SHELLS</pre> <p>Doesn't really prevent <b>bill</b> from running the commands listed in <code>SU</code> or <code>SHELLS</code> since he can simply copy those commands to a different name, or use a shell escape from an editor or other program. Therefore, these kind of restrictions should be considered advisory at best (and reinforced by policy).</p>
<p>In general, if a user has sudo <b>ALL</b> there is nothing to prevent them from creating their own program that gives them a <b>root</b> shell (or making their own copy of a shell) regardless of any ‘<code>!</code>’ elements in the user specification.</p> <h3>Security implications of <i>fast_glob</i></h3>
<p>If the <i>fast_glob</i> option is in use, it is not possible to reliably negate commands where the path name includes globbing (aka wildcard) characters. This is because the C library's <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) function cannot resolve relative paths. While this is typically only an inconvenience for rules that grant privileges, it can result in a security issue for rules that subtract or revoke privileges.</p>
<p>For example, given the following <i>sudoers</i> file entry:</p> <pre>john	ALL = /usr/bin/passwd [a-zA-Z0-9]*, /usr/bin/chsh [a-zA-Z0-9]*,\
              /usr/bin/chfn [a-zA-Z0-9]*, !/usr/bin/* root</pre> <p>User <b>john</b> can still run ‘<code>/usr/bin/passwd root</code>’ if <i>fast_glob</i> is enabled by changing to /usr/bin and running ‘<code>./passwd root</code>’ instead.</p>
<p>Another potential issue is that when <code>sudo</code> executes the command, it must use the command or path specified by the user instead of a path listed in the <i>sudoers</i> file. This may lead to a time of check versus time of use race condition.</p> <h3>Wildcards in command arguments</h3>
<p>Command line arguments are matched as a single, concatenated string. This mean a wildcard character such as ‘<code>?</code>’ or ‘<code>*</code>’ will match across word boundaries, which may be unexpected. For example, while a sudoers entry like:</p> <pre>%operator ALL = /bin/cat /var/log/messages*</pre> <p>will allow command like:</p> <pre>$ sudo cat /var/log/messages.1</pre> <p>It will also allow:</p> <pre>$ sudo cat /var/log/messages /etc/shadow</pre> <p>which is probably not what was intended. A safer alternative is to use a regular expression for matching command line arguments. The above example can be rewritten as a regular expression:</p> <pre>%operator ALL = /bin/cat ^/var/log/messages[^[:space:]]*$</pre> <p>The regular expression will only match a single file with a name that begins with /var/log/messages and does not include any white space in the name. It is often better to do command line processing outside of the <i>sudoers</i> file in a scripting language for anything non-trivial.</p> <h3>Regular expressions in command names</h3>
<p>Using a regular expression to match a command name has the same security implications as using the <i>fast_glob</i> option:</p>
<ul> <li>It is not possible to reliably negate commands when the path name is a regular expression.</li> <li>When <code>sudo</code> executes the command, it must use the command or path specified by the user instead of a path listed in the <i>sudoers</i> file. This may lead to a time of check versus time of use race condition.</li>
</ul>
<p>These issues do not apply to rules where only the command line options are matched using a regular expression.</p> <h3>Preventing shell escapes</h3>
<p>Once <code>sudo</code> executes a program, that program is free to do whatever it pleases, including run other programs. This can be a security issue since it is not uncommon for a program to allow shell escapes, which lets a user bypass <code>sudo</code>'s access control and logging. Common programs that permit shell escapes include shells (obviously), editors, paginators, mail, and terminal programs.</p>
<p>There are four basic approaches to this problem:</p>
<dl> 
<dt>restrict</dt> 
<dd>Avoid giving users access to commands that allow the user to run arbitrary commands. Many editors have a restricted mode where shell escapes are disabled, though <code>sudoedit</code> is a better solution to running editors via <code>sudo</code>. Due to the large number of programs that offer shell escapes, restricting users to the set of programs that do not is often unworkable.</dd> 
<dt>intercept</dt> 
<dd>On most systems, <code>sudo</code>'s <i>intercept</i> functionality can be used to transparently intercept an attempt to run a new command, allow or deny it based on <i>sudoers</i> rules, and log the result. For example, this can be used to restrict the commands run from within a privileged shell or editor. However, not all programs operate correctly when <i>intercept</i> is enabled. <p>There are two underlying mechanisms that may be used to implement <i>intercept</i> mode: <i>dso</i> and <i>trace</i>. The <i>intercept_type</i> setting can be used to select between them.</p> <p>The first mechanism, <i>dso</i>, overrides the standard C library functions that are used to execute a command. It does this by setting an environment variable (usually <code>LD_PRELOAD</code>) to the path of a dynamic shared object, or shared library, containing custom versions of the <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/3-execl/">execl</a>(3), <a href="/docs/linux/man/3-execle/">execle</a>(3), <a href="/docs/linux/man/3-execlp/">execlp</a>(3), <a href="/docs/linux/man/3-execv/">execv</a>(3), <a href="/docs/linux/man/3-execvp/">execvp</a>(3), <a href="/docs/linux/man/3-execvpe/">execvpe</a>(3), and <a href="/docs/linux/man/3-system/">system</a>(3) library functions that connect back to <code>sudo</code> for a policy decision. Note, however, that this applies only to dynamically-linked executables. It is not possible to intercept commands for statically-linked executables or executables that run under binary emulation this way. Because most dynamic loaders ignore <code>LD_PRELOAD</code> (or the equivalent) when running set-user-ID and set-group-ID programs, <code>sudoers</code> will not permit such programs to be run in <i>intercept</i> mode by default. The <i>dso</i> mechanism is incompatible with <code>sudo</code>'s SELinux RBAC support (but see below). SELinux disables <code>LD_PRELOAD</code> by default and interferes with file descriptor inheritance, which <code>sudo</code> relies on.</p> <p>The second mechanism, <i>trace</i>, is available on Linux systems that support <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filtering. It uses <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) and <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) to intercept the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call instead of pre-loading a dynamic shared object. Both static and dynamic executables are supported and it is compatible with <code>sudo</code>'s SELinux RBAC mode. Functions utilizing the <a href="/docs/linux/man/2-execveat/">execveat</a>(2) system call, such as <a href="/docs/linux/man/3-fexecve/">fexecve</a>(3), are not currently intercepted. Programs that rely on <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) themselves, such as debuggers and system call tracers (such as <a href="/docs/linux/man/1-strace/">strace</a>(1) and truss(1)) will be unable to function if <i>intercept</i> is enabled in <i>trace</i> mode. This same restriction applies to the <i>log_subcmds</i> sudoers option.</p> <p>The <i>intercept</i> feature is known to work on Solaris, *BSD, Linux, macOS, HP-UX 11.x and AIX 5.3 and above. It should be supported on most operating systems that support the <code>LD_PRELOAD</code> environment variable or an equivalent. It is not possible to intercept shell built-in commands or restrict the ability to read or write sensitive files from within a shell.</p> <p>To enable intercept mode on a per-command basis, use the <code>INTERCEPT</code> tag as documented in the User Specification section above. Here is that example again:</p> <pre>chuck	research = INTERCEPT: ALL</pre> <p>This allows user <b>chuck</b> to run any command on the machine “research” in intercept mode. Any commands run via shell escapes will be validated and logged by <code>sudo</code>. If you are unsure whether or not your system is capable of supporting <i>intercept</i>, you can always just try it out and check whether or not external commands run via a shell are logged when <i>intercept</i> is enabled.</p> <p>There is an inherent race condition between when a command is checked against <code>sudoers</code> rules and when it is actually executed. If a user is allowed to run arbitrary commands, they may be able to change the <a href="/docs/linux/man/2-execve/">execve</a>(2) arguments in the program after the <code>sudoers</code> policy check has completed but before the new command is executed. Starting with version 1.9.12, the <i>trace</i> method will verify that the command and its arguments have not changed after <a href="/docs/linux/man/2-execve/">execve</a>(2) has completed but before execution of the new program has had a chance to run. This is not the case with the <i>dso</i> method. See the description of the <i>intercept_verify</i> setting for more information.</p> </dd> 
<dt>log</dt> 
<dd>There are two separate but related ways to log additional commands. The first is to enable I/O logging using the <i>log_output</i> flag. This will log the command's output but will not create an event log entry when the additional command is run. The second is to enable the <i>log_subcmds</i> flag in <i>sudoers</i> which will create an event log entry every time a new command is run. If I/O logging is also enabled, the log entry will include a time offset into the I/O log to indicate when the command was run. This offset can be passed to the <a href="/docs/linux/man/8-sudoreplay/">sudoreplay</a>(8) utility to replay the I/O log at the exact moment when the command was run. The <i>log_subcmds</i> flag uses the same mechanism as <i>intercept</i> (see above) and has the same limitations.</dd> 
<dt>noexec</dt> 
<dd><code>sudo</code>'s <i>noexec</i> functionality can be used to prevent a program run by <code>sudo</code> from executing any other programs. On most systems, it uses the same <code>LD_PRELOAD</code> mechanism as <i>intercept</i> (see above) and thus the same caveats apply. The <i>noexec</i> functionality is capable of blocking execution of commands run via the <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/3-execl/">execl</a>(3), <a href="/docs/linux/man/3-execle/">execle</a>(3), <a href="/docs/linux/man/3-execlp/">execlp</a>(3), exect(3), <a href="/docs/linux/man/3-execv/">execv</a>(3), execveat(3), <a href="/docs/linux/man/3-execvp/">execvP</a>(3), <a href="/docs/linux/man/3-execvp/">execvp</a>(3), <a href="/docs/linux/man/3-execvpe/">execvpe</a>(3), <a href="/docs/linux/man/3-fexecve/">fexecve</a>(3), <a href="/docs/linux/man/3-popen/">popen</a>(3), <a href="/docs/linux/man/3-posix_spawn/">posix_spawn</a>(3), <a href="/docs/linux/man/3-posix_spawnp/">posix_spawnp</a>(3), <a href="/docs/linux/man/3-system/">system</a>(3), and <a href="/docs/linux/man/3-wordexp/">wordexp</a>(3) functions. On Linux, a <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filter is used to implement <i>noexec</i>. On Solaris 10 and higher, <i>noexec</i> uses Solaris privileges instead of the <code>LD_PRELOAD</code> environment variable. <p>To enable <i>noexec</i> for a command, use the <code>NOEXEC</code> tag as documented in the User Specification section above. Here is that example again:</p> <pre>aaron	shanty = NOEXEC: /usr/bin/more, /usr/bin/vi</pre> <p>This allows user <b>aaron</b> to run /usr/bin/more and /usr/bin/vi with <i>noexec</i> enabled. This will prevent those two commands from executing other commands (such as a shell). If you are unsure whether or not your system is capable of supporting <i>noexec</i> you can always just try it out and check whether shell escapes work when <i>noexec</i> is enabled.</p> </dd>
</dl>
<p>Restricting shell escapes is not a panacea. Programs running as <b>root</b> are still capable of many potentially hazardous operations (such as changing or overwriting files) that could lead to unintended privilege escalation. In the specific case of an editor, a safer approach is to give the user permission to run <code>sudoedit</code> (see below).</p> <h3>Secure editing</h3>
<p>The <code>sudoers</code> plugin includes <code>sudoedit</code> support which allows users to securely edit files with the editor of their choice. As <code>sudoedit</code> is a built-in command, it must be specified in the <i>sudoers</i> file without a leading path. However, it may take command line arguments just as a normal command does. Wildcards used in <i>sudoedit</i> command line arguments are expected to be path names, so a forward slash (‘<code>/</code>’) will not be matched by a wildcard.</p>
<p>Unlike other <code>sudo</code> commands, the editor is run with the permissions of the invoking user and with the environment unmodified. More information may be found in the description of the <code>-e</code> option in <a href="/docs/linux/man/8-sudo/">sudo</a>(8).</p>
<p>For example, to allow user operator to edit the “message of the day” file on any machine:</p> <pre>operator ALL = sudoedit /etc/motd</pre> <p>The operator user then runs <code>sudoedit</code> as follows:</p> <pre>$ sudoedit /etc/motd</pre> <p>The editor will run as the operator user, not <b>root</b>, on a temporary copy of /etc/motd. After the file has been edited, /etc/motd will be updated with the contents of the temporary copy.</p>
<p>Users should <i>never</i> be granted <code>sudoedit</code> permission to edit a file that resides in a directory the user has write access to, either directly or via a wildcard. If the user has write access to the directory it is possible to replace the legitimate file with a link to another file, allowing the editing of arbitrary files. To prevent this, starting with version 1.8.16, symbolic links will not be followed in writable directories and <code>sudoedit</code> will refuse to edit a file located in a writable directory unless the <i>sudoedit_checkdir</i> option has been disabled or the invoking user is <b>root</b>. Additionally, in version 1.8.15 and higher, <code>sudoedit</code> will refuse to open a symbolic link unless either the <i>sudoedit_follow</i> option is enabled or the <i>sudoedit</i> command is prefixed with the <code>FOLLOW</code> tag in the <i>sudoers</i> file.</p> <h3>Time stamp file checks</h3>
<p><code>sudoers</code> will check the ownership of its time stamp directory (/run/sudo/ts by default) and ignore the directory's contents if it is not owned by <b>root</b> or if it is writable by a user other than <b>root</b>. Older versions of <code>sudo</code> stored time stamp files in /tmp; this is no longer recommended as it may be possible for a user to create the time stamp themselves on systems that allow unprivileged users to change the ownership of files they create.</p>
<p>While the time stamp directory <i>should</i> be cleared at reboot time, not all systems contain a /run or /var/run directory. To avoid potential problems, <code>sudoers</code> will ignore time stamp files that date from before the machine booted on systems where the boot time is available.</p>
<p>Some systems with graphical desktop environments allow unprivileged users to change the system clock. Since <code>sudoers</code> relies on the system clock for time stamp validation, it may be possible on such systems for a user to run <code>sudo</code> for longer than <i>timestamp_timeout</i> by setting the clock back. To combat this, <code>sudoers</code> uses a monotonic clock (which never moves backwards) for its time stamps if the system supports it.</p>
<p><code>sudoers</code> will not honor time stamps set far in the future. Time stamps with a date greater than current_time + 2 * <code>TIMEOUT</code> will be ignored and <code>sudoers</code> will log and complain.</p>
<p>If the <i>timestamp_type</i> option is set to “tty”, the time stamp record includes the device number of the terminal the user authenticated with. This provides per-terminal granularity but time stamp records may still outlive the user's session.</p>
<p>Unless the <i>timestamp_type</i> option is set to “global”, the time stamp record also includes the session ID of the process that last authenticated. This prevents processes in different terminal sessions from using the same time stamp record. On systems where a process's start time can be queried, the start time of the session leader is recorded in the time stamp record. If no terminal is present or the <i>timestamp_type</i> option is set to “ppid”, the start time of the parent process is used instead. In most cases this will prevent a time stamp record from being reused without the user entering a password when logging out and back in again.</p> <h2>DEBUGGING</h2>
<p>Versions 1.8.4 and higher of the <code>sudoers</code> plugin support a flexible debugging framework that can help track down what the plugin is doing internally if there is a problem. This can be configured in the sudo.conf(5) file.</p>
<p>The <code>sudoers</code> plugin uses the same debug flag format as the <code>sudo</code> front-end: <i>subsystem</i>@<i>priority</i>.</p>
<p>The priorities used by <code>sudoers</code>, in order of decreasing severity, are: <i>crit</i>, <i>err</i>, <i>warn</i>, <i>notice</i>, <i>diag</i>, <i>info</i>, <i>trace</i>, and <i>debug</i>. Each priority, when specified, also includes all priorities higher than it. For example, a priority of <i>notice</i> would include debug messages logged at <i>notice</i> and higher.</p>
<p>The following subsystems are used by the <code>sudoers</code> plugin:</p>
<dl> 
<dt><i>alias</i></dt> 
<dd><i>User_Alias</i>, <i>Runas_Alias</i>, <i>Host_Alias</i> and <i>Cmnd_Alias</i> processing</dd> 
<dt><i>all</i></dt> 
<dd>matches every subsystem</dd> 
<dt><i>audit</i></dt> 
<dd>BSM and Linux audit code</dd> 
<dt><i>auth</i></dt> 
<dd>user authentication</dd> 
<dt><i>defaults</i></dt> 
<dd><i>sudoers</i> file <i>Defaults</i> settings</dd> 
<dt><i>env</i></dt> 
<dd>environment handling</dd> 
<dt><i>ldap</i></dt> 
<dd>LDAP-based sudoers</dd> 
<dt><i>logging</i></dt> 
<dd>logging support</dd> 
<dt><i>match</i></dt> 
<dd>matching of users, groups, hosts, and netgroups in the <i>sudoers</i> file</dd> 
<dt><i>netif</i></dt> 
<dd>network interface handling</dd> 
<dt><i>nss</i></dt> 
<dd>network service switch handling in <code>sudoers</code></dd> 
<dt><i>parser</i></dt> 
<dd><i>sudoers</i> file parsing</dd> 
<dt><i>perms</i></dt> 
<dd>permission setting</dd> 
<dt><i>plugin</i></dt> 
<dd>The equivalent of <i>main</i> for the plugin.</dd> 
<dt><i>pty</i></dt> 
<dd>pseudo-terminal related code</dd> 
<dt><i>rbtree</i></dt> 
<dd>redblack tree internals</dd> 
<dt><i>sssd</i></dt> 
<dd>SSSD-based sudoers</dd> 
<dt><i>util</i></dt> 
<dd>utility functions</dd>
</dl>
<p>For example:</p> <pre>Debug sudoers.so /var/log/sudoers_debug match@info,nss@info</pre> <p>For more information, see the sudo.conf(5) manual.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-su/">su</a>(1), <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3), <a href="/docs/linux/man/3-glob/">glob</a>(3), <a href="/docs/linux/man/3-mktemp/">mktemp</a>(3), <a href="/docs/linux/man/3-strftime/">strftime</a>(3), sudo.conf(5), sudo_logsrv.proto(5), sudo_plugin(5), sudoers.ldap(5), <a href="/docs/linux/man/5-sudoers_timestamp/">sudoers_timestamp</a>(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8), <a href="/docs/linux/man/8-sudo_logsrvd/">sudo_logsrvd</a>(8), <a href="/docs/linux/man/8-visudo/">visudo</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>CAVEATS</h2>
<p>The <i>sudoers</i> file should <b>always</b> be edited by the <code>visudo</code> utility which locks the file and checks for syntax errors. If <i>sudoers</i> contains syntax errors, <code>sudo</code> may refuse to run, which is a serious problem if <code>sudo</code> is your only method of obtaining superuser privileges. Recent versions of <code>sudoers</code> will attempt to recover after a syntax error by ignoring the rest of the line after encountering an error. Older versions of <code>sudo</code> will not run if <i>sudoers</i> contains a syntax error.</p>
<p>When using netgroups of machines (as opposed to users), if you store fully qualified host name in the netgroup (as is usually the case), you either need to have the machine's host name be fully qualified as returned by the <i>hostname</i> command or use the <i>fqdn</i> option in <i>sudoers</i>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>sudoers</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>sudo</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
