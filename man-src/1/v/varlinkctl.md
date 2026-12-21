---
title: "varlinkctl(1)"
name: "varlinkctl"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varlinkctl/"
description: "varlinkctl – Introspect with and invoke Varlink services"
---

<p>varlinkctl – Introspect with and invoke Varlink services</p> <h2>SYNOPSIS</h2>
<p>varlinkctl [OPTIONS...] info ADDRESS</p><p>varlinkctl [OPTIONS...] list-interfaces ADDRESS</p><p>varlinkctl [OPTIONS...] list-methods ADDRESS [INTERFACE...]</p><p>varlinkctl [OPTIONS...] introspect ADDRESS [INTERFACE...]</p><p>varlinkctl [OPTIONS...] call ADDRESS METHOD [ARGUMENTS]</p><p>varlinkctl [OPTIONS...] --exec call ADDRESS METHOD ARGUMENTS -- CMDLINE</p><p>varlinkctl [OPTIONS...] serve METHOD {CMDLINE...}</p><p>varlinkctl [OPTIONS...] validate-idl [FILE]</p><h2>DESCRIPTION</h2>
<p><b>varlinkctl</b> may be used to introspect and invoke <b>Varlink</b>[1] services.</p>
<p>Services are referenced by one of the following:</p>

<p>•A Varlink service reference starting with the &quot;unix:&quot; string, followed by an absolute <b>AF_UNIX</b> socket path, or by &quot;@&quot; and an arbitrary string (the latter for referencing sockets in the abstract namespace). In this case, a stream socket connection is made to the specified socket.</p>

<p>•A Varlink service reference starting with the &quot;exec:&quot; string, followed by an absolute path of a binary to execute. In this case, the specified process is forked off locally, with a connected stream socket passed in.</p>

<p>•A Varlink service reference starting with the &quot;ssh-unix:&quot; string, followed by an SSH host specification, followed by &quot;:&quot;, followed by an absolute <b>AF_UNIX</b> socket path. (This requires OpenSSH 9.4 or newer on the server side, and abstract namespace sockets are not supported.)</p>

<p>•A Varlink service reference starting with the &quot;ssh-exec:&quot; string, followed by an SSH host specification, followed by &quot;:&quot;, followed by a command line. In this case, the command is invoked and the Varlink protocol is spoken on the standard input and output of the invoked command.</p>
<p>For convenience, these two simpler (redundant) service address syntaxes are also supported:</p>

<p>•A file system path to an <b>AF_UNIX</b> socket, either absolute (i.e. begins with &quot;/&quot;) or relative (in which case it must begin with &quot;./&quot;).</p>

