---
title: "busctl(1)"
name: "busctl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-busctl/"
description: "busctl – Introspect the bus"
---

<p>busctl – Introspect the bus</p> <h2>SYNOPSIS</h2>
<pre><code>busctl [OPTIONS...] [COMMAND] [NAME...]</code></pre><h2>DESCRIPTION</h2>
<p><b>busctl</b> may be used to introspect and monitor the D-Bus bus.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>list</b></p>
<p>Show all peers on the bus, by their service names. By default, shows both unique and well-known names, but this may be changed with the <b>--unique</b> and <b>--acquired</b> switches. This is the default operation if no command is specified.</p><p>Added in version 209.</p> <p><b>status</b> [<i>SERVICE</i>]</p>
<p>Show process information and credentials of a bus service (if one is specified by its unique or well-known name), a process (if one is specified by its numeric PID), or the owner of the bus (if no parameter is specified).</p><p>Added in version 209.</p> <p><b>monitor</b> [<i>SERVICE</i>...]</p>
<p>Dump messages being exchanged. If <i>SERVICE</i> is specified, show messages to or from this peer, identified by its well-known or unique name. Otherwise, show all messages on the bus. Use Ctrl+C to terminate the dump or limit it with the <b>--limit-messages=</b> option.</p><p>Added in version 209.</p> <p><b>capture</b> [<i>SERVICE</i>...]</p>
<p>Similar to <b>monitor</b> but writes the output in pcapng format (for details, see <b>PCAP Next Generation (pcapng) Capture File Format</b>[1]). Make sure to redirect standard output to a file or pipe. Tools like <b><a href="/docs/linux/man/1-wireshark/">wireshark</a></b>(1) may be used to dissect and view the resulting files.</p><p>Added in version 218.</p> <p><b>tree</b> [<i>SERVICE</i>...]</p>
<p>Shows an object tree of one or more services. If <i>SERVICE</i> is specified, show object tree of the specified services only. Otherwise, show all object trees of all services on the bus that acquired at least one well-known name.</p><p>Added in version 218.</p> <p><b>introspect</b> <i>SERVICE</i> <i>OBJECT</i> [<i>INTERFACE</i>]</p>
<p>Show interfaces, methods, properties and signals of the specified object (identified by its path) on the specified service. If the interface argument is passed, the output is limited to members of the specified interface.</p><p>Added in version 218.</p> <p><b>call</b> <i>SERVICE</i> <i>OBJECT</i> <i>INTERFACE</i> <i>METHOD</i> [<i>SIGNATURE</i> [<i>ARGUMENT</i>...]]</p>
<p>Invoke a method and show the response. Takes a service name, object path, interface name and method name. If parameters shall be passed to the method call, a signature string is required, followed by the arguments, individually formatted as strings. For details on the formatting used, see below. To suppress output of the returned data, use the <b>--quiet</b> option.</p><p>Added in version 218.</p> <p><b>emit</b> <i>OBJECT</i> <i>INTERFACE</i> <i>SIGNAL</i> [<i>SIGNATURE</i> [<i>ARGUMENT</i>...]]</p>
<p>Emit a signal. Takes an object path, interface name and method name. If parameters shall be passed, a signature string is required, followed by the arguments, individually formatted as strings. For details on the formatting used, see below. To specify the destination of the signal, use the <b>--destination=</b> option.</p><p>Added in version 242.</p> <p><b>wait</b> [<i>SERVICE</i>] <i>OBJECT</i> <i>INTERFACE</i> <i>SIGNAL</i></p>
<p>Wait for a signal. Takes an object path, interface name, and signal name. Use the <b>--limit-messages=</b> option to wait for more than just one signal before exiting. To suppress output of the returned data, use the <b>--quiet</b> option. The service name may be omitted, in which case <b>busctl</b> will match signals from any sender.</p><p>Added in version 257.</p> <p><b>get-property</b> <i>SERVICE</i> <i>OBJECT</i> <i>INTERFACE</i> <i>PROPERTY</i>...</p>
<p>Retrieve the current value of one or more object properties. Takes a service name, object path, interface name and property name. Multiple properties may be specified at once, in which case their values will be shown one after the other, separated by newlines. The output is, by default, in terse format. Use <b>--verbose</b> for a more elaborate output format.</p><p>Added in version 218.</p> <p><b>set-property</b> <i>SERVICE</i> <i>OBJECT</i> <i>INTERFACE</i> <i>PROPERTY</i> <i>SIGNATURE</i> <i>ARGUMENT</i>...</p>
<p>Set the current value of an object property. Takes a service name, object path, interface name, property name, property signature, followed by a list of parameters formatted as strings.</p><p>Added in version 218.</p> <p><b>help</b></p>
<p>Show command syntax help.</p><p>Added in version 209.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--address=</b><b></b><i>ADDRESS</i></p>
<p>Connect to the bus specified by <i>ADDRESS</i> instead of using suitable defaults for either the system or user bus (see <b>--system</b> and <b>--user</b> options).</p><p>Added in version 209.</p> <p><b>--show-machine</b></p>
<p>When showing the list of peers, show a column containing the names of containers they belong to. See <b>systemd-machined.service</b>(8).</p><p>Added in version 209.</p> <p><b>--unique</b></p>
<p>When showing the list of peers, show only &quot;unique&quot; names (of the form &quot;:<i>number</i>.<i>number</i>&quot;).</p><p>Added in version 209.</p> <p><b>--acquired</b></p>
<p>The opposite of <b>--unique</b> — only &quot;well-known&quot; names will be shown.</p><p>Added in version 209.</p> <p><b>--activatable</b></p>
<p>When showing the list of peers, show only peers which have actually not been activated yet, but may be started automatically if accessed.</p><p>Added in version 209.</p> <p><b>--match=</b><b></b><i>MATCH</i></p>
<p>When showing messages being exchanged, show only the subset matching <i>MATCH</i>. See <b>sd_bus_add_match</b>(3).</p><p>Added in version 209.</p> <p><b>--size=</b></p>
<p>When used with the <b>capture</b> command, specifies the maximum bus message size to capture (&quot;snaplen&quot;). Defaults to 4096 bytes.</p><p>Added in version 218.</p> <p><b>--list</b></p>
<p>When used with the <b>tree</b> command, shows a flat list of object paths instead of a tree.</p><p>Added in version 218.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>When used with the <b>call</b> command, suppresses display of the response message payload. Note that even if this option is specified, errors returned will still be printed and the tool will indicate success or failure with the process exit code.</p><p>Added in version 218.</p> <p><b>--verbose</b></p>
<p>When used with the <b>call</b> or <b>get-property</b> command, shows output in a more verbose format.</p><p>Added in version 218.</p> <p><b>--xml-interface</b></p>
<p>When used with the <b>introspect</b> call, dump the XML description received from the D-Bus <b>org.freedesktop.DBus.Introspectable.Introspect</b> call instead of the normal output.</p><p>Added in version 243.</p> <p><b>--expect-reply=</b><b></b><i>BOOL</i></p>
<p>When used with the <b>call</b> command, specifies whether <b>busctl</b> shall wait for completion of the method call, output the returned method response data, and return success or failure via the process exit code. If this is set to &quot;no&quot;, the method call will be issued but no response is expected, the tool terminates immediately, and thus no response can be shown, and no success or failure is returned via the exit code. To only suppress output of the reply message payload, use <b>--quiet</b> above. Defaults to &quot;yes&quot;.</p><p>Added in version 218.</p> <p><b>--auto-start=</b><b></b><i>BOOL</i></p>
<p>When used with the <b>call</b> or <b>emit</b> command, specifies whether the method call should implicitly activate the called service, should it not be running yet but is configured to be auto-started. Defaults to &quot;yes&quot;.</p><p>Added in version 218.</p> <p><b>--allow-interactive-authorization=</b><b></b><i>BOOL</i></p>
<p>When used with the <b>call</b> command, specifies whether the services may enforce interactive authorization while executing the operation, if the security policy is configured for this. Defaults to &quot;yes&quot;.</p><p>Added in version 218.</p> <p><b>--timeout=</b><b></b><i>SECS</i></p>
<p>When used with the <b>call</b> command, specifies the maximum time to wait for method call completion. When used with the <b>monitor</b> command, since version v257, specifies the maximum time to wait for messages before automatically exiting. If no time unit is specified, assumes seconds. The usual other units are understood, too (ms, us, s, min, h, d, w, month, y). Note that this timeout does not apply if <b>--expect-reply=no</b> is used, when combined with the <b>call</b> command, as the tool does not wait for any reply message then. When not specified or when set to 0, the default of &quot;25s&quot; is assumed for the <b>call</b> command, and it is disabled for the <b>monitor</b> command.</p><p>Added in version 218.</p> <p><b>--limit-messages=</b><b></b><i>NUMBER</i>, <b>-N </b><b></b><i>NUMBER</i></p>
<p>When used with the <b>monitor</b> command, if enabled will make <b>busctl</b> exit when the specified number of messages have been received and printed. This is useful in combination with <b>--match=</b>, to wait for the specified number of occurrences of specific D-Bus messages. While if not specified or is set to special value &quot;infinity&quot;, the default is to keep monitoring without limitations.</p><p>When used with the <b>wait</b> command, it will make <b>busctl</b> exit when the specified number of DBus signals have been received and printed. Setting it to special value &quot;infinity&quot; will sustain <b>busctl</b> to receive and print signals continuously without limitations. When nothing is specified, the default is to exit immediately after receiving and printing the first signal.</p>
<p>Added in version 257.</p> <p><b>--augment-creds=</b><b></b><i>BOOL</i></p>
<p>Controls whether credential data reported by <b>list</b> or <b>status</b> shall be augmented with data from /proc/. When this is turned on, the data shown is possibly inconsistent, as the data read from /proc/ might be more recent than the rest of the credential information. Defaults to &quot;yes&quot;.</p><p>Added in version 218.</p> <p><b>--watch-bind=</b><b></b><i>BOOL</i></p>
<p>Controls whether to wait for the specified <b>AF_UNIX</b> bus socket to appear in the file system before connecting to it. Defaults to off. When enabled, the tool will watch the file system until the socket is created and then connect to it.</p><p>Added in version 237.</p> <p><b>--destination=</b><b></b><i>SERVICE</i></p>
<p>Takes a service name. When used with the <b>emit</b> command, a signal is emitted to the specified service.</p><p>Added in version 242.</p> <p><b>--user</b></p>
<p>Talk to the service manager of the calling user, rather than the service manager of the system.</p>
<p><b>--system</b></p>
<p>Talk to the service manager of the system. This is the implied default.</p>
<p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>-C</b>, <b>--capsule=</b></p>
<p>Execute operation on a capsule. Specify a capsule name to connect to. See <b>capsule@.service</b>(5) for details about capsules.</p><p>Added in version 256.</p> <p><b>-l</b>, <b>--full</b></p>
<p>Do not ellipsize the output in <b>list</b> command.</p><p>Added in version 245.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> if running on a terminal, and <b>--json=short</b> otherwise.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>PARAMETER FORMATTING</h2>
<p>The <b>call</b> and <b>set-property</b> commands take a signature string followed by a list of parameters formatted as string (for details on D-Bus signature strings, see the <b>Type system chapter of the D-Bus specification</b>[2]). For simple types, each parameter following the signature should simply be the parameter's value formatted as string. Positive boolean values may be formatted as &quot;true&quot;, &quot;yes&quot;, &quot;on&quot;, or &quot;1&quot;; negative boolean values may be specified as &quot;false&quot;, &quot;no&quot;, &quot;off&quot;, or &quot;0&quot;. For arrays, a numeric argument for the number of entries followed by the entries shall be specified. For variants, the signature of the contents shall be specified, followed by the contents. For dictionaries and structs, the contents of them shall be directly specified.</p>
<p>For example,</p>
 <pre>s jawoll</pre> <p>is the formatting of a single string &quot;jawoll&quot;.</p>
 <pre>as 3 hello world foobar</pre> <p>is the formatting of a string array with three entries, &quot;hello&quot;, &quot;world&quot; and &quot;foobar&quot;.</p>
 <pre>a{sv} 3 One s Eins Two u 2 Yes b true</pre> <p>is the formatting of a dictionary array that maps strings to variants, consisting of three entries. The string &quot;One&quot; is assigned the string &quot;Eins&quot;. The string &quot;Two&quot; is assigned the 32-bit unsigned integer 2. The string &quot;Yes&quot; is assigned a positive boolean.</p>
