---
title: "sudo_plugin(5)"
name: "sudo_plugin"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sudo_plugin/"
description: "sudo_plugin – Sudo Plugin API"
---

<p><code>sudo_plugin</code> – Sudo Plugin API</p> <h2>DESCRIPTION</h2>
<p>Starting with version 1.8, <code>sudo</code> supports a plugin API for policy and session logging. Plugins may be compiled as dynamic shared objects (the default on systems that support them) or compiled statically into the <code>sudo</code> binary itself. By default, the <code>sudoers</code> plugin provides audit, security policy and I/O logging capabilities. Via the plugin API, <code>sudo</code> can be configured to use alternate plugins provided by third parties. The plugins to be used are specified in the sudo.conf(5) file.</p>
<p>The API is versioned with a major and minor number. The minor version number is incremented when additions are made. The major number is incremented when incompatible changes are made. A plugin should be check the version passed to it and make sure that the major version matches.</p>
<p>The plugin API is defined by the <code>&lt;sudo_plugin.h&gt;</code> header file.</p> <h3>Policy plugin API</h3>
<p>A policy plugin must declare and populate a <var>struct policy_plugin</var> in the global scope. This structure contains pointers to the functions that implement the <code>sudo</code> policy checks. The name of the symbol should be specified in sudo.conf(5) along with a path to the plugin so that <code>sudo</code> can load it.</p> <pre>struct policy_plugin {
#define SUDO_POLICY_PLUGIN     1
    unsigned int type; /* always SUDO_POLICY_PLUGIN */
    unsigned int version; /* always SUDO_API_VERSION */
    int (*open)(unsigned int version, sudo_conv_t conversation,
        sudo_printf_t sudo_plugin_printf, char * const settings[],
        char * const user_info[], char * const user_env[],
        char * const plugin_options[], const char **errstr);
    void (*close)(int exit_status, int error);
    int (*show_version)(int verbose);
    int (*check_policy)(int argc, char * const argv[],
        char *env_add[], char **command_info[],
        char **argv_out[], char **user_env_out[], const char **errstr);
    int (*list)(int argc, char * const argv[], int verbose,
        const char *user, const char **errstr);
    int (*validate)(const char **errstr);
    void (*invalidate)(int rmcred);
    int (*init_session)(struct passwd *pwd, char **user_env[],
        const char **errstr);
    void (*register_hooks)(int version,
       int (*register_hook)(struct sudo_hook *hook));
    void (*deregister_hooks)(int version,
       int (*deregister_hook)(struct sudo_hook *hook));
    struct sudo_plugin_event * (*event_alloc)(void);
};</pre> <p>A <var>struct policy_plugin</var> has the following fields:</p>
<dl> 
<dt><var>type</var></dt> 
<dd>The <var>type</var> field should always be set to SUDO_POLICY_PLUGIN.</dd> 
<dt><var>version</var></dt> 
<dd>The <var>version</var> field should be set to <code>SUDO_API_VERSION</code>. <p>This allows <code>sudo</code> to determine the API version the plugin was built against.</p> </dd> 
<dt><var>open</var></dt> 
<dd> <pre>int (*open)(unsigned int version, sudo_conv_t conversation,
    sudo_printf_t sudo_plugin_printf, char * const settings[],
    char * const user_info[], char * const user_env[],
    char * const plugin_options[], const char **errstr);</pre> <p>Returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>version</var></dt> 
<dd>The version passed in by <code>sudo</code> allows the plugin to determine the major and minor version number of the plugin API supported by <code>sudo</code>.</dd> 
<dt><var>conversation</var></dt> 
<dd>A pointer to the <code>conversation</code>() function that can be used by the plugin to interact with the user (see Conversation API for details). Returns 0 on success and -1 on failure.</dd> 
<dt><var>sudo_plugin_printf</var></dt> 
<dd>A pointer to a <code>printf</code>()-style function that may be used to display informational or error messages (see Conversation API for details). Returns the number of characters printed on success and -1 on failure.</dd> 
<dt><var>settings</var></dt> 
<dd>A vector of user-supplied <code>sudo</code> settings in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. These settings correspond to options the user specified when running <code>sudo</code>. As such, they will only be present when the corresponding option has been specified on the command line. <p>When parsing <var>settings</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>The following values may be set by <code>sudo</code>:</p> <dl> 
<dt>bsdauth_type=string</dt> 
<dd>Authentication type, if specified by the <code>-a</code> option, to use on systems where BSD authentication is supported.</dd> 
<dt>closefrom=number</dt> 
<dd>If specified, the user has requested via the <code>-C</code> option that <code>sudo</code> close all files descriptors with a value of <i>number</i> or higher. The plugin may optionally pass this, or another value, back in the <var>command_info</var> list.</dd> 
<dt>cmnd_chroot=string</dt> 
<dd>The root directory (see <a href="/docs/linux/man/2-chroot/">chroot</a>(2)) to run the command in, as specified by the user via the <code>-R</code> option. The plugin may ignore or restrict the user's ability to specify a new root directory. Only available starting with API version 1.16.</dd> 
<dt>cmnd_cwd=string</dt> 
<dd>The working directory to run the command in, as specified by the user via the <code>-D</code> option. The plugin may ignore or restrict the user's ability to specify a new working directory. Only available starting with API version 1.16.</dd> 
<dt>debug_flags=string</dt> 
<dd>A debug file path name followed by a space and a comma-separated list of debug flags that correspond to the plugin's <i>Debug</i> entry in sudo.conf(5), if there is one. The flags are passed to the plugin exactly as they appear in sudo.conf(5). The syntax used by <code>sudo</code> and the <code>sudoers</code> plugin is <i>subsystem</i>@<i>priority</i> but a plugin is free to use a different format so long as it does not include a comma (‘<code>,</code>’). Prior to <code>sudo</code> 1.8.12, there was no way to specify plugin-specific <i>debug_flags</i> so the value was always the same as that used by the <code>sudo</code> front-end and did not include a path name, only the flags themselves. As of version 1.7 of the plugin interface, <code>sudo</code> will only pass <i>debug_flags</i> if sudo.conf(5) contains a plugin-specific <i>Debug</i> entry.</dd> 
<dt>ignore_ticket=bool</dt> 
<dd>Set to true if the user specified the <code>-k</code> option along with a command, indicating that the user wishes to ignore any cached authentication credentials. <i>implied_shell</i> to true. This allows <code>sudo</code> with no arguments to be used similarly to <a href="/docs/linux/man/1-su/">su</a>(1). If the plugin does not to support this usage, it may return a value of -2 from the <code>check_policy</code>() function, which will cause <code>sudo</code> to print a usage message and exit.</dd> 
<dt>implied_shell=bool</dt> 
<dd>If the user does not specify a program on the command line, <code>sudo</code> will pass the plugin the path to the user's shell and set <i>implied_shell</i>.</dd> 
<dt>intercept_ptrace=bool</dt> 
<dd>Indicates whether or not the system supports intercept mode using <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2). This is currently only true for Linux systems that support <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filtering and the “trap” action. Other systems will use a dynamic shared object to implement intercept. Only available starting with API version 1.19.</dd> 
<dt>intercept_setid=bool</dt> 
<dd>Indicates whether or not the system supports running set-user-ID and set-group-ID binaries in intercept mode. This is currently only true for Linux systems that support <a href="/docs/linux/man/2-seccomp/">seccomp</a>(2) filtering and the “trap” action. On systems that use a dynamic shared object to implement intercept, the dynamic linker (ld.so or the equivalent) will disable preloading of shared objects when executing a set-user-ID or set-group-ID binary. This will disable intercept mode for that program and any other programs that it executes. The policy plugin may refuse to execute a set-user-ID or set-group-ID binary in intercept mode to avoid this. Only available starting with API version 1.19.</dd> 
<dt>login_class=string</dt> 
<dd>BSD login class to use when setting resource limits and nice value, if specified by the <code>-c</code> option.</dd> 
<dt>login_shell=bool</dt> 
<dd>Set to true if the user specified the <code>-i</code> option, indicating that the user wishes to run a login shell.</dd> 
<dt>max_groups=int</dt> 
<dd>The maximum number of groups a user may belong to. This will only be present if there is a corresponding setting in sudo.conf(5).</dd> 
<dt>network_addrs=list</dt> 
<dd>A space-separated list of IP network addresses and netmasks in the form “addr/netmask”, e.g., “192.168.1.2/255.255.255.0”. The address and netmask pairs may be either IPv4 or IPv6, depending on what the operating system supports. If the address contains a colon (‘<code>:</code>’), it is an IPv6 address, else it is IPv4.</dd> 
<dt>noninteractive=bool</dt> 
<dd>Set to true if the user specified the <code>-n</code> option, indicating that <code>sudo</code> should operate in non-interactive mode. The plugin may reject a command run in non-interactive mode if user interaction is required.</dd> 
<dt>plugin_dir=string</dt> 
<dd>The default plugin directory used by the <code>sudo</code> front-end. This is the default directory set at compile time and may not correspond to the directory the running plugin was loaded from. It may be used by a plugin to locate support files.</dd> 
<dt>plugin_path=string</dt> 
<dd>The path name of plugin loaded by the <code>sudo</code> front-end. The path name will be a fully-qualified unless the plugin was statically compiled into <code>sudo</code>.</dd> 
<dt>preserve_environment=bool</dt> 
<dd>Set to true if the user specified the <code>-E</code> option, indicating that the user wishes to preserve the environment.</dd> 
<dt>preserve_groups=bool</dt> 
<dd>Set to true if the user specified the <code>-P</code> option, indicating that the user wishes to preserve the group vector instead of setting it based on the runas user.</dd> 
<dt>progname=string</dt> 
<dd>The command name that sudo was run as, typically “sudo” or “sudoedit”.</dd> 
<dt>prompt=string</dt> 
<dd>The prompt to use when requesting a password, if specified via the <code>-p</code> option.</dd> 
<dt>remote_host=string</dt> 
<dd>The name of the remote host to run the command on, if specified via the <code>-h</code> option. Support for running the command on a remote host is meant to be implemented via a helper program that is executed in place of the user-specified command. The <code>sudo</code> front-end is only capable of executing commands on the local host. Only available starting with API version 1.4.</dd> 
<dt>run_shell=bool</dt> 
<dd>Set to true if the user specified the <code>-s</code> option, indicating that the user wishes to run a shell.</dd> 
<dt>runas_group=string</dt> 
<dd>The group name or group-ID to run the command as, if specified via the <code>-g</code> option.</dd> 
<dt>runas_user=string</dt> 
<dd>The user name or user-ID to run the command as, if specified via the <code>-u</code> option.</dd> 
<dt>selinux_role=string</dt> 
<dd>SELinux role to use when executing the command, if specified by the <code>-r</code> option.</dd> 
<dt>selinux_type=string</dt> 
<dd>SELinux type to use when executing the command, if specified by the <code>-t</code> option.</dd> 
<dt>set_home=bool</dt> 
<dd>Set to true if the user specified the <code>-H</code> option. If true, set the <code>HOME</code> environment variable to the target user's home directory.</dd> 
<dt>sudoedit=bool</dt> 
<dd>Set to true when the <code>-e</code> option is specified or if invoked as <code>sudoedit</code>. The plugin shall substitute an editor into <var>argv</var> in the <code>check_policy</code>() function or return -2 with a usage error if the plugin does not support <i>sudoedit</i>. For more information, see the <code>check_policy</code>() section.</dd> 
<dt>timeout=string</dt> 
<dd>Command timeout specified by the user via the <code>-T</code> option. Not all plugins support command timeouts and the ability of the user to set a timeout may be restricted by policy. The format of the timeout string is plugin-specific.</dd> 
<dt>update_ticket=bool</dt> 
<dd>Set to false if the user specified the <code>-N</code> option, indicating that the user wishes to avoid updating any cached authentication credentials. Only available starting with API version 1.20.</dd> </dl> <p>Additional settings may be added in the future so the plugin should silently ignore settings that it does not recognize.</p> </dd> 
<dt><var>user_info</var></dt> 
<dd>A vector of information about the user running the command in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>user_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>The following values may be set by <code>sudo</code>:</p> <dl> 
<dt>cols=int</dt> 
<dd>The number of columns the user's terminal supports. If there is no terminal device available, a default value of 80 is used.</dd> 
<dt>cwd=string</dt> 
<dd>The user's current working directory.</dd> 
<dt>egid=gid_t</dt> 
<dd>The effective group-ID of the user invoking <code>sudo</code>.</dd> 
<dt>euid=uid_t</dt> 
<dd>The effective user-ID of the user invoking <code>sudo</code>.</dd> 
<dt>gid=gid_t</dt> 
<dd>The real group-ID of the user invoking <code>sudo</code>.</dd> 
<dt>groups=list</dt> 
<dd>The user's supplementary group list formatted as a string of comma-separated group-IDs.</dd> 
<dt>host=string</dt> 
<dd>The local machine's hostname as returned by the <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2) system call.</dd> 
<dt>lines=int</dt> 
<dd>The number of lines the user's terminal supports. If there is no terminal device available, a default value of 24 is used.</dd> 
<dt>pgid=int</dt> 
<dd>The ID of the process group that the running <code>sudo</code> process is a member of. Only available starting with API version 1.2.</dd> 
<dt>pid=int</dt> 
<dd>The process ID of the running <code>sudo</code> process. Only available starting with API version 1.2.</dd> 
<dt>ppid=int</dt> 
<dd>The parent process ID of the running <code>sudo</code> process. Only available starting with API version 1.2.</dd> 
<dt>rlimit_as=soft,hard</dt> 
<dd>The maximum size to which the process's address space may grow (in bytes), if supported by the operating system. The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_core=soft,hard</dt> 
<dd>The largest size core dump file that may be created (in bytes). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_cpu=soft,hard</dt> 
<dd>The maximum amount of CPU time that the process may use (in seconds). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_data=soft,hard</dt> 
<dd>The maximum size of the data segment for the process (in bytes). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_fsize=soft,hard</dt> 
<dd>The largest size file that the process may create (in bytes). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_locks=soft,hard</dt> 
<dd>The maximum number of locks that the process may establish, if supported by the operating system. The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_memlock=soft,hard</dt> 
<dd>The maximum size that the process may lock in memory (in bytes), if supported by the operating system. The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_nofile=soft,hard</dt> 
<dd>The maximum number of files that the process may have open. The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_nproc=soft,hard</dt> 
<dd>The maximum number of processes that the user may run simultaneously. The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_rss=soft,hard</dt> 
<dd>The maximum size to which the process's resident set size may grow (in bytes). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>rlimit_stack=soft,hard</dt> 
<dd>The maximum size to which the process's stack may grow (in bytes). The soft and hard limits are separated by a comma. A value of “infinity” indicates that there is no limit. Only available starting with API version 1.16.</dd> 
<dt>sid=int</dt> 
<dd>The session ID of the running <code>sudo</code> process or 0 if <code>sudo</code> is not part of a POSIX job control session. Only available starting with API version 1.2.</dd> 
<dt>tcpgid=int</dt> 
<dd>The ID of the foreground process group associated with the terminal device associated with the <code>sudo</code> process or 0 if there is no terminal present. Only available starting with API version 1.2.</dd> 
<dt>tty=string</dt> 
<dd>The path to the user's terminal device, if one exists. This entry is only present if the user has a terminal device associated with the session.</dd> 
<dt>ttydev=dev_t</dt> 
<dd>The number of the user's terminal device, if one exists, formatted as a <var>long long</var> value. This entry is only present if the user has a terminal device associated with the session. Only available starting with API version 1.22.</dd> 
<dt>uid=uid_t</dt> 
<dd>The real user-ID of the user invoking <code>sudo</code>.</dd> 
<dt>umask=octal</dt> 
<dd>The invoking user's file creation mask. Only available starting with API version 1.10.</dd> 
<dt>user=string</dt> 
<dd>The name of the user invoking <code>sudo</code>.</dd> </dl> </dd> 
<dt><var>user_env</var></dt> 
<dd>The user's environment in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>user_env</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>plugin_options</var></dt> 
<dd>Any (non-comment) strings immediately after the plugin path are passed as arguments to the plugin. These arguments are split on a white space boundary and are passed to the plugin in the form of a <code>NULL</code>-terminated array of strings. If no arguments were specified, <var>plugin_options</var> will be the <code>NULL</code> pointer. <p>The <var>plugin_options</var> parameter is only available starting with API version 1.2. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>plugin_options</var>. Failure to do so may result in a crash.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>open</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>close</var></dt> 
<dd> <pre>void (*close)(int exit_status, int error);</pre> <p>The <code>close</code>() function is called when <code>sudo</code> is finished, shortly before it exits. Starting with API version 1.15, <code>close</code>() is called regardless of whether or not a command was actually executed. This makes it possible for plugins to perform cleanup even when a command was not run. It is not possible to tell whether a command was run based solely on the arguments passed to the <code>close</code>() function. To determine if a command was actually run, the plugin must keep track of whether or not the <code>check_policy</code>() function returned successfully.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>exit_status</var></dt> 
<dd>The command's exit status, as returned by the <a href="/docs/linux/man/2-wait/">wait</a>(2) system call, or zero if no command was run. The value of <var>exit_status</var> is undefined if <var>error</var> is non-zero.</dd> 
<dt><var>error</var></dt> 
<dd>If the command could not be executed, this is set to the value of <var>errno</var> set by the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call. The plugin is responsible for displaying error information via the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function. If the command was successfully executed, the value of <var>error</var> is zero.</dd> </dl> <p>If no <code>close</code>() function is defined, no I/O logging plugins are loaded, and neither the <i>timeout</i> nor <i>use_pty</i> options are set in the <var>command_info</var> list, the <code>sudo</code> front-end may execute the command directly instead of running it as a child process.</p> </dd> 
<dt><var>show_version</var></dt> 
<dd> <pre>int (*show_version)(int verbose);</pre> <p>The <code>show_version</code>() function is called by <code>sudo</code> when the user specifies the <code>-V</code> option. The plugin may display its version information to the user via the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function using <code>SUDO_CONV_INFO_MSG</code>. If the user requests detailed version information, the <var>verbose</var> flag will be non-zero.</p> <p>Returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error, although the return value is currently ignored.</p> </dd> 
<dt><var>check_policy</var></dt> 
<dd> <pre>int (*check_policy)(int argc, char * const argv[], char *env_add[],
    char **command_info[], char **argv_out[], char **user_env_out[],
    const char **errstr);</pre> <p>The <code>check_policy</code>() function is called by <code>sudo</code> to determine whether the user is allowed to run the specified commands.</p> <p>If the <i>sudoedit</i> option was enabled in the <var>settings</var> array passed to the <code>open</code>() function, the user has requested <i>sudoedit</i> mode. <i>sudoedit</i> is a mechanism for editing one or more files where an editor is run with the user's credentials instead of with elevated privileges. <code>sudo</code> achieves this by creating user-writable temporary copies of the files to be edited and then overwriting the originals with the temporary copies after editing is complete. If the plugin supports <i>sudoedit</i>, it must set <i>sudoedit=true</i> in the <var>command_info</var> list. The plugin is responsible for choosing the editor to be used, potentially from a variable in the user's environment, such as <code>EDITOR</code>, and should be stored in <var>argv_out</var> (environment variables may include command line options). The files to be edited should be copied from <var>argv</var> to <var>argv_out</var>, separated from the editor and its arguments by a ‘<code>--</code>’ element. The ‘<code>--</code>’ will be removed by <code>sudo</code> before the editor is executed. The plugin may also set <i>sudoedit_nfiles</i> to the number of files to be edited in the <var>command_info</var> list; this will only be used by the <code>sudo</code> front-end starting with API version 1.21.</p> <p>The <code>check_policy</code>() function returns 1 if the command is allowed, 0 if not allowed, -1 for a general error, or -2 for a usage error or if <i>sudoedit</i> was specified but is unsupported by the plugin. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>argc</var></dt> 