<p>•A file system path to an executable, either absolute or relative (as above, must begin with &quot;/&quot; or &quot;./&quot;, respectively).</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>info</b> <i>ADDRESS</i></p>
<p>Shows brief information about the specified service, including vendor name and list of implemented interfaces. Expects a service address in one of the formats described above.</p><p>Added in version 255.</p> <p><b>list-interfaces</b> <i>ADDRESS</i></p>
<p>Shows a list of interfaces implemented by the specified service. Expects a service address in one of the formats described above.</p><p>Added in version 255.</p> <p><b>list-methods</b> <i>ADDRESS</i> [<i>INTERFACE...</i>]</p>
<p>Shows a list of methods implemented by the specified service. Expects a service address in one of the formats described above as well as one or more interface names. If no interface name is specified, lists all methods of all interfaces implemented by the service, otherwise just the methods in the specified interfaces.</p><p>Added in version 257.</p> <p><b>introspect</b> <i>ADDRESS</i> [<i>INTERFACE...</i>]</p>
<p>Shows the interface definitions of the specified interfaces provided by the specified service. Expects a service address in one of the formats described above and optionally one or more Varlink interface names. If no interface names are specified, shows all provided interfaces by the service.</p><p>Added in version 255.</p> <p><b>call</b> <i>ADDRESS</i> <i>METHOD</i> [<i>ARGUMENTS</i>]</p>
<p>Calls the specified method of the specified service. Expects a service address in the format described above, a fully qualified Varlink method name, and a JSON arguments object. If the arguments object is not specified, it is read from STDIN instead. To pass an empty list of parameters, specify the empty object &quot;{}&quot;.</p><p>The reply parameters are written as JSON objects to STDOUT.</p>
<p>Added in version 255.</p> <p><b>serve</b> <i>METHOD</i> <i>CMDLINE...</i></p>
<p>Run a Varlink server that accepts protocol upgrade requests for the specified method and connects the upgraded connection to the standard input and output of the specified command. This can act as a server-side counterpart to <b>call</b> <b>--upgrade</b>.</p><p>The listening socket must be passed via socket activation (i.e. the <i>$LISTEN_FDS</i> protocol), making this command suitable for use in socket-activated service units. When a client calls the specified method with the upgrade flag, the server sends a reply confirming the upgrade, then forks and executes the given command line with the upgraded connection on its standard input and output.</p>
<p>This effectively turns any command that speaks a protocol over standard input/output into a Varlink service, discoverable via the service registry and authenticated via socket credentials. Because each connection is handled by a forked child process, the service unit can apply systemd's sandboxing options (such as <i>ProtectSystem=</i>, etc.) and does not operate in the caller's environment.</p>
<p>Added in version 261.</p> <p><b>list-registry</b></p>
<p>Shows a list of Varlink services currently registered in the service registry, plus their entrypoint sockets. (Currently, this simply enumerates the sockets and symlinked sockets in /run/varlink/registry/, see below.)</p><p>Added in version 260.</p> <p><b>validate-idl</b> [<i>FILE</i>]</p>
<p>Reads a Varlink interface definition file, parses and validates it, then outputs it with syntax highlighting. This checks for syntax and internal consistency of the interface. Expects a file name to read the interface definition from. If omitted, reads the interface definition from STDIN.</p><p>Added in version 255.</p> <p><b>help</b></p>
<p>Shows command syntax help.</p><p>Added in version 255.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--more</b></p>
<p>When used with <b>call</b>: expect multiple method replies. If this flag is set, the method call is sent with the <b>more</b> flag set, which tells the service to generate multiple replies, if needed. The command remains running until the service sends a reply message that indicates it is the last in the series (or if the configured timeout is reached, see below). This flag should be set only for method calls that support this mechanism.</p><p>If this mode is enabled, output is automatically switched to JSON-SEQ mode, so that individual reply objects can be easily discerned.</p>
<p>This switch has no effect on the method call timeout applied by default. Regardless of whether <b>--more</b> is specified or not, the default timeout will be 45s. Use <b>--timeout=</b> (see below) to change or disable the timeout. When invoking a method call that continuously returns updates, it is typically desirable to disable the timeout with <b>--timeout=infinity</b>. On the other hand, when invoking a <b>--more</b> method call for the purpose of enumerating objects (which likely will complete quickly), it is typically beneficial to leave the timeout logic enabled, for robustness reasons.</p>
<p>Added in version 255.</p> <p><b>-E</b></p>
<p>A shortcut for <b>--more --timeout=infinity</b>. This switch is useful for method calls that implement subscription to a continuous stream of updates.</p><p>Added in version 257.</p> <p><b>--collect</b></p>
<p>This is similar to <b>--more</b>, but collects all responses in a JSON array, and prints it, rather than in JSON-SEQ mode.</p><p>Added in version 256.</p> <p><b>--oneway</b></p>
<p>When used with <b>call</b>: do not expect a method reply. If this flag is set, the method call is sent with the <b>oneway</b> flag set (the command exits immediately after), which tells the service not to generate a reply.</p><p>Added in version 255.</p> <p><b>--upgrade</b></p>
<p>When used with <b>call</b>: request a protocol upgrade. The method call is sent with the <b>upgrade</b> flag set. The service is expected to send a single reply confirming the upgrade. After the reply, the Varlink protocol is no longer in effect on the connection.</p><p>If <b>--exec</b> is not specified, <b>varlinkctl</b> acts as a bidirectional proxy: data read from standard input is forwarded to the upgraded connection, and data received from the connection is written to standard output.</p>
<p>If <b>--exec</b> is specified, the upgraded connection socket is placed on both standard input and standard output of the invoked process. This is similar to the regular <b>--exec</b> behavior (without <b>--upgrade</b>), which places the method call reply on standard input. The invoked process can thus simply read from and write to stdin/stdout to communicate over the upgraded protocol.</p>
<p>This option may not be combined with <b>--more</b>, <b>--oneway</b>, <b>--collect</b>, <b>--graceful=</b>, or <b>--push-fd=</b>.</p>
<p>Added in version 261.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Selects the JSON output formatting, either &quot;pretty&quot; for nicely indented, colorized output, or &quot;short&quot; for terse output with minimal whitespace and no newlines. Defaults to &quot;short&quot;.</p><p>Added in version 255.</p> <p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> when invoked interactively from a terminal. Otherwise, it is equivalent to <b>--json=short</b>, in particular when the output is piped to some other program.</p><p>Added in version 255.</p> <p><b>--quiet</b>, <b>-q</b></p>
<p>Suppress output of method call replies.</p><p>Added in version 257.</p> <p><b>--graceful=</b></p>
<p>Takes a qualified Varlink error name, i.e. an interface name, suffixed by an error name, separated by a dot, e.g. &quot;org.varlink.service.InvalidParameter&quot;. Ensures that, if a method call fails with the specified error, this will be treated as success, i.e. will cause the <b>varlinkctl</b> invocation to exit with a zero exit status. This option may be used more than once in order to treat multiple different errors as successes.</p><p>Added in version 257.</p> <p><b>--timeout=</b></p>
<p>Expects a timeout in seconds as parameter. By default, a timeout of 45s is enforced. To turn off the timeout, specify &quot;infinity&quot; or an empty string.</p><p>Added in version 257.</p> <p><b>--exec</b></p>
<p>Once the method call issued via <b>call</b> completed successfully, chainload the specified command line, with the method call output parameters serialized to JSON passed into standard input (and standard output and standard error inherited from the invoking process). Moreover any file descriptors passed back on the underlying communication socket are passed to the invoked process via the usual <i>$LISTEN_FDS</i> protocol. This functionality may be used to consume replies that come with associated file descriptors in a reasonable way.</p><p>Now that if <b>--exec</b> is specified the third parameter to <b>call</b> is not optional (i.e. the method call parameters).</p>
<p>Added in version 258.</p> <p><b>--push-fd=</b></p>
<p>Takes a numeric file descriptor number as parameter. May be used to pass a file descriptor along with the method call, if the underlying transport supports this. May be used multiple times to pass multiple file descriptors, retaining the order in which they are specified. The specified file descriptors must be passed to the <b>varlinkctl</b> invocation. Optionally, in place of a numeric file descriptor number an absolute or relative file system path (the latter must be prefixed with &quot;./&quot;) may be specified, which is opened in read-only mode.</p><p>Added in version 258.</p> <p><b>--system</b>, <b>--user</b></p>
<p>Determines whether to query to the per-system or per-user registry when using the <b>list-registry</b> command. By default, the per-system registry is queried.</p><p>Added in version 260.</p> <p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>FILES &amp; DIRECTORIES</h2>
<p>/run/varlink/registry/</p>
<p>Directory containing <b>AF_UNIX</b> entrypoint socket inodes (or symlinks to them) of well-known, public Varlink interfaces on the local system. They are named after the Varlink interface they implement.</p><p>Use <b>varlinkctl list-registry</b> to show the contents of this directory.</p>
<p>(Inodes that neither qualify as socket inodes nor as symlinks to them shall be ignored. A future extension might introduce regular files and directories to enhance the registry functionality.)</p>
<p>Added in version 260.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Investigating a Service</b></p>
<p>The following three commands inspect the &quot;io.systemd.Resolve&quot; service implemented by <b>systemd-resolved.service</b>(8), listing general service information and implemented interfaces, and then displaying the interface definition of its primary interface:</p>
 <pre>$ varlinkctl info /run/systemd/resolve/io.systemd.Resolve
    Vendor: The systemd Project
   Product: systemd (systemd-resolved)
   Version: 254 (254-1522-g4790521^)
       URL: https://systemd.io/