<p>Note that the <b>call</b>, <b>get-property</b>, <b>introspect</b> commands will also generate output in this format for the returned data. Since this format is sometimes too terse to be easily understood, the <b>call</b> and <b>get-property</b> commands may generate a more verbose, multi-line output when passed the <b>--verbose</b> option.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Write and Read a Property</b></p>
<p>The following two commands first write a property and then read it back. The property is found on the &quot;/org/freedesktop/systemd1&quot; object of the &quot;org.freedesktop.systemd1&quot; service. The name of the property is &quot;LogLevel&quot; on the &quot;org.freedesktop.systemd1.Manager&quot; interface. The property contains a single string:</p>
 <pre># busctl set-property org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager LogLevel s debug
# busctl get-property org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager LogLevel
s &quot;debug&quot;</pre> <p><b>Example 2. Terse and Verbose Output</b></p>
<p>The following two commands read a property that contains an array of strings, and first show it in terse format, followed by verbose format:</p>
 <pre>$ busctl get-property org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager Environment
as 2 &quot;LANG=en_US.UTF-8&quot; &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin&quot;
$ busctl get-property --verbose org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager Environment
ARRAY &quot;s&quot; {
        STRING &quot;LANG=en_US.UTF-8&quot;;
        STRING &quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin&quot;;
};</pre> <p><b>Example 3. Invoking a Method</b></p>
<p>The following command invokes the &quot;StartUnit&quot; method on the &quot;org.freedesktop.systemd1.Manager&quot; interface of the &quot;/org/freedesktop/systemd1&quot; object of the &quot;org.freedesktop.systemd1&quot; service, and passes it two strings &quot;cups.service&quot; and &quot;replace&quot;. As a result of the method call, a single object path parameter is received and shown:</p>
 <pre># busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager StartUnit ss &quot;cups.service&quot; &quot;replace&quot;
o &quot;/org/freedesktop/systemd1/job/42684&quot;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b>D-Bus</b>[3], <b>sd-bus</b>(3), <b><a href="/docs/linux/man/1-varlinkctl/">varlinkctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b><a href="/docs/linux/man/1-wireshark/">wireshark</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>PCAP Next Generation (pcapng) Capture File Format</dd>
</dl>
<p>https://github.com/pcapng/pcapng/</p>
<dl> 
<dt> 2.</dt> 
<dd>Type system chapter of the D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#type-system</p>
<dl> 
<dt> 3.</dt> 
<dd>D-Bus</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/dbus</p>