<dd>The number of elements in <var>argv</var>, not counting the final <code>NULL</code> pointer.</dd> 
<dt><var>argv</var></dt> 
<dd>The argument vector describing the command the user wishes to run, in the same form as what would be passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call. The vector is terminated by a <code>NULL</code> pointer.</dd> 
<dt><var>env_add</var></dt> 
<dd>Additional environment variables specified by the user on the command line in the form of a <code>NULL</code>-terminated vector of “name=value” strings. The plugin may reject the command if one or more variables are not allowed to be set, or it may silently ignore such variables. <p>When parsing <var>env_add</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>command_info</var></dt> 
<dd>Information about the command being run in the form of “name=value” strings. These values are used by <code>sudo</code> to set the execution environment when running a command. The plugin is responsible for creating and populating the vector, which must be terminated with a <code>NULL</code> pointer. The following values are recognized by <code>sudo</code>: <dl> 
<dt>apparmor_profile=string</dt> 
<dd>AppArmor profile to transition to when executing the command. Only available starting with API version 1.19.</dd> 
<dt>chroot=string</dt> 
<dd>The root directory to use when running the command.</dd> 
<dt>closefrom=number</dt> 
<dd>If specified, <code>sudo</code> will close all files descriptors with a value of <i>number</i> or higher.</dd> 
<dt>command=string</dt> 
<dd>Fully qualified path to the command to be executed.</dd> 
<dt>cwd=string</dt> 
<dd>The current working directory to change to when executing the command. If <code>sudo</code> is unable to change to the new working directory, the command will not be run unless <i>cwd_optional</i> is also set (see below).</dd> 
<dt>cwd_optional=bool</dt> 
<dd>If set, <code>sudo</code> will treat an inability to change to the new working directory as a non-fatal error. This setting has no effect unless <i>cwd</i> is also set.</dd> 
<dt>exec_background=bool</dt> 
<dd>By default, <code>sudo</code> runs a command as the foreground process as long as <code>sudo</code> itself is running in the foreground. When <i>exec_background</i> is enabled and the command is being run in a pseudo-terminal (due to I/O logging or the <i>use_pty</i> setting), the command will be run as a background process. Attempts to read from the controlling terminal (or to change terminal settings) will result in the command being suspended with the <code>SIGTTIN</code> signal (or <code>SIGTTOU</code> in the case of terminal settings). If this happens when <code>sudo</code> is a foreground process, the command will be granted the controlling terminal and resumed in the foreground with no user intervention required. The advantage of initially running the command in the background is that <code>sudo</code> need not read from the terminal unless the command explicitly requests it. Otherwise, any terminal input must be passed to the command, whether it has required it or not (the kernel buffers terminals so it is not possible to tell whether the command really wants the input). This is different from historic <code>sudo</code> behavior or when the command is not being run in a pseudo-terminal. <p>For this to work seamlessly, the operating system must support the automatic restarting of system calls. Unfortunately, not all operating systems do this by default, and even those that do may have bugs. For example, macOS fails to restart the <code>tcgetattr</code>() and <code>tcsetattr</code>() system calls (this is a bug in macOS). Furthermore, because this behavior depends on the command stopping with the <code>SIGTTIN</code> or <code>SIGTTOU</code> signals, programs that catch these signals and suspend themselves with a different signal (usually <code>SIGTOP</code>) will not be automatically foregrounded. Some versions of the linux <a href="/docs/linux/man/1-su/">su</a>(1) command behave this way. Because of this, a plugin should not set <i>exec_background</i> unless it is explicitly enabled by the administrator and there should be a way to enabled or disable it on a per-command basis.</p> <p>This setting has no effect unless I/O logging is enabled or <i>use_pty</i> is enabled.</p> </dd> 
<dt>execfd=number</dt> 
<dd>If specified, <code>sudo</code> will use the fexecve(2) system call to execute the command instead of <a href="/docs/linux/man/2-execve/">execve</a>(2). The specified <i>number</i> must refer to an open file descriptor.</dd> 
<dt>intercept=bool</dt> 
<dd>If set, <code>sudo</code> will intercept attempts to execute a subsequent command and perform a policy check via the policy plugin's <code>check_policy</code>() function to determine whether or not the command is permitted. This can be used to prevent shell escapes on supported platforms but it has a number of limitations. See <b>Preventing shell escapes</b> in <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5) for details. Only available starting with API version 1.18.</dd> 
<dt>intercept_verify=bool</dt> 
<dd>If set, <code>sudo</code> will attempt to verify that a command run in intercept mode has the expected path name, command line arguments and environment. This setting has no effect unless <i>use_ptrace</i> is also enabled. Only available starting with API version 1.20.</dd> 
<dt>iolog_compress=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should compress the log data. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_group=string</dt> 
<dd>The group that will own newly created I/O log files and directories. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_mode=octal</dt> 
<dd>The file permission mode to use when creating I/O log files and directories. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_user=string</dt> 
<dd>The user that will own newly created I/O log files and directories. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_path=string</dt> 
<dd>Fully qualified path to the file or directory in which I/O log is to be stored. This is a hint to the I/O logging plugin which may choose to ignore it. If no I/O logging plugin is loaded, this setting has no effect.</dd> 
<dt>iolog_stdin=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should log the standard input if it is not connected to a terminal device. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_stdout=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should log the standard output if it is not connected to a terminal device. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_stderr=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should log the standard error if it is not connected to a terminal device. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_ttyin=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should log all terminal input. This only includes input typed by the user and not from a pipe or redirected from a file. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>iolog_ttyout=bool</dt> 
<dd>Set to true if the I/O logging plugins, if any, should log all terminal output. This only includes output to the screen, not output to a pipe or file. This is a hint to the I/O logging plugin which may choose to ignore it.</dd> 
<dt>login_class=string</dt> 
<dd>BSD login class to use when setting resource limits and nice value (optional). This option is only set on systems that support login classes.</dd> 
<dt>nice=int</dt> 
<dd>Nice value (priority) to use when executing the command. The nice value, if specified, overrides the priority associated with the <i>login_class</i> on BSD systems.</dd> 
<dt>log_subcmds=bool</dt> 
<dd>If set, <code>sudo</code> will call the audit plugin's <code>accept</code>() function to log when the command runs a subsequent command, if supported by the system. If <i>intercept</i> is also specified, <i>log_subcmds</i> will be ignored. See <b>Preventing shell escapes</b> in <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5) for more information. Only available starting with API version 1.18.</dd> 
<dt>noexec=bool</dt> 
<dd>If set, prevent the command from executing other programs.</dd> 
<dt>preserve_fds=list</dt> 
<dd>A comma-separated list of file descriptors that should be preserved, regardless of the value of the <i>closefrom</i> setting. Only available starting with API version 1.5.</dd> 
<dt>preserve_groups=bool</dt> 
<dd>If set, <code>sudo</code> will preserve the user's group vector instead of initializing the group vector based on <i>runas_user</i>.</dd> 
<dt>rlimit_as=soft,hard</dt> 
<dd>The maximum size to which the process's address space may grow (in bytes), if supported by the operating system. The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_core=soft,hard</dt> 
<dd>The largest size core dump file that may be created (in bytes). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_cpu=soft,hard</dt> 
<dd>The maximum amount of CPU time that the process may use (in seconds). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_data=soft,hard</dt> 
<dd>The maximum size of the data segment for the process (in bytes). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_fsize=soft,hard</dt> 
<dd>The largest size file that the process may create (in bytes). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_locks=soft,hard</dt> 
<dd>The maximum number of locks that the process may establish, if supported by the operating system. The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_memlock=soft,hard</dt> 
<dd>The maximum size that the process may lock in memory (in bytes), if supported by the operating system. The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_nofile=soft,hard</dt> 
<dd>The maximum number of files that the process may have open. The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_nproc=soft,hard</dt> 
<dd>The maximum number of processes that the user may run simultaneously. The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_rss=soft,hard</dt> 
<dd>The maximum size to which the process's resident set size may grow (in bytes). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>rlimit_stack=soft,hard</dt> 
<dd>The maximum size to which the process's stack may grow (in bytes). The soft and hard limits are separated by a comma. If only a single value is specified, both the hard and soft limits are set. A value of “infinity” indicates that there is no limit. A value of “user” will cause the invoking user's resource limit to be preserved. A value of “default” will cause the target user's default resource limit to be used on systems that allow per-user resource limits to be configured. Only available starting with API version 1.18.</dd> 
<dt>runas_egid=gid</dt> 
<dd>Effective group-ID to run the command as. If not specified, the value of <i>runas_gid</i> is used.</dd> 
<dt>runas_euid=uid</dt> 
<dd>Effective user-ID to run the command as. If not specified, the value of <i>runas_uid</i> is used.</dd> 
<dt>runas_gid=gid</dt> 
<dd>Group-ID to run the command as.</dd> 
<dt>runas_group=string</dt> 
<dd>The name of the group the command will run as, if it is different from the <i>runas_user</i>'s default group. This value is provided for auditing purposes only, the <code>sudo</code> front-end uses <i>runas_egid</i> and <i>runas_gid</i> when executing the command.</dd> 
<dt>runas_groups=list</dt> 
<dd>The supplementary group vector to use for the command in the form of a comma-separated list of group-IDs. If <i>preserve_groups</i> is set, this option is ignored.</dd> 
<dt>runas_uid=uid</dt> 
<dd>User-ID to run the command as.</dd> 
<dt>runas_user=string</dt> 
<dd>The name of the user the command will run as, which should correspond to <i>runas_euid</i> (or <i>runas_uid</i> if <i>runas_euid</i> is not set). This value is provided for auditing purposes only, the <code>sudo</code> front-end uses <i>runas_euid</i> and <i>runas_uid</i> when executing the command.</dd> 
<dt>selinux_role=string</dt> 
<dd>SELinux role to use when executing the command.</dd> 
<dt>selinux_type=string</dt> 
<dd>SELinux type to use when executing the command.</dd> 
<dt>set_utmp=bool</dt> 
<dd>Create a utmp (or utmpx) entry when a pseudo-terminal is allocated. By default, the new entry will be a copy of the user's existing utmp entry (if any), with the tty, time, type, and pid fields updated.</dd> 
<dt>sudoedit=bool</dt> 
<dd>Set to true when in <i>sudoedit</i> mode. The plugin may enable <i>sudoedit</i> mode even if <code>sudo</code> was not invoked as <code>sudoedit</code>. This allows the plugin to perform command substitution and transparently enable <i>sudoedit</i> when the user attempts to run an editor.</dd> 
<dt>sudoedit_checkdir=bool</dt> 
<dd>Set to false to disable directory writability checks in <code>sudoedit</code>. By default, <code>sudoedit</code> 1.8.16 and higher will check all directory components of the path to be edited for writability by the invoking user. Symbolic links will not be followed in writable directories and <code>sudoedit</code> will refuse to edit a file located in a writable directory. These restrictions are not enforced when <code>sudoedit</code> is run by root. The <i>sudoedit_checkdir</i> option can be set to false to disable this check. Only available starting with API version 1.8.</dd> 
<dt>sudoedit_follow=bool</dt> 
<dd>Set to true to allow <code>sudoedit</code> to edit files that are symbolic links. By default, <code>sudoedit</code> 1.8.15 and higher will refuse to open a symbolic link. The <i>sudoedit_follow</i> option can be used to restore the older behavior and allow <code>sudoedit</code> to open symbolic links. Only available starting with API version 1.8.</dd> 
<dt>sudoedit_nfiles=number</dt> 
<dd>The number of files to be edited by the user. If present, this is will be used by the <code>sudo</code> front-end to determine which elements of the <var>argv_out</var> vector are files to be edited. The ‘<code>--</code>’ element must immediately precede the first file to be edited. If <i>sudoedit_nfiles</i> is not specified, the <code>sudo</code> front-end will use the position of the ‘<code>--</code>’ element to determine where the file list begins. Only available starting with API version 1.21.</dd> 
<dt>timeout=int</dt> 
<dd>Command timeout. If non-zero then when the timeout expires the command will be killed.</dd> 
<dt>umask=octal</dt> 
<dd>The file creation mask to use when executing the command. This value may be overridden by PAM or login.conf on some systems unless the <i>umask_override</i> option is also set.</dd> 
<dt>umask_override=bool</dt> 
<dd>Force the value specified by the <i>umask</i> option to override any umask set by PAM or login.conf.</dd> 
<dt>use_ptrace=bool</dt> 
<dd>If set, <code>sudo</code> will use <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) to implement intercept mode if supported by the system. This setting has no effect unless <i>intercept</i> is also set. Only available starting with API version 1.19.</dd> 
<dt>use_pty=bool</dt> 
<dd>Allocate a pseudo-terminal to run the command in, regardless of whether or not I/O logging is in use. By default, <code>sudo</code> will only run the command in a pseudo-terminal when an I/O log plugin is loaded.</dd> 
<dt>utmp_user=string</dt> 
<dd>User name to use when constructing a new utmp (or utmpx) entry when <i>set_utmp</i> is enabled. This option can be used to set the user field in the utmp entry to the user the command runs as rather than the invoking user. If not set, <code>sudo</code> will base the new entry on the invoking user's existing entry.</dd> </dl> <p>Unsupported values will be ignored.</p> </dd> 
<dt><var>argv_out</var></dt> 
<dd>The <code>NULL</code>-terminated argument vector to pass to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call when executing the command. The plugin is responsible for allocating and populating the vector.</dd> 
<dt><var>user_env_out</var></dt> 
<dd>The <code>NULL</code>-terminated environment vector to use when executing the command. The plugin is responsible for allocating and populating the vector.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>check_policy</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>list</var></dt> 
<dd> <pre>int (*list)(int argc, char * const argv[], int verbose,
    const char *user, const char **errstr);</pre> <p>List available privileges for the invoking user. Returns 1 on success, 0 on failure, and -1 on error. On error, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>Privileges should be output via the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function using <code>SUDO_CONV_INFO_MSG</code>.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>argc</var></dt> 