Interfaces: io.systemd
            io.systemd.Resolve
            org.varlink.service
$ varlinkctl list-interfaces /run/systemd/resolve/io.systemd.Resolve
io.systemd
io.systemd.Resolve
org.varlink.service
$ varlinkctl introspect /run/systemd/resolve/io.systemd.Resolve io.systemd.Resolve
interface io.systemd.Resolve
type ResolvedAddress(
        ifindex: ?int,
        ...</pre> <p>(Interface definition has been truncated in the example above, in the interest of brevity.)</p>
<p><b>Example 2. Invoking a Method</b></p>
<p>The following command resolves a hostname via <b>systemd-resolved.service</b>(8)'s <b>ResolveHostname</b> method call.</p>
 <pre>$ varlinkctl call /run/systemd/resolve/io.systemd.Resolve io.systemd.Resolve.ResolveHostname '{&quot;name&quot;:&quot;systemd.io&quot;,&quot;family&quot;:2}' -j
{
        &quot;addresses&quot; : [
                {
                        &quot;ifindex&quot; : 2,
                        &quot;family&quot; : 2,
                        &quot;address&quot; : [
                                185,
                                199,
                                111,
                                153
                        ]
                }
        ],
        &quot;name&quot; : &quot;systemd.io&quot;,
        &quot;flags&quot; : 1048577
}</pre> <p><b>Example 3. Investigating a Service Executable</b></p>
<p>The following command inspects the /usr/lib/systemd/systemd-pcrextend executable and the IPC APIs it provides. It then invokes a method on it:</p>
 <pre># varlinkctl info /usr/lib/systemd/systemd-pcrextend
    Vendor: The systemd Project
   Product: systemd (systemd-pcrextend)
   Version: 254 (254-1536-g97734fb)
       URL: https://systemd.io/
Interfaces: io.systemd
            io.systemd.PCRExtend
            org.varlink.service
# varlinkctl introspect /usr/lib/systemd/systemd-pcrextend io.systemd.PCRExtend
interface io.systemd.PCRExtend
method Extend(
        pcr: int,
        text: ?string,
        data: ?string
) -&gt; ()
# varlinkctl call /usr/lib/systemd/systemd-pcrextend io.systemd.PCRExtend.Extend '{&quot;pcr&quot;:15,&quot;text&quot;:&quot;foobar&quot;}'
{}</pre> <p><b>Example 4. Invoking a method remotely via SSH</b></p>
<p>The following command acquires a report about the identity of a remote host &quot;somehost&quot; from <b>systemd-hostnamed.service</b>(8) by connecting via SSH to the <b>AF_UNIX</b> socket the service listens on:</p>
 <pre># varlinkctl call ssh-unix:somehost:/run/systemd/io.systemd.Hostname io.systemd.Hostname.Describe '{}'</pre> <p>To invoke a Varlink service binary directly on the remote host, rather than talking to a service via <b>AF_UNIX</b> can be done like this:</p>
 <pre># varlinkctl call ssh-exec:somehost:systemd-creds org.varlink.service.GetInfo '{}'</pre> <p><b>Example 5. Serving a Sandboxed Decompressor via Protocol Upgrade</b></p>
<p>The following socket and service units expose <b>xz</b> decompression as a Varlink service. Clients connect and send compressed data over the upgraded connection, receiving decompressed output in return.</p>
 <pre># /etc/systemd/system/varlink-decompress-xz.socket
[Socket]
ListenStream=/run/varlink/registry/com.example.Decompress.XZ
[Install]
WantedBy=sockets.target
# /etc/systemd/system/varlink-decompress-xz.service
[Service]
ExecStart=varlinkctl serve com.example.Decompress.XZ xz -d
DynamicUser=yes
PrivateNetwork=yes
ProtectSystem=strict
ProtectHome=yes
NoNewPrivileges=yes
SystemCallFilter=~@privileged @resources
MemoryMax=256M</pre> <p>A client can then decompress data through this service:</p>
 <pre>$ echo &quot;hello&quot; | xz | varlinkctl call --upgrade \
        unix:/run/varlink/registry/com.example.Decompress.XZ \
        com.example.Decompress.XZ '{}'
hello</pre> <p>For quick testing without unit files, <b>systemd-socket-activate</b> can be used to provide the listening socket:</p>
 <pre>$ systemd-socket-activate -l /tmp/decompress.sock -- varlinkctl serve com.example.Decompress.XZ xz -d &amp;
$ echo &quot;hello&quot; | xz | varlinkctl call --upgrade unix:/tmp/decompress.sock com.example.Decompress.XZ '{}'
hello</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b>Varlink</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