<dd>The number of elements in <var>argv</var>, not counting the final <code>NULL</code> pointer.</dd> 
<dt><var>argv</var></dt> 
<dd>If non-<code>NULL</code>, an argument vector describing a command the user wishes to check against the policy in the same form as what would be passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call. If the command is permitted by the policy, the fully-qualified path to the command should be displayed along with any command line arguments.</dd> 
<dt><var>verbose</var></dt> 
<dd>Flag indicating whether to list in verbose mode or not.</dd> 
<dt><var>user</var></dt> 
<dd>The name of a different user to list privileges for if the policy allows it. If <code>NULL</code>, the plugin should list the privileges of the invoking user.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>list</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>validate</var></dt> 
<dd> <pre>int (*validate)(const char **errstr);</pre> <p>The <code>validate</code>() function is called when <code>sudo</code> is run with the <code>-v</code> option. For policy plugins such as <code>sudoers</code> that cache authentication credentials, this function will validate and cache the credentials.</p> <p>The <code>validate</code>() function should be <code>NULL</code> if the plugin does not support credential caching.</p> <p>Returns 1 on success, 0 on failure, and -1 on error. On error, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>errstr</var></dt> 
<dd>If the <code>validate</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>invalidate</var></dt> 
<dd> <pre>void (*invalidate)(int rmcred);</pre> <p>The <code>invalidate</code>() function is called when <code>sudo</code> is run with the <code>-k</code> or <code>-K</code> option. For policy plugins such as <code>sudoers</code> that cache authentication credentials, this function will invalidate the credentials. If the <var>rmcred</var> flag is non-zero, the plugin may remove the credentials instead of simply invalidating them.</p> <p>The <code>invalidate</code>() function should be <code>NULL</code> if the plugin does not support credential caching.</p> </dd> 
<dt><var>init_session</var></dt> 
<dd> <pre>int (*init_session)(struct passwd *pwd, char **user_env[],
    const char **errstr);</pre> <p>The <code>init_session</code>() function is called before <code>sudo</code> sets up the execution environment for the command. It is run in the parent <code>sudo</code> process before any user-ID or group-ID changes. This can be used to perform session setup that is not supported by <var>command_info</var>, such as opening the PAM session. The <code>close</code>() function can be used to tear down the session that was opened by <code>init_session</code>().</p> <p>Returns 1 on success, 0 on failure, and -1 on error. On error, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>pwd</var></dt> 
<dd>If the user-ID the command will run as was found in the password database, <var>pwd</var> will describe that user, otherwise it will be <code>NULL</code>.</dd> 
<dt><var>user_env_out</var></dt> 
<dd>The <code>NULL</code>-terminated environment vector to use when executing the command. This is the same string passed back to the front-end via the Policy Plugin's <var>user_env_out</var> parameter. If the <code>init_session</code>() function needs to modify the user environment, it should update the pointer stored in <var>user_env_out</var>. The expected use case is to merge the contents of the PAM environment (if any) with the contents of <var>user_env_out</var>. The <var>user_env_out</var> parameter is only available starting with API version 1.2. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>user_env_out</var>. Failure to do so may result in a crash.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>init_session</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>register_hooks</var></dt> 
<dd> <pre>void (*register_hooks)(int version,
   int (*register_hook)(struct sudo_hook *hook));</pre> <p>The <code>register_hooks</code>() function is called by the sudo front-end to register any hooks the plugin needs. If the plugin does not support hooks, <var>register_hooks</var> should be set to the <code>NULL</code> pointer.</p> <p>The <var>version</var> argument describes the version of the hooks API supported by the <code>sudo</code> front-end.</p> <p>The <code>register_hook</code>() function should be used to register any supported hooks the plugin needs. It returns 0 on success, 1 if the hook type is not supported, and -1 if the major version in <var>struct sudo_hook</var> does not match the front-end's major hook API version.</p> <p>See the Hook function API section below for more information about hooks.</p> <p>The <code>register_hooks</code>() function is only available starting with API version 1.2. If the <code>sudo</code> front-end doesn't support API version 1.2 or higher, <code>register_hooks</code>() will not be called.</p> </dd> 
<dt><var>deregister_hooks</var></dt> 
<dd> <pre>void (*deregister_hooks)(int version,
   int (*deregister_hook)(struct sudo_hook *hook));</pre> <p>The <code>deregister_hooks</code>() function is called by the sudo front-end to deregister any hooks the plugin has registered. If the plugin does not support hooks, <var>deregister_hooks</var> should be set to the <code>NULL</code> pointer.</p> <p>The <var>version</var> argument describes the version of the hooks API supported by the <code>sudo</code> front-end.</p> <p>The <code>deregister_hook</code>() function should be used to deregister any hooks that were put in place by the <code>register_hook</code>() function. If the plugin tries to deregister a hook that the front-end does not support, <code>deregister_hook</code>() will return an error.</p> <p>See the Hook function API section below for more information about hooks.</p> <p>The <code>deregister_hooks</code>() function is only available starting with API version 1.2. If the <code>sudo</code> front-end doesn't support API version 1.2 or higher, <code>deregister_hooks</code>() will not be called.</p> </dd> 
<dt><var>event_alloc</var></dt> 
<dd> <pre>struct sudo_plugin_event * (*event_alloc)(void);</pre> <p>The <code>event_alloc</code>() function is used to allocate a <var>struct sudo_plugin_event</var> which provides access to the main <code>sudo</code> event loop. Unlike the other fields, the <var>event_alloc</var> pointer is filled in by the <code>sudo</code> front-end, not by the plugin.</p> <p>See the Event API section below for more information about events.</p> <p>The <code>event_alloc</code>() function is only available starting with API version 1.15. If the <code>sudo</code> front-end doesn't support API version 1.15 or higher, <var>event_alloc</var> will not be set.</p> </dd>
</dl>
<p><i>Policy Plugin Version Macros</i></p> <pre>/* Plugin API version major/minor. */
#define SUDO_API_VERSION_MAJOR 1
#define SUDO_API_VERSION_MINOR 13
#define SUDO_API_MKVERSION(x, y) ((x &lt;&lt; 16) | y)
#define SUDO_API_VERSION SUDO_API_MKVERSION(SUDO_API_VERSION_MAJOR,\
                                            SUDO_API_VERSION_MINOR)

/* Getters and setters for API version */
#define SUDO_API_VERSION_GET_MAJOR(v) ((v) &gt;&gt; 16)
#define SUDO_API_VERSION_GET_MINOR(v) ((v) &amp; 0xffff)
#define SUDO_API_VERSION_SET_MAJOR(vp, n) do { \
    *(vp) = (*(vp) &amp; 0x0000ffff) | ((n) &lt;&lt; 16); \
} while(0)
#define SUDO_API_VERSION_SET_MINOR(vp, n) do { \
    *(vp) = (*(vp) &amp; 0xffff0000) | (n); \
} while(0)</pre> <h3>I/O plugin API</h3> <pre>struct io_plugin {
#define SUDO_IO_PLUGIN 2
    unsigned int type; /* always SUDO_IO_PLUGIN */
    unsigned int version; /* always SUDO_API_VERSION */
    int (*open)(unsigned int version, sudo_conv_t conversation,
        sudo_printf_t sudo_plugin_printf, char * const settings[],
        char * const user_info[], char * const command_info[],
        int argc, char * const argv[], char * const user_env[],
        char * const plugin_options[], const char **errstr);
    void (*close)(int exit_status, int error); /* wait status or error */
    int (*show_version)(int verbose);
    int (*log_ttyin)(const char *buf, unsigned int len,
        const char **errstr);
    int (*log_ttyout)(const char *buf, unsigned int len,
        const char **errstr);
    int (*log_stdin)(const char *buf, unsigned int len,
        const char **errstr);
    int (*log_stdout)(const char *buf, unsigned int len,
        const char **errstr);
    int (*log_stderr)(const char *buf, unsigned int len,
        const char **errstr);
    void (*register_hooks)(int version,
       int (*register_hook)(struct sudo_hook *hook));
    void (*deregister_hooks)(int version,
       int (*deregister_hook)(struct sudo_hook *hook));
    int (*change_winsize)(unsigned int lines, unsigned int cols,
        const char **errstr);
    int (*log_suspend)(int signo, const char **errstr);
    struct sudo_plugin_event * (*event_alloc)(void);
};</pre> <p>When an I/O plugin is loaded, <code>sudo</code> runs the command in a pseudo-terminal. This makes it possible to log the input and output from the user's session. If any of the standard input, standard output, or standard error do not correspond to a tty, <code>sudo</code> will open a pipe to capture the I/O for logging before passing it on.</p>
<p>The <code>log_ttyin</code>() function receives the raw user input from the terminal device (this will include input even when echo is disabled, such as when a password is read). The <code>log_ttyout</code>() function receives output from the pseudo-terminal that is suitable for replaying the user's session at a later time. The <code>log_stdin</code>(), <code>log_stdout</code>(), and <code>log_stderr</code>() functions are only called if the standard input, standard output, or standard error respectively correspond to something other than a tty.</p>
<p>Any of the logging functions may be set to the <code>NULL</code> pointer if no logging is to be performed. If the open function returns 0, no I/O will be sent to the plugin.</p>
<p>If a logging function returns an error (-1), the running command will be terminated and all of the plugin's logging functions will be disabled. Other I/O logging plugins will still receive any remaining input or output that has not yet been processed.</p>
<p>If an input logging function rejects the data by returning 0, the command will be terminated and the data will not be passed to the command, though it will still be sent to any other I/O logging plugins. If an output logging function rejects the data by returning 0, the command will be terminated and the data will not be written to the terminal, though it will still be sent to any other I/O logging plugins.</p>
<p>A <var>struct audit_plugin</var> has the following fields:</p>
<dl> 
<dt><var>type</var></dt> 
<dd>The <var>type</var> field should always be set to <code>SUDO_IO_PLUGIN</code>.</dd> 
<dt><var>version</var></dt> 
<dd>The <var>version</var> field should be set to <code>SUDO_API_VERSION</code>. <p>This allows <code>sudo</code> to determine the API version the plugin was built against.</p> </dd> 
<dt><var>open</var></dt> 
<dd> <pre>int (*open)(unsigned int version, sudo_conv_t conversation,
    sudo_printf_t sudo_plugin_printf, char * const settings[],
    char * const user_info[], char * const command_info[],
    int argc, char * const argv[], char * const user_env[],
    char * const plugin_options[]);</pre> <p>The <code>open</code>() function is run before the <code>log_ttyin</code>(), <code>log_ttyout</code>(), <code>log_stdin</code>(), <code>log_stdout</code>(), <code>log_stderr</code>(), <code>log_suspend</code>(), <code>change_winsize</code>(), or <code>show_version</code>() functions are called. It is only called if the version is being requested or if the policy plugin's <code>check_policy</code>() function has returned successfully. It returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>version</var></dt> 
<dd>The version passed in by <code>sudo</code> allows the plugin to determine the major and minor version number of the plugin API supported by <code>sudo</code>.</dd> 
<dt><var>conversation</var></dt> 
<dd>A pointer to the <code>conversation</code>() function that may be used by the <code>Fa</code>(<var>show_version</var>) function to display version information (see <code>show_version</code>() below). The <code>conversation</code>() function may also be used to display additional error message to the user. The <code>conversation</code>() function returns 0 on success and -1 on failure.</dd> 
<dt><var>sudo_plugin_printf</var></dt> 
<dd>A pointer to a <code>printf</code>()-style function that may be used by the <code>show_version</code>() function to display version information (see show_version below). The <code>sudo_plugin_printf</code>() function may also be used to display additional error message to the user. The <code>sudo_plugin_printf</code>() function returns number of characters printed on success and -1 on failure.</dd> 
<dt><var>settings</var></dt> 
<dd>A vector of user-supplied <code>sudo</code> settings in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. These settings correspond to options the user specified when running <code>sudo</code>. As such, they will only be present when the corresponding option has been specified on the command line. <p>When parsing <var>settings</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible settings.</p> </dd> 
<dt><var>user_info</var></dt> 
<dd>A vector of information about the user running the command in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>user_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>command_info</var></dt> 
<dd>A vector of information describing the command being run in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>command_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>argc</var></dt> 
<dd>The number of elements in <var>argv</var>, not counting the final <code>NULL</code> pointer. It can be zero, such as when <code>sudo</code> is called with the <code>-V</code> option.</dd> 
<dt><var>argv</var></dt> 
<dd>If non-<code>NULL</code>, an argument vector describing a command the user wishes to run in the same form as what would be passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call.</dd> 
<dt><var>user_env</var></dt> 
<dd>The user's environment in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>user_env</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>plugin_options</var></dt> 
<dd>Any (non-comment) strings immediately after the plugin path are treated as arguments to the plugin. These arguments are split on a white space boundary and are passed to the plugin in the form of a <code>NULL</code>-terminated array of strings. If no arguments were specified, <var>plugin_options</var> will be the <code>NULL</code> pointer. <p>The <var>plugin_options</var> parameter is only available starting with API version 1.2. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>plugin_options</var>. Failure to do so may result in a crash.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>open</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>close</var></dt> 
<dd> <pre>void (*close)(int exit_status, int error);</pre> <p>The <code>close</code>() function is called when <code>sudo</code> is finished, shortly before it exits.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>exit_status</var></dt> 
<dd>The command's exit status, as returned by the <a href="/docs/linux/man/2-wait/">wait</a>(2) system call, or zero if no command was run. The value of <var>exit_status</var> is undefined if <var>error</var> is non-zero.</dd> 
<dt><var>error</var></dt> 
<dd>If the command could not be executed, this is set to the value of <var>errno</var> set by the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call. If the command was successfully executed, the value of <var>error</var> is zero.</dd> </dl> </dd> 
<dt><var>show_version</var></dt> 
<dd> <pre>int (*show_version)(int verbose);</pre> <p>The <code>show_version</code>() function is called by <code>sudo</code> when the user specifies the <code>-V</code> option. The plugin may display its version information to the user via the <code>conversation</code>() or <code>sudo_plugin_printf</code>() function using <code>SUDO_CONV_INFO_MSG</code>. If the user requests detailed version information, the <var>verbose</var> flag will be non-zero.</p> <p>Returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error, although the return value is currently ignored.</p> </dd> 
<dt><var>log_ttyin</var></dt> 
<dd> <pre>int (*log_ttyin)(const char *buf, unsigned int len,
    const char **errstr);</pre> <p>The <code>log_ttyin</code>() function is called whenever data can be read from the user but before it is passed to the running command. This allows the plugin to reject data if it chooses to (for instance if the input contains banned content). Returns 1 if the data should be passed to the command, 0 if the data is rejected (which will terminate the running command), or -1 if an error occurred.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>buf</var></dt> 
<dd>The buffer containing user input.</dd> 
<dt><var>len</var></dt> 
<dd>The length of <var>buf</var> in bytes.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_ttyin</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>log_ttyout</var></dt> 
<dd> <pre>int (*log_ttyout)(const char *buf, unsigned int len,
    const char **errstr);</pre> <p>The <code>log_ttyout</code>() function is called whenever data can be read from the command but before it is written to the user's terminal. This allows the plugin to reject data if it chooses to (for instance if the output contains banned content). Returns 1 if the data should be passed to the user, 0 if the data is rejected (which will terminate the running command), or -1 if an error occurred.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>buf</var></dt> 
<dd>The buffer containing command output.</dd> 
<dt><var>len</var></dt> 
<dd>The length of <var>buf</var> in bytes.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_ttyout</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>log_stdin</var></dt> 
<dd> <pre>int (*log_stdin)(const char *buf, unsigned int len,
    const char **errstr);</pre> <p>The <code>log_stdin</code>() function is only used if the standard input does not correspond to a tty device. It is called whenever data can be read from the standard input but before it is passed to the running command. This allows the plugin to reject data if it chooses to (for instance if the input contains banned content). Returns 1 if the data should be passed to the command, 0 if the data is rejected (which will terminate the running command), or -1 if an error occurred.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>buf</var></dt> 
<dd>The buffer containing user input.</dd> 
<dt><var>len</var></dt> 
<dd>The length of <var>buf</var> in bytes.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_stdin</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>log_stdout</var></dt> 
<dd> <pre>int (*log_stdout)(const char *buf, unsigned int len,
    const char **errstr);</pre> <p>The <code>log_stdout</code>() function is only used if the standard output does not correspond to a tty device. It is called whenever data can be read from the command but before it is written to the standard output. This allows the plugin to reject data if it chooses to (for instance if the output contains banned content). Returns 1 if the data should be passed to the user, 0 if the data is rejected (which will terminate the running command), or -1 if an error occurred.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>buf</var></dt> 
<dd>The buffer containing command output.</dd> 
<dt><var>len</var></dt> 
<dd>The length of <var>buf</var> in bytes.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_stdout</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>log_stderr</var></dt> 
<dd> <pre>int (*log_stderr)(const char *buf, unsigned int len,
    const char **errstr);</pre> <p>The <code>log_stderr</code>() function is only used if the standard error does not correspond to a tty device. It is called whenever data can be read from the command but before it is written to the standard error. This allows the plugin to reject data if it chooses to (for instance if the output contains banned content). Returns 1 if the data should be passed to the user, 0 if the data is rejected (which will terminate the running command), or -1 if an error occurred.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>buf</var></dt> 
<dd>The buffer containing command output.</dd> 
<dt><var>len</var></dt> 
<dd>The length of <var>buf</var> in bytes.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_stderr</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>register_hooks</var></dt> 
<dd>See the Policy plugin API section for a description of <code>register_hooks</code>().</dd> 
<dt><var>deregister_hooks</var></dt> 
<dd>See the Policy plugin API section for a description of <code>deregister_hooks</code>().</dd> 
<dt><var>change_winsize</var></dt> 
<dd> <pre>int (*change_winsize)(unsigned int lines, unsigned int cols,
    const char **errstr);</pre> <p>The <code>change_winsize</code>() function is called whenever the window size of the terminal changes from the initial values specified in the <var>user_info</var> list. Returns -1 if an error occurred, in which case no further calls to <code>change_winsize</code>() will be made,</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>lines</var></dt> 
<dd>The number of lines (rows) in the re-sized terminal.</dd> 
<dt><var>cols</var></dt> 
<dd>The number of columns in the re-sized terminal.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>change_winsize</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> </dl> </dd> 
<dt><var>log_suspend</var></dt> 
<dd> <pre>int (*log_suspend)(int signo, const char **errstr);</pre> <p>The <code>log_suspend</code>() function is called whenever a command is suspended or resumed. Logging this information makes it possible to skip the period of time when the command was suspended during playback of a session. Returns -1 if an error occurred, in which case no further calls to <code>log_suspend</code>() will be made,</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>signo</var></dt> 
<dd>The signal that caused the command to be suspended, or <code>SIGCONT</code> if the command was resumed.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>log_suspend</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called. <p>The <var>errstr</var> parameter is only available starting with API version 1.15. A plugin <b>must</b> check the API version specified by the <code>sudo</code> front-end before using <var>errstr</var>. Failure to do so may result in a crash.</p> </dd> 
<dt><var>event_alloc</var></dt> 
<dd> <pre>struct sudo_plugin_event * (*event_alloc)(void);</pre> <p>The <code>event_alloc</code>() function is used to allocate a <var>struct sudo_plugin_event</var> which provides access to the main <code>sudo</code> event loop. Unlike the other fields, the <code>event_alloc</code>() pointer is filled in by the <code>sudo</code> front-end, not by the plugin.</p> <p>See the Event API section below for more information about events.</p> <p>The <code>event_alloc</code>() function is only available starting with API version 1.15. If the <code>sudo</code> front-end doesn't support API version 1.15 or higher, <code>event_alloc</code>() will not be set.</p> </dd> </dl> <p><i>I/O Plugin Version Macros</i></p> <p>Same as for the Policy plugin API.</p> </dd>
</dl> <h3>Audit plugin API</h3> <pre>/* Audit plugin close function status types. */
#define SUDO_PLUGIN_NO_STATUS           0
#define SUDO_PLUGIN_WAIT_STATUS         1
#define SUDO_PLUGIN_EXEC_ERROR          2
#define SUDO_PLUGIN_SUDO_ERROR          3

#define SUDO_AUDIT_PLUGIN 3
struct audit_plugin {
    unsigned int type; /* always SUDO_AUDIT_PLUGIN */
    unsigned int version; /* always SUDO_API_VERSION */
    int (*open)(unsigned int version, sudo_conv_t conversation,
        sudo_printf_t sudo_plugin_printf, char * const settings[],
        char * const user_info[], int submit_optind,
        char * const submit_argv[], char * const submit_envp[],
        char * const plugin_options[], const char **errstr);
    void (*close)(int status_type, int status);
    int (*accept)(const char *plugin_name,
        unsigned int plugin_type, char * const command_info[],
        char * const run_argv[], char * const run_envp[],
        const char **errstr);
    int (*reject)(const char *plugin_name, unsigned int plugin_type,
        const char *audit_msg, char * const command_info[],
        const char **errstr);
    int (*error)(const char *plugin_name, unsigned int plugin_type,
        const char *audit_msg, char * const command_info[],
        const char **errstr);
    int (*show_version)(int verbose);
    void (*register_hooks)(int version,
        int (*register_hook)(struct sudo_hook *hook));
    void (*deregister_hooks)(int version,
        int (*deregister_hook)(struct sudo_hook *hook));
    struct sudo_plugin_event * (*event_alloc)(void);
}</pre> <p>An audit plugin can be used to log successful and unsuccessful attempts to run <code>sudo</code> independent of the policy or any I/O plugins. Multiple audit plugins may be specified in sudo.conf(5).</p>
<p>A <var>struct audit_plugin</var> has the following fields:</p>
<dl> 
<dt><var>type</var></dt> 
<dd>The <var>type</var> field should always be set to <code>SUDO_AUDIT_PLUGIN</code>.</dd> 
<dt><var>version</var></dt> 
<dd>The <var>version</var> field should be set to <code>SUDO_API_VERSION</code>. <p>This allows <code>sudo</code> to determine the API version the plugin was built against.</p> </dd> 
<dt><var>open</var></dt> 
<dd> <pre>int (*open)(unsigned int version, sudo_conv_t conversation,
    sudo_printf_t sudo_plugin_printf, char * const settings[],
    char * const user_info[], int submit_optind,
    char * const submit_argv[], char * const submit_envp[],
    char * const plugin_options[], const char **errstr);</pre> <p>The audit <code>open</code>() function is run before any other <code>sudo</code> plugin API functions. This makes it possible to audit failures in the other plugins. It returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>version</var></dt> 
<dd>The version passed in by <code>sudo</code> allows the plugin to determine the major and minor version number of the plugin API supported by <code>sudo</code>.</dd> 
<dt><var>conversation</var></dt> 
<dd>A pointer to the <code>conversation</code>() function that may be used by the <code>show_version</code>() function to display version information (see <code>show_version</code>() below). The <code>conversation</code>() function may also be used to display additional error message to the user. The <code>conversation</code>() function returns 0 on success, and -1 on failure.</dd> 
<dt><var>plugin_printf</var></dt> 
<dd>A pointer to a <code>printf</code>()-style function that may be used by the <code>show_version</code>() function to display version information (see show_version below). The <code>plugin_printf</code>() function may also be used to display additional error message to the user. The <code>plugin_printf</code>() function returns number of characters printed on success and -1 on failure.</dd> 
<dt><var>settings</var></dt> 
<dd>A vector of user-supplied <code>sudo</code> settings in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. These settings correspond to options the user specified when running <code>sudo</code>. As such, they will only be present when the corresponding option has been specified on the command line. <p>When parsing <var>settings</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible settings.</p> </dd> 
<dt><var>user_info</var></dt> 
<dd>A vector of information about the user running the command in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>user_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>submit_optind</var></dt> 
<dd>The index into <var>submit_argv</var> that corresponds to the first entry that is not a command line option. If <var>submit_argv</var> only consists of options, which may be the case with the <code>-l</code> or <code>-v</code> options, <var>submit_argv</var>[<var>submit_optind</var>] will evaluate to the NULL pointer.</dd> 
<dt><var>submit_argv</var></dt> 
<dd>The argument vector <code>sudo</code> was invoked with, including all command line options. The <var>submit_optind</var> argument can be used to determine the end of the command line options.</dd> 
<dt><var>submit_envp</var></dt> 
<dd>The invoking user's environment in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>submit_envp</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>plugin_options</var></dt> 
<dd>Any (non-comment) strings immediately after the plugin path are treated as arguments to the plugin. These arguments are split on a white space boundary and are passed to the plugin in the form of a <code>NULL</code>-terminated array of strings. If no arguments were specified, <var>plugin_options</var> will be the <code>NULL</code> pointer.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>open</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>close</var></dt> 
<dd> <pre>void (*close)(int status_type, int status);</pre> <p>The <code>close</code>() function is called when <code>sudo</code> is finished, shortly before it exits.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>status_type</var></dt> 
<dd>The type of status being passed. One of <code>SUDO_PLUGIN_NO_STATUS</code>, <code>SUDO_PLUGIN_WAIT_STATUS</code>, <code>SUDO_PLUGIN_EXEC_ERROR</code> or <code>SUDO_PLUGIN_SUDO_ERROR</code>.</dd> 
<dt><var>status</var></dt> 
<dd>Depending on the value of <var>status_type</var>, this value is either ignored, the command's exit status as returned by the <a href="/docs/linux/man/2-wait/">wait</a>(2) system call, the value of <var>errno</var> set by the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call, or the value of <var>errno</var> resulting from an error in the <code>sudo</code> front-end.</dd> </dl> </dd> 
<dt><var>accept</var></dt> 
<dd> <pre>int (*accept)(const char *plugin_name, unsigned int plugin_type,
    char * const command_info[], char * const run_argv[],
    char * const run_envp[], const char **errstr);</pre> <p>The <code>accept</code>() function is called when a command or action is accepted by a policy or approval plugin. The function arguments are as follows:</p> <dl> 
<dt><var>plugin_name</var></dt> 
<dd>The name of the plugin that accepted the command or “sudo” for the <code>sudo</code> front-end.</dd> 
<dt><var>plugin_type</var></dt> 
<dd>The type of plugin that accepted the command, currently either <code>SUDO_POLICY_PLUGIN</code>, <code>SUDO_POLICY_APPROVAL</code>, or <code>SUDO_FRONT_END</code>. The <code>accept</code>() function is called multiple times--once for each policy or approval plugin that succeeds and once for the sudo front-end. When called on behalf of the sudo front-end, <var>command_info</var> may include information from an I/O logging plugin as well. <p>Typically, an audit plugin is interested in either the accept status from the <code>sudo</code> front-end or from the various policy and approval plugins, but not both. It is possible for the policy plugin to accept a command that is later rejected by an approval plugin, in which case the audit plugin's <code>accept</code>() and <code>reject</code>() functions will <i>both</i> be called.</p> </dd> 
<dt><var>command_info</var></dt> 
<dd>An optional vector of information describing the command being run in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>command_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>run_argv</var></dt> 
<dd>A <code>NULL</code>-terminated argument vector describing a command that will be run in the same form as what would be passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call.</dd> 
<dt><var>run_envp</var></dt> 
<dd>The environment the command will be run with in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>run_envp</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>accept</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>reject</var></dt> 
<dd> <pre>int (*reject)(const char *plugin_name, unsigned int plugin_type,
    const char *audit_msg, char * const command_info[],
    const char **errstr);</pre> <p>The <code>reject</code>() function is called when a command or action is rejected by a plugin. The function arguments are as follows:</p> <dl> 
<dt><var>plugin_name</var></dt> 
<dd>The name of the plugin that rejected the command.</dd> 
<dt><var>plugin_type</var></dt> 
<dd>The type of plugin that rejected the command, currently either <code>SUDO_POLICY_PLUGIN</code>, <code>SUDO_APPROVAL_PLUGIN</code>, or <code>SUDO_IO_PLUGIN</code>. <p>Unlike the <code>accept</code>() function, the <code>reject</code>() function is not called on behalf of the <code>sudo</code> front-end.</p> </dd> 
<dt><var>audit_msg</var></dt> 
<dd>An optional string describing the reason the command was rejected by the plugin. If the plugin did not provide a reason, <var>audit_msg</var> will be the <code>NULL</code> pointer.</dd> 
<dt><var>command_info</var></dt> 
<dd>An optional vector of information describing the command being run in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>command_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>reject</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>error</var></dt> 
<dd> <pre>int (*error)(const char *plugin_name, unsigned int plugin_type,
    const char *audit_msg, char * const command_info[],
    const char **errstr);</pre> <p>The <code>error</code>() function is called when a plugin or the <code>sudo</code> front-end returns an error. The function arguments are as follows:</p> <dl> 
<dt><var>plugin_name</var></dt> 
<dd>The name of the plugin that generated the error or “sudo” for the <code>sudo</code> front-end.</dd> 
<dt><var>plugin_type</var></dt> 
<dd>The type of plugin that generated the error, or <code>SUDO_FRONT_END</code> for the <code>sudo</code> front-end.</dd> 
<dt><var>audit_msg</var></dt> 
<dd>An optional string describing the plugin error. If the plugin did not provide a description, <var>audit_msg</var> will be the <code>NULL</code> pointer.</dd> 
<dt><var>command_info</var></dt> 
<dd>An optional vector of information describing the command being run in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>command_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>error</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>show_version</var></dt> 
<dd> <pre>int (*show_version)(int verbose);</pre> <p>The <code>show_version</code>() function is called by <code>sudo</code> when the user specifies the <code>-V</code> option. The plugin may display its version information to the user via the <code>conversation</code>() or <code>plugin_printf</code>() function using <code>SUDO_CONV_INFO_MSG</code>. If the user requests detailed version information, the verbose flag will be set.</p> <p>Returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error, although the return value is currently ignored.</p> </dd> 
<dt><var>register_hooks</var></dt> 
<dd>See the Policy plugin API section for a description of <code>register_hooks</code>().</dd> 
<dt><var>deregister_hooks</var></dt> 
<dd>See the Policy plugin API section for a description of <code>deregister_hooks</code>().</dd> 
<dt><var>event_alloc</var></dt> 
<dd> <pre>struct sudo_plugin_event * (*event_alloc)(void);</pre> <p>The <code>event_alloc</code>() function is used to allocate a <var>struct sudo_plugin_event</var> which provides access to the main <code>sudo</code> event loop. Unlike the other fields, the <var>event_alloc</var> pointer is filled in by the <code>sudo</code> front-end, not by the plugin.</p> <p>See the Event API section below for more information about events.</p> <p>The <code>event_alloc</code>() function is only available starting with API version 1.17. If the <code>sudo</code> front-end doesn't support API version 1.17 or higher, <code>event_alloc</code>() will not be set.</p> </dd>
</dl> <h3>Approval plugin API</h3> <pre>struct approval_plugin {
#define SUDO_APPROVAL_PLUGIN 4
    unsigned int type; /* always SUDO_APPROVAL_PLUGIN */
    unsigned int version; /* always SUDO_API_VERSION */
    int (*open)(unsigned int version, sudo_conv_t conversation,
        sudo_printf_t sudo_plugin_printf, char * const settings[],
        char * const user_info[], int submit_optind,
        char * const submit_argv[], char * const submit_envp[],
        char * const plugin_options[], const char **errstr);
    void (*close)(void);
    int (*check)(char * const command_info[], char * const run_argv[],
        char * const run_envp[], const char **errstr);
    int (*show_version)(int verbose);
};</pre> <p>An approval plugin can be used to apply extra constraints after a command has been accepted by the policy plugin. Unlike the other plugin types, it does not remain open until the command completes. The plugin is opened before a call to <code>check</code>() or <code>show_version</code>() and closed shortly thereafter (audit plugin functions must be called before the plugin is closed). Multiple approval plugins may be specified in sudo.conf(5).</p>
<p>A <var>struct approval_plugin</var> has the following fields:</p>
<dl> 
<dt><var>type</var></dt> 
<dd>The <var>type</var> field should always be set to <code>SUDO_APPROVAL_PLUGIN</code>.</dd> 
<dt><var>version</var></dt> 
<dd>The <var>version</var> field should be set to <code>SUDO_API_VERSION</code>. <p>This allows <code>sudo</code> to determine the API version the plugin was built against.</p> </dd> 
<dt><var>open</var></dt> 
<dd> <pre>int (*open)(unsigned int version, sudo_conv_t conversation,
    sudo_printf_t sudo_plugin_printf, char * const settings[],
    char * const user_info[], int submit_optind,
    char * const submit_argv[], char * const submit_envp[],
    char * const plugin_options[], const char **errstr);</pre> <p>The approval <code>open</code>() function is run immediately before a call to the plugin's <code>check</code>() or <code>show_version</code>() functions. It is only called if the version is being requested or if the policy plugin's <code>check_policy</code>() function has returned successfully. It returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>version</var></dt> 
<dd>The version passed in by <code>sudo</code> allows the plugin to determine the major and minor version number of the plugin API supported by <code>sudo</code>.</dd> 
<dt><var>conversation</var></dt> 
<dd>A pointer to the <code>conversation</code>() function that can be used by the plugin to interact with the user (see Conversation API for details). Returns 0 on success and -1 on failure.</dd> 
<dt><var>plugin_printf</var></dt> 
<dd>A pointer to a <code>printf</code>()-style function that may be used to display informational or error messages (see Conversation API for details). Returns the number of characters printed on success and -1 on failure.</dd> 
<dt><var>settings</var></dt> 
<dd>A vector of user-supplied <code>sudo</code> settings in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. These settings correspond to options the user specified when running <code>sudo</code>. As such, they will only be present when the corresponding option has been specified on the command line. <p>When parsing <var>settings</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible settings.</p> </dd> 
<dt><var>user_info</var></dt> 
<dd>A vector of information about the user running the command in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>user_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>submit_optind</var></dt> 
<dd>The index into <var>submit_argv</var> that corresponds to the first entry that is not a command line option. If <var>submit_argv</var> only consists of options, which may be the case with the <code>-l</code> or <code>-v</code> options, <var>submit_argv</var>[<var>submit_optind</var>] will evaluate to the NULL pointer.</dd> 
<dt><var>submit_argv</var></dt> 
<dd>The argument vector <code>sudo</code> was invoked with, including all command line options. The <var>submit_optind</var> argument can be used to determine the end of the command line options.</dd> 
<dt><var>submit_envp</var></dt> 
<dd>The invoking user's environment in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>submit_envp</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>plugin_options</var></dt> 
<dd>Any (non-comment) strings immediately after the plugin path are treated as arguments to the plugin. These arguments are split on a white space boundary and are passed to the plugin in the form of a <code>NULL</code>-terminated array of strings. If no arguments were specified, <var>plugin_options</var> will be the <code>NULL</code> pointer.</dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>open</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>close</var></dt> 
<dd> <pre>void (*close)(void);</pre> <p>The <code>close</code>() function is called after the approval plugin's <code>check</code>() or <code>show_version</code>() functions have been called. It takes no arguments. The <code>close</code>() function is typically used to perform plugin-specific cleanup, such as the freeing of memory objects allocated by the plugin. If the plugin does not need to perform any cleanup, <code>close</code>() may be set to the <code>NULL</code> pointer.</p> </dd> 
<dt><var>check</var></dt> 
<dd> <pre>int (*check)(char * const command_info[], char * const run_argv[],
    char * const run_envp[], const char **errstr);</pre> <p>The approval <code>check</code>() function is run after the policy plugin <code>check_policy</code>() function and before any I/O logging plugins. If multiple approval plugins are loaded, they must all succeed for the command to be allowed. It returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error. In the latter case, <code>sudo</code> will print a usage message before it exits. If an error occurs, the plugin may optionally call the <code>conversation</code>() or <code>plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>command_info</var></dt> 
<dd>A vector of information describing the command being run in the form of “name=value” strings. The vector is terminated by a <code>NULL</code> pointer. <p>When parsing <var>command_info</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> <p>See the Policy plugin API section for a list of all possible strings.</p> </dd> 
<dt><var>run_argv</var></dt> 
<dd>A <code>NULL</code>-terminated argument vector describing a command that will be run in the same form as what would be passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call.</dd> 
<dt><var>run_envp</var></dt> 
<dd>The environment the command will be run with in the form of a <code>NULL</code>-terminated vector of “name=value” strings. <p>When parsing <var>run_envp</var>, the plugin should split on the <b>first</b> equal sign (‘<code>=</code>’) since the <i>name</i> field will never include one itself but the <i>value</i> might.</p> </dd> 
<dt><var>errstr</var></dt> 
<dd>If the <code>open</code>() function returns a value other than 1, the plugin may store a message describing the failure or error in <var>errstr</var>. The <code>sudo</code> front-end will then pass this value to any registered audit plugins. The string stored in <var>errstr</var> must remain valid until the plugin's <code>close</code>() function is called.</dd> </dl> </dd> 
<dt><var>show_version</var></dt> 
<dd> <pre>int (*show_version)(int verbose);</pre> <p>The <code>show_version</code>() function is called by <code>sudo</code> when the user specifies the <code>-V</code> option. The plugin may display its version information to the user via the <code>conversation</code>() or <code>plugin_printf</code>() function using <code>SUDO_CONV_INFO_MSG</code>. If the user requests detailed version information, the verbose flag will be set.</p> <p>Returns 1 on success, 0 on failure, -1 if a general error occurred, or -2 if there was a usage error, although the return value is currently ignored.</p> </dd>
</dl> <h3>Signal handlers</h3>
<p>The <code>sudo</code> front-end installs default signal handlers to trap common signals while the plugin functions are run. The following signals are trapped by default before the command is executed:</p>

<ul> <li><code>SIGALRM</code></li> <li><code>SIGHUP</code></li> <li><code>SIGINT</code></li> <li><code>SIGPIPE</code></li> <li><code>SIGQUIT</code></li> <li><code>SIGTERM</code></li> <li><code>SIGTSTP</code></li> <li><code>SIGUSR1</code></li> <li><code>SIGUSR2</code></li>
</ul>
<p>If a fatal signal is received before the command is executed, <code>sudo</code> will call the plugin's <code>close</code>() function with an exit status of 128 plus the value of the signal that was received. This allows for consistent logging of commands killed by a signal for plugins that log such information in their <code>close</code>() function. An exception to this is <code>SIGPIPE</code>, which is ignored until the command is executed.</p>
<p>A plugin may temporarily install its own signal handlers but must restore the original handler before the plugin function returns.</p> <h3>Hook function API</h3>
<p>Beginning with plugin API version 1.2, it is possible to install hooks for certain functions called by the <code>sudo</code> front-end.</p>
<p>Currently, the only supported hooks relate to the handling of environment variables. Hooks can be used to intercept attempts to get, set, or remove environment variables so that these changes can be reflected in the version of the environment that is used to execute a command. A future version of the API will support hooking internal <code>sudo</code> front-end functions as well.</p>
<p><i>Hook structure</i></p>
<p>Hooks in <code>sudo</code> are described by the following structure:</p> <pre>typedef int (*sudo_hook_fn_t)();

struct sudo_hook {
    unsigned int hook_version;
    unsigned int hook_type;
    sudo_hook_fn_t hook_fn;
    void *closure;
};</pre> <p>A <var>struct sudo_hook</var> has the following fields:</p>
<dl> 
<dt><var>hook_version</var></dt> 
<dd>The <var>hook_version</var> field should be set to <code>SUDO_HOOK_VERSION</code>.</dd> 
<dt><var>hook_type</var></dt> 
<dd>The <var>hook_type</var> field may be one of the following supported hook types: <dl> 
<dt><code>SUDO_HOOK_SETENV</code></dt> 
<dd>The C library <a href="/docs/linux/man/3-setenv/">setenv</a>(3) function. Any registered hooks will run before the C library implementation. The <var>hook_fn</var> field should be a function that matches the following typedef: <pre>typedef int (*sudo_hook_fn_setenv_t)(const char *name,
   const char *value, int overwrite, void *closure);</pre> <p>If the registered hook does not match the typedef the results are unspecified.</p> </dd> 
<dt><code>SUDO_HOOK_UNSETENV</code></dt> 
<dd>The C library <a href="/docs/linux/man/3-unsetenv/">unsetenv</a>(3) function. Any registered hooks will run before the C library implementation. The <var>hook_fn</var> field should be a function that matches the following typedef: <pre>typedef int (*sudo_hook_fn_unsetenv_t)(const char *name,
   void *closure);</pre> </dd> 
<dt><code>SUDO_HOOK_GETENV</code></dt> 
<dd>The C library <a href="/docs/linux/man/3-getenv/">getenv</a>(3) function. Any registered hooks will run before the C library implementation. The <var>hook_fn</var> field should be a function that matches the following typedef: <pre>typedef int (*sudo_hook_fn_getenv_t)(const char *name,
   char **value, void *closure);</pre> <p>If the registered hook does not match the typedef the results are unspecified.</p> </dd> 
<dt><code>SUDO_HOOK_PUTENV</code></dt> 
<dd>The C library <a href="/docs/linux/man/3-putenv/">putenv</a>(3) function. Any registered hooks will run before the C library implementation. The <var>hook_fn</var> field should be a function that matches the following typedef: <pre>typedef int (*sudo_hook_fn_putenv_t)(char *string,
   void *closure);</pre> <p>If the registered hook does not match the typedef the results are unspecified.</p> </dd> </dl> </dd> 
<dt><var>hook_fn</var></dt> 
<dd> <pre>sudo_hook_fn_t hook_fn;</pre> <p>The <var>hook_fn</var> field should be set to the plugin's hook implementation. The actual function arguments will vary depending on the <var>hook_type</var> (see <var>hook_type</var> above). In all cases, the <var>closure</var> field of <var>struct sudo_hook</var> is passed as the last function parameter. This can be used to pass arbitrary data to the plugin's hook implementation.</p> <p>The function return value may be one of the following:</p> <dl> 
<dt><code>SUDO_HOOK_RET_ERROR</code></dt> 
<dd>The hook function encountered an error.</dd> 
<dt><code>SUDO_HOOK_RET_NEXT</code></dt> 
<dd>The hook completed without error, go on to the next hook (including the system implementation if applicable). For example, a <a href="/docs/linux/man/3-getenv/">getenv</a>(3) hook might return <code>SUDO_HOOK_RET_NEXT</code> if the specified variable was not found in the private copy of the environment.</dd> 
<dt><code>SUDO_HOOK_RET_STOP</code></dt> 
<dd>The hook completed without error, stop processing hooks for this invocation. This can be used to replace the system implementation. For example, a <var>setenv</var> hook that operates on a private copy of the environment but leaves <var>environ</var> unchanged.</dd> </dl> </dd>
</dl>
<p>Care must be taken when hooking C library functions, it is very easy to create an infinite loop. For example, a <a href="/docs/linux/man/3-getenv/">getenv</a>(3) hook that calls the <a href="/docs/linux/man/3-snprintf/">snprintf</a>(3) function may create a loop if the <a href="/docs/linux/man/3-snprintf/">snprintf</a>(3) implementation calls <a href="/docs/linux/man/3-getenv/">getenv</a>(3) to check the locale. To prevent this, you may wish to use a static variable in the hook function to guard against nested calls. For example:</p> <pre>static int in_progress = 0; /* avoid recursion */
if (in_progress)
    return SUDO_HOOK_RET_NEXT;
in_progress = 1;
...
in_progress = 0;
return SUDO_HOOK_RET_STOP;</pre> <p><i>Hook API Version Macros</i></p> <pre>/* Hook API version major/minor */
#define SUDO_HOOK_VERSION_MAJOR 1
#define SUDO_HOOK_VERSION_MINOR 0
#define SUDO_HOOK_VERSION SUDO_API_MKVERSION(SUDO_HOOK_VERSION_MAJOR,\
                                              SUDO_HOOK_VERSION_MINOR)</pre> <p>For getters and setters see the Policy plugin API.</p> <h3>Event API</h3>
<p>When <code>sudo</code> runs a command, it uses an event loop to service signals and I/O. Events may be triggered based on time, a file or socket descriptor becoming ready, or due to receipt of a signal. Starting with API version 1.15, it is possible for a plugin to participate in this event loop by calling the <code>event_alloc</code>() function.</p>
<p><i>Event structure</i></p>
<p>Events are described by the following structure:</p>
 <pre>typedef void (*sudo_plugin_ev_callback_t)(int fd, int what, void *closure);

struct sudo_plugin_event {
    int (*set)(struct sudo_plugin_event *pev, int fd, int events,
        sudo_plugin_ev_callback_t callback, void *closure);
    int (*add)(struct sudo_plugin_event *pev, struct timespec *timeout);
    int (*del)(struct sudo_plugin_event *pev);
    int (*pending)(struct sudo_plugin_event *pev, int events,
        struct timespec *ts);
    int (*fd)(struct sudo_plugin_event *pev);
    void (*setbase)(struct sudo_plugin_event *pev, void *base);
    void (*loopbreak)(struct sudo_plugin_event *pev);
    void (*free)(struct sudo_plugin_event *pev);
};</pre> <p>A <var>struct sudo_plugin_event</var> contains the following function pointers:</p>
<dl> 
<dt><var>set</var></dt> 
<dd> <pre>int (*set)(struct sudo_plugin_event *pev, int fd, int events,
    sudo_plugin_ev_callback_t callback, void *closure);</pre> <p>The <code>set</code>() function takes the following arguments:</p> <dl> 
<dt><var>struct sudo_plugin_event *</var><var>pev</var></dt> 
<dd>A pointer to the <var>struct sudo_plugin_event</var> itself.</dd> 
<dt><var>fd</var></dt> 
<dd>The file or socket descriptor for I/O-based events or the signal number for signal events. For time-based events, <var>fd</var> must be -1.</dd> 
<dt><var>events</var></dt> 
<dd>The following values determine what will trigger the event callback: <dl> 
<dt><code>SUDO_PLUGIN_EV_TIMEOUT</code></dt> 
<dd>callback is run after the specified timeout expires</dd> 
<dt><code>SUDO_PLUGIN_EV_READ</code></dt> 
<dd>callback is run when the file descriptor is readable</dd> 
<dt><code>SUDO_PLUGIN_EV_WRITE</code></dt> 
<dd>callback is run when the file descriptor is writable</dd> 
<dt><code>SUDO_PLUGIN_EV_PERSIST</code></dt> 
<dd>event is persistent and remains enabled until explicitly deleted</dd> 
<dt><code>SUDO_PLUGIN_EV_SIGNAL</code></dt> 
<dd>callback is run when the specified signal is received</dd> </dl> <p>The <code>SUDO_PLUGIN_EV_PERSIST</code> flag may be ORed with any of the event types. It is also possible to OR <code>SUDO_PLUGIN_EV_READ</code> and <code>SUDO_PLUGIN_EV_WRITE</code> together to run the callback when a descriptor is ready to be either read from or written to. All other event values are mutually exclusive.</p> </dd> 
<dt><var>sudo_plugin_ev_callback_t</var> <var>callback</var></dt> 
<dd> <pre>typedef void (*sudo_plugin_ev_callback_t)(int fd, int what,
    void *closure);</pre> <p>The function to call when an event is triggered. The <code>callback</code>() function is run with the following arguments:</p> <dl> 
<dt><var>fd</var></dt> 
<dd>The file or socket descriptor for I/O-based events or the signal number for signal events.</dd> 
<dt><var>what</var></dt> 
<dd>The event type that triggered that callback. For events that have multiple event types (for example <code>SUDO_PLUGIN_EV_READ</code> and <code>SUDO_PLUGIN_EV_WRITE</code>) or have an associated timeout, <var>what</var> can be used to determine why the callback was run.</dd> 
<dt><var>closure</var></dt> 
<dd>The generic pointer that was specified in the <code>set</code>() function.</dd> </dl> </dd> 
<dt><var>closure</var></dt> 
<dd>A generic pointer that will be passed to the callback function.</dd> </dl> <p>The <code>set</code>() function returns 1 on success, and -1 if a error occurred.</p> </dd> 
<dt><var>add</var></dt> 
<dd> <pre>int (*add)(struct sudo_plugin_event *pev, struct timespec *timeout);</pre> <p>The <code>add</code>() function adds the event <var>pev</var> to <code>sudo</code>'s event loop. The event must have previously been initialized via the <code>set</code>() function. If the <var>timeout</var> argument is not NULL, it should specify a (relative) timeout after which the event will be triggered if the main event criteria has not been met. This is often used to implement an I/O timeout where the event will fire if a descriptor is not ready within a certain time period. If the event is already present in the event loop, its <var>timeout</var> will be adjusted to match the new value, if any.</p> <p>The <code>add</code>() function returns 1 on success, and -1 if a error occurred.</p> </dd> 
<dt><var>del</var></dt> 
<dd> <pre>int (*del)(struct sudo_plugin_event *pev);</pre> <p>The <code>del</code>() function deletes the event <var>pev</var> from <code>sudo</code>'s event loop. Deleted events can be added back via the <code>add</code>() function.</p> <p>The <code>del</code>() function returns 1 on success, and -1 if a error occurred.</p> </dd> 
<dt><var>pending</var></dt> 
<dd> <pre>int (*pending)(struct sudo_plugin_event *pev, int events,
    struct timespec *ts);</pre> <p>The <code>pending</code>() function can be used to determine whether one or more events is pending. The <var>events</var> argument specifies which events to check for. See the <code>set</code>() function for a list of valid event types. If <code>SUDO_PLUGIN_EV_TIMEOUT</code> is specified in <var>events</var>, the event has an associated timeout and the <var>ts</var> pointer is non-NULL, it will be filled in with the remaining time.</p> </dd> 
<dt><var>fd</var></dt> 
<dd> <pre>int (*fd)(struct sudo_plugin_event *pev);</pre> <p>The <code>fd</code>() function returns the descriptor or signal number associated with the event <var>pev</var>.</p> </dd> 
<dt><var>setbase</var></dt> 
<dd> <pre>void (*setbase)(struct sudo_plugin_event *pev, void *base);</pre> <p>The <code>setbase</code>() function sets the underlying event <var>base</var> for <var>pev</var> to the specified value. This can be used to move an event created via <code>event_alloc</code>() to a new event loop allocated by sudo's event subsystem. If <var>base</var> is <code>NULL</code>, <var>pev</var>'s event base is reset to the default value, which corresponds to <code>sudo</code>'s main event loop. Using this function requires linking the plugin with the sudo_util library. It is unlikely to be used outside of the <code>sudoers</code> plugin.</p> </dd> 
<dt><var>loopbreak</var></dt> 
<dd> <pre>void (*loopbreak)(struct sudo_plugin_event *pev);</pre> <p>The <code>loopbreak</code>() function causes <code>sudo</code>'s event loop to exit immediately and the running command to be terminated.</p> </dd> 
<dt><var>free</var></dt> 
<dd> <pre>void (*free)(struct sudo_plugin_event *pev);</pre> <p>The <code>free</code>() function deletes the event <var>pev</var> from the event loop and frees the memory associated with it.</p> </dd>
</dl> <h3>Remote command execution</h3>
<p>The <code>sudo</code> front-end does not support running remote commands. However, starting with <code>sudo</code> 1.8.8, the <code>-h</code> option may be used to specify a remote host that is passed to the policy plugin. A plugin may also accept a <i>runas_user</i> in the form of “user@hostname” which will work with older versions of <code>sudo</code>. It is anticipated that remote commands will be supported by executing a “helper” program. The policy plugin should setup the execution environment such that the <code>sudo</code> front-end will run the helper which, in turn, will connect to the remote host and run the command.</p>
<p>For example, the policy plugin could utilize <code>ssh</code> to perform remote command execution. The helper program would be responsible for running <code>ssh</code> with the proper options to use a private key or certificate that the remote host will accept and run a program on the remote host that would setup the execution environment accordingly.</p>
<p>Remote <code>sudoedit</code> functionality must be handled by the policy plugin, not <code>sudo</code> itself as the front-end has no knowledge that a remote command is being executed. This may be addressed in a future revision of the plugin API.</p> <h3>Conversation API</h3>
<p>If the plugin needs to interact with the user, it may do so via the <code>conversation</code>() function. A plugin should not attempt to read directly from the standard input or the user's terminal (neither of which are guaranteed to exist). The caller must include a trailing newline in <var>msg</var> if one is to be printed.</p>
<p>A <code>printf</code>()-style function is also available that can be used to display informational or error messages to the user, which is usually more convenient for simple messages where no use input is required.</p>
<p><i>Conversation function structures</i></p>
<p>The conversation function takes as arguments pointers to the following structures:</p> <pre>struct sudo_conv_message {
#define SUDO_CONV_PROMPT_ECHO_OFF  0x0001 /* do not echo user input */
#define SUDO_CONV_PROMPT_ECHO_ON   0x0002 /* echo user input */
#define SUDO_CONV_ERROR_MSG        0x0003 /* error message */
#define SUDO_CONV_INFO_MSG         0x0004 /* informational message */
#define SUDO_CONV_PROMPT_MASK      0x0005 /* mask user input */
#define SUDO_CONV_PROMPT_ECHO_OK   0x1000 /* flag: allow echo if no tty */
#define SUDO_CONV_PREFER_TTY       0x2000 /* flag: use tty if possible */
    int msg_type;
    int timeout;
    const char *msg;
};

#define SUDO_CONV_REPL_MAX      1023

struct sudo_conv_reply {
    char *reply;
};

typedef int (*sudo_conv_callback_fn_t)(int signo, void *closure);
struct sudo_conv_callback {
    unsigned int version;
    void *closure;
    sudo_conv_callback_fn_t on_suspend;
    sudo_conv_callback_fn_t on_resume;
};</pre> <p>Pointers to the <code>conversation</code>() and <code>printf</code>()-style functions are passed in to the plugin's <code>open</code>() function when the plugin is initialized. The following type definitions can be used in the declaration of the <code>open</code>() function:</p> <pre>typedef int (*sudo_conv_t)(int num_msgs,
    const struct sudo_conv_message msgs[],
    struct sudo_conv_reply replies[], struct sudo_conv_callback *callback);

typedef int (*sudo_printf_t)(int msg_type, const char * restrict fmt, ...);</pre> <p>To use the <code>conversation</code>() function, the plugin must pass an array of <var>struct sudo_conv_message</var> and <var>struct sudo_conv_reply</var>. There must be a <var>struct sudo_conv_message</var> and <var>struct sudo_conv_reply</var> for each message in the conversation, that is, both arrays must have the same number of elements. Each <var>struct sudo_conv_reply</var> must have its <var>reply</var> member initialized to <code>NULL</code>. The <var>struct sudo_conv_callback</var> pointer, if not <code>NULL</code>, should contain function pointers to be called when the <code>sudo</code> process is suspended and/or resumed during conversation input. The <var>on_suspend</var> and <var>on_resume</var> functions are called with the signal that caused <code>sudo</code> to be suspended and the <var>closure</var> pointer from the <var>struct sudo_conv_callback</var>. These functions should return 0 on success and -1 on error. On error, the conversation will end and the conversation function will return a value of -1. The intended use is to allow the plugin to release resources, such as locks, that should not be held indefinitely while suspended and then reacquire them when the process is resumed. The functions are not actually invoked from within a signal handler.</p>
<p>The <var>msg_type</var> must be set to one of the following values:</p>
<dl> 
<dt><code>SUDO_CONV_PROMPT_ECHO_OFF</code></dt> 
<dd>Prompt the user for input with echo disabled; this is generally used for passwords. The reply will be stored in the <var>replies</var> array, and it will never be <code>NULL</code>.</dd> 
<dt><code>SUDO_CONV_PROMPT_ECHO_ON</code></dt> 
<dd>Prompt the user for input with echo enabled. The reply will be stored in the <var>replies</var> array, and it will never be <code>NULL</code>.</dd> 
<dt><code>SUDO_CONV_ERROR_MSG</code></dt> 
<dd>Display an error message. The message is written to the standard error unless the <code>SUDO_CONV_PREFER_TTY</code> flag is set, in which case it is written to the user's terminal if possible.</dd> 
<dt><code>SUDO_CONV_INFO_MSG</code></dt> 
<dd>Display a message. The message is written to the standard output unless the <code>SUDO_CONV_PREFER_TTY</code> flag is set, in which case it is written to the user's terminal if possible.</dd> 
<dt><code>SUDO_CONV_PROMPT_MASK</code></dt> 
<dd>Prompt the user for input but echo an asterisk character for each character read. The reply will be stored in the <var>replies</var> array, and it will never be <code>NULL</code>. This can be used to provide visual feedback to the user while reading sensitive information that should not be displayed.</dd>
</dl>
<p>In addition to the above values, the following flag bits may also be set:</p>
<dl> 
<dt><code>SUDO_CONV_PROMPT_ECHO_OK</code></dt> 
<dd>Allow input to be read when echo cannot be disabled when the message type is <code>SUDO_CONV_PROMPT_ECHO_OFF</code> or <code>SUDO_CONV_PROMPT_MASK</code>. By default, <code>sudo</code> will refuse to read input if the echo cannot be disabled for those message types.</dd> 
<dt><code>SUDO_CONV_PREFER_TTY</code></dt> 
<dd>When displaying a message via <code>SUDO_CONV_ERROR_MSG</code> or <code>SUDO_CONV_INFO_MSG</code>, try to write the message to the user's terminal. If the terminal is unavailable, the standard error or standard output will be used, depending upon whether <code>SUDO_CONV_ERROR_MSG</code> or <code>SUDO_CONV_INFO_MSG</code> was used. The user's terminal is always used when possible for input, this flag is only used for output.</dd>
</dl>
<p>The <var>timeout</var> in seconds until the prompt will wait for no more input. A zero value implies an infinite timeout.</p>
<p>The plugin is responsible for freeing the reply buffer located in each <var>struct sudo_conv_reply</var>, if it is not <code>NULL</code>. <code>SUDO_CONV_REPL_MAX</code> represents the maximum length of the reply buffer (not including the trailing NUL character). In practical terms, this is the longest password <code>sudo</code> will support.</p>
<p>The <code>printf</code>()-style function uses the same underlying mechanism as the <code>conversation</code>() function but only supports <code>SUDO_CONV_INFO_MSG</code> and <code>SUDO_CONV_ERROR_MSG</code> for the <var>msg_type</var> parameter. It can be more convenient than using the <code>conversation</code>() function if no user reply is needed and supports standard <code>printf</code>() escape sequences.</p>
<p>See the sample plugin for an example of the <code>conversation</code>() function usage.</p> <h3>Plugin invocation order</h3>
<p>As of <code>sudo</code> 1.9.0, the plugin <code>open</code>() and <code>close</code>() functions are called in the following order:</p>
<ol> <li>audit open</li> <li>policy open</li> <li>approval open</li> <li>approval close</li> <li>I/O log open</li> <li>command runs</li> <li>command exits</li> <li>I/O log close</li> <li>policy close</li> <li>audit close</li> <li>sudo exits</li>
</ol>
<p>Prior to <code>sudo</code> 1.9.0, the I/O log <code>close</code>() function was called <i>after</i> the policy <code>close</code>() function.</p> <h3>Sudoers group plugin API</h3>
<p>The <code>sudoers</code> plugin supports its own plugin interface to allow non-Unix group lookups. This can be used to query a group source other than the standard Unix group database. Two sample group plugins are bundled with <code>sudo</code>, <i>group_file</i>, and <i>system_group</i>, are detailed in <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5). Third party group plugins include a QAS AD plugin available from Quest Software.</p>
<p>A group plugin must declare and populate a <var>struct sudoers_group_plugin</var> in the global scope. This structure contains pointers to the functions that implement plugin initialization, cleanup, and group lookup.</p> <pre>struct sudoers_group_plugin {
    unsigned int version;
    int (*init)(int version, sudo_printf_t sudo_plugin_printf,
        char *const argv[]);
    void (*cleanup)(void);
    int (*query)(const char *user, const char *group,
        const struct passwd *pwd);
};</pre> <p>A <var>struct sudoers_group_plugin</var> has the following fields:</p>
<dl> 
<dt><var>version</var></dt> 
<dd>The <var>version</var> field should be set to GROUP_API_VERSION. <p>This allows <code>sudoers</code> to determine the API version the group plugin was built against.</p> </dd> 
<dt><var>init</var></dt> 
<dd> <pre>int (*init)(int version, sudo_printf_t sudo_plugin_printf,
    char *const argv[]);</pre> <p>The <code>init</code>() function is called after <i>sudoers</i> has been parsed but before any policy checks. It returns 1 on success, 0 on failure (or if the plugin is not configured), and -1 if a error occurred. If an error occurs, the plugin may call the <code>plugin_printf</code>() function with <code>SUDO_CONF_ERROR_MSG</code> to present additional error information to the user.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>version</var></dt> 
<dd>The version passed in by <code>sudoers</code> allows the plugin to determine the major and minor version number of the group plugin API supported by <code>sudoers</code>.</dd> 
<dt><var>plugin_printf</var></dt> 
<dd>A pointer to a <code>printf</code>()-style function that may be used to display informational or error message to the user. Returns the number of characters printed on success and -1 on failure.</dd> 
<dt><var>argv</var></dt> 
<dd>A <code>NULL</code>-terminated array of arguments generated from the <i>group_plugin</i> option in <i>sudoers</i>. If no arguments were given, <var>argv</var> will be <code>NULL</code>.</dd> </dl> </dd> 
<dt><var>cleanup</var></dt> 
<dd> <pre>void (*cleanup)();</pre> <p>The <code>cleanup</code>() function is called when <code>sudoers</code> has finished its group checks. The plugin should free any memory it has allocated and close open file handles.</p> </dd> 
<dt><var>query</var></dt> 
<dd> <pre>int (*query)(const char *user, const char *group,
    const struct passwd *pwd);</pre> <p>The <code>query</code>() function is used to ask the group plugin whether <var>user</var> is a member of <var>group</var>.</p> <p>The function arguments are as follows:</p> <dl> 
<dt><var>user</var></dt> 
<dd>The name of the user being looked up in the external group database.</dd> 
<dt><var>group</var></dt> 
<dd>The name of the group being queried.</dd> 
<dt><var>pwd</var></dt> 
<dd>The password database entry for <var>user</var>, if any. If <var>user</var> is not present in the password database, <var>pwd</var> will be <code>NULL</code>.</dd> </dl> </dd>
</dl>
<p><i>Group API Version Macros</i></p> <pre>/* Sudoers group plugin version major/minor */
#define GROUP_API_VERSION_MAJOR 1
#define GROUP_API_VERSION_MINOR 0
#define GROUP_API_VERSION ((GROUP_API_VERSION_MAJOR &lt;&lt; 16) | \
                           GROUP_API_VERSION_MINOR)</pre><p>For getters and setters see the Policy plugin API.</p><h2>PLUGIN API CHANGELOG</h2>
<p>The following revisions have been made to the Sudo Plugin API.</p>
<dl> 
<dt>Version 1.0</dt> 
<dd>Initial API version.</dd> 
<dt>Version 1.1 (sudo 1.8.0)</dt> 
<dd>The I/O logging plugin's <code>open</code>() function was modified to take the <var>command_info</var> list as an argument.</dd> 
<dt>Version 1.2 (sudo 1.8.5)</dt> 
<dd>The Policy and I/O logging plugins' <code>open</code>() functions are now passed a list of plugin parameters if any are specified in sudo.conf(5). <p>A simple hooks API has been introduced to allow plugins to hook in to the system's environment handling functions.</p> <p>The <code>init_session</code>() Policy plugin function is now passed a pointer to the user environment which can be updated as needed. This can be used to merge in environment variables stored in the PAM handle before a command is run.</p> </dd> 
<dt>Version 1.3 (sudo 1.8.7)</dt> 
<dd>Support for the <i>exec_background</i> entry has been added to the <var>command_info</var> list. <p>The <i>max_groups</i> and <i>plugin_dir</i> entries were added to the <var>settings</var> list.</p> <p>The <code>version</code>() and <code>close</code>() functions are now optional. Previously, a missing <code>version</code>() or <code>close</code>() function would result in a crash. If no policy plugin <code>close</code>() function is defined, a default <code>close</code>() function will be provided by the <code>sudo</code> front-end that displays a warning if the command could not be executed.</p> <p>The <code>sudo</code> front-end now installs default signal handlers to trap common signals while the plugin functions are run.</p> </dd> 
<dt>Version 1.4 (sudo 1.8.8)</dt> 
<dd>The <i>remote_host</i> entry was added to the <var>settings</var> list.</dd> 
<dt>Version 1.5 (sudo 1.8.9)</dt> 
<dd>The <i>preserve_fds</i> entry was added to the <var>command_info</var> list.</dd> 
<dt>Version 1.6 (sudo 1.8.11)</dt> 
<dd>The behavior when an I/O logging plugin returns an error (-1) has changed. Previously, the <code>sudo</code> front-end took no action when the <code>log_ttyin</code>(), <code>log_ttyout</code>(), <code>log_stdin</code>(), <code>log_stdout</code>(), or <code>log_stderr</code>() function returned an error. <p>The behavior when an I/O logging plugin returns 0 has changed. Previously, output from the command would be displayed to the terminal even if an output logging function returned 0.</p> </dd> 
<dt>Version 1.7 (sudo 1.8.12)</dt> 
<dd>The <i>plugin_path</i> entry was added to the <var>settings</var> list. <p>The <i>debug_flags</i> entry now starts with a debug file path name and may occur multiple times if there are multiple plugin-specific Debug lines in the sudo.conf(5) file.</p> </dd> 
<dt>Version 1.8 (sudo 1.8.15)</dt> 
<dd>The <i>sudoedit_checkdir</i> and <i>sudoedit_follow</i> entries were added to the <var>command_info</var> list. The default value of <i>sudoedit_checkdir</i> was changed to true in sudo 1.8.16. <p>The sudo <code>conversation</code>() function now takes a pointer to a <var>struct sudo_conv_callback</var> as its fourth argument. The <var>sudo_conv_t</var> definition has been updated to match. The plugin must specify that it supports plugin API version 1.8 or higher to receive a conversation function pointer that supports this argument.</p> </dd> 
<dt>Version 1.9 (sudo 1.8.16)</dt> 
<dd>The <i>execfd</i> entry was added to the <var>command_info</var> list.</dd> 
<dt>Version 1.10 (sudo 1.8.19)</dt> 
<dd>The <i>umask</i> entry was added to the <var>user_info</var> list. The <i>iolog_group</i>, <i>iolog_mode</i>, and <i>iolog_user</i> entries were added to the <var>command_info</var> list.</dd> 
<dt>Version 1.11 (sudo 1.8.20)</dt> 
<dd>The <i>timeout</i> entry was added to the <var>settings</var> list.</dd> 
<dt>Version 1.12 (sudo 1.8.21)</dt> 
<dd>The <code>change_winsize</code>() function was added to <var>struct io_plugin</var>.</dd> 
<dt>Version 1.13 (sudo 1.8.26)</dt> 
<dd>The <code>log_suspend</code>() function was added to <var>struct io_plugin</var>.</dd> 
<dt>Version 1.14 (sudo 1.8.29)</dt> 
<dd>The <i>umask_override</i> entry was added to the <var>command_info</var> list.</dd> 
<dt>Version 1.15 (sudo 1.9.0)</dt> 
<dd>The <i>cwd_optional</i> entry was added to the <var>command_info</var> list. <p>The <code>event_alloc</code>() function was added to <var>struct policy_plugin</var> and <var>struct io_plugin</var>.</p> <p>The <var>errstr</var> argument was added to the policy and I/O plugin functions which the plugin function can use to return an error string. This string may be used by the audit plugin to report failure or error conditions set by the other plugins.</p> <p>The <code>close</code>() function is now is called regardless of whether or not a command was actually executed. This makes it possible for plugins to perform cleanup even when a command was not run.</p> <p><code>SUDO_CONV_REPL_MAX</code> has increased from 255 to 1023 bytes.</p> <p>Support for audit and approval plugins was added.</p> </dd> 
<dt>Version 1.16 (sudo 1.9.3)</dt> 
<dd>Initial resource limit values were added to the <var>user_info</var> list. <p>The <i>cmnd_chroot</i> and <i>cmnd_cwd</i> entries were added to the <var>settings</var> list.</p> </dd> 
<dt>Version 1.17 (sudo 1.9.4)</dt> 
<dd>The <code>event_alloc</code>() function was added to <var>struct audit_plugin</var> and <var>struct approval_plugin</var>.</dd> 
<dt>Version 1.18 (sudo 1.9.9)</dt> 
<dd>The policy may now set resource limit values in the <var>command_info</var> list. The <i>intercept</i> and <i>log_subcmds</i> entries were added to the <var>command_info</var> list.</dd> 
<dt>Version 1.19 (sudo 1.9.11)</dt> 
<dd>The <i>intercept_ptrace</i> and <i>intercept_setid</i> entries were added to the <var>settings</var> list. The <i>apparmor_profile</i> and <i>use_ptrace</i> entries were added to the <var>command_info</var> list.</dd> 
<dt>Version 1.20 (sudo 1.9.12)</dt> 
<dd>The <i>update_ticket</i> entry was added to the <var>settings</var> list. The <i>intercept_verify</i> entry was added to the <var>command_info</var> list.</dd> 
<dt>Version 1.21 (sudo 1.9.13)</dt> 
<dd>The <i>sudoedit_nfiles</i> entry was added to the <var>command_info</var> list.</dd> 
<dt>Version 1.22 (sudo 1.9.16)</dt> 
<dd>The <i>ttydev</i> entry was added to the <var>user_info</var> list.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sudo.conf(5), <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>sudo_plugin</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>sudo</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
