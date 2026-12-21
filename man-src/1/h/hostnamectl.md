---

title: "hostnamectl(1)"
name: "hostnamectl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hostnamectl/"
description: "hostnamectl – Control the system hostname"
---

<p>hostnamectl – Control the system hostname</p> <h2>SYNOPSIS</h2>
<pre><code>hostnamectl [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>hostnamectl</b> may be used to query and change the system hostname and related settings.</p>
<p><b>systemd-hostnamed.service</b>(8) and this tool distinguish three different hostnames: the high-level &quot;pretty&quot; hostname which might include all kinds of special characters (e.g. &quot;Lennart's Laptop&quot;), the &quot;static&quot; hostname which is the user-configured hostname (e.g. &quot;lennarts-laptop&quot;), and the transient hostname which is a fallback value received from network configuration (e.g. &quot;node12345678&quot;). If a static hostname is set to a valid value, then the transient hostname is not used.</p>
<p>Note that the pretty hostname has little restrictions on the characters and length used, while the static and transient hostnames are limited to the usually accepted characters of Internet domain names, and 64 characters at maximum (the latter being a Linux limitation).</p>
<p>Use <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) to initialize the system hostname for mounted (but not booted) system images.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>status</b></p>
<p>Show system hostname and related information. If no command is specified, this is the implied default.</p><p>Added in version 195.</p> <p><b>hostname</b> [<i>NAME</i>]</p>
<p>If no argument is given, print the system hostname. If an optional argument <i>NAME</i> is provided then the command changes the system hostname to <i>NAME</i>. By default, this will alter the pretty, the static, and the transient hostname alike; however, if one or more of <b>--static</b>, <b>--transient</b>, <b>--pretty</b> are used, only the selected hostnames are changed. If the pretty hostname is being set, and static or transient are being set as well, the specified hostname will be simplified in regards to the character set used before the latter are updated. This is done by removing special characters and spaces. This ensures that the pretty and the static hostname are always closely related while still following the validity rules of the specific name. This simplification of the hostname string is not done if only the transient and/or static hostnames are set, and the pretty hostname is left untouched.</p><p>The static and transient hostnames must each be either a single DNS label (a string composed of 7-bit ASCII lower-case characters and no spaces or dots, limited to the format allowed for DNS domain name labels), or a sequence of such labels separated by single dots that forms a valid DNS FQDN. The hostname must be at most 64 characters, which is a Linux limitation (DNS allows longer names).</p>
<p>If the question mark character &quot;?&quot; appears in the hostname, it is automatically substituted by a hexadecimal character derived from the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) when applied, securely and deterministically by cryptographic hashing. Example: &quot;foobar-????-????&quot; will automatically expand to &quot;foobar-92a9-061c&quot; or similar, depending on the local machine ID.</p>
<p>Added in version 249.</p> <p><b>icon-name</b> [<i>NAME</i>]</p>
<p>If no argument is given, print the icon name of the system. If an optional argument <i>NAME</i> is provided then the command changes the icon name to <i>NAME</i>. The icon name is used by some graphical applications to visualize this host. The icon name should follow the <b>Icon Naming Specification</b>[1].</p><p>Added in version 249.</p> <p><b>chassis</b> [<i>TYPE</i>]</p>
<p>If no argument is given, print the chassis type. If an optional argument <i>TYPE</i> is provided then the command changes the chassis type to <i>TYPE</i>. The chassis type is used by some graphical applications to visualize the host or alter user interaction. Currently, the following chassis types are defined: &quot;desktop&quot;, &quot;laptop&quot;, &quot;convertible&quot;, &quot;server&quot;, &quot;tablet&quot;, &quot;handset&quot;, &quot;watch&quot;, &quot;embedded&quot;, as well as the special chassis types &quot;vm&quot; and &quot;container&quot; for virtualized systems that lack an immediate physical chassis.</p><p>Added in version 249.</p> <p><b>deployment</b> [<i>ENVIRONMENT</i>]</p>
<p>If no argument is given, print the deployment environment. If an optional argument <i>ENVIRONMENT</i> is provided then the command changes the deployment environment to <i>ENVIRONMENT</i>. Argument <i>ENVIRONMENT</i> must be a single word without any control characters. One of the following is suggested: &quot;development&quot;, &quot;integration&quot;, &quot;staging&quot;, &quot;production&quot;.</p><p>Added in version 249.</p> <p><b>location</b> [<i>LOCATION</i>]</p>
<p>If no argument is given, print the location string for the system. If an optional argument <i>LOCATION</i> is provided then the command changes the location string for the system to <i>LOCATION</i>. Argument <i>LOCATION</i> should be a human-friendly, free-form string describing the physical location of the system, if it is known and applicable. This may be as generic as &quot;Berlin, Germany&quot; or as specific as &quot;Left Rack, 2nd Shelf&quot;.</p><p>Added in version 249.</p> <p><b>tags</b> [<i>TAG</i>...]</p>
<p>If no argument is given, print the machine tags currently configured, as a colon-separated list. If one or more <i>TAG</i> arguments are provided then the command replaces the configured tags with the specified ones. Each argument may itself be a colon-separated list of tags, so that the tags may be specified either as multiple arguments or as a single colon-separated argument, or any combination thereof. Duplicate tags are removed and the resulting list is sorted before being stored. To remove all tags, invoke the command with a single empty string argument.</p><p>Machine tags are short labels that may be used to classify and group machines for management purposes, for example to identify the role a machine plays in a deployment, the fleet or organizational unit it belongs to, or any other administrator-defined attribute. Each individual tag must be 1...255 characters long and consist only of ASCII alphanumeric characters, &quot;-&quot; and &quot;.&quot;. The tags are stored in the <i>TAGS=</i> field of /etc/machine-info; see <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5) for details. They may also be matched against with the <i>ConditionMachineTag=</i>/<i>AssertMachineTag=</i> unit settings, see <b>systemd.unit</b>(5).</p>
<p>Added in version 261.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--static</b>, <b>--transient</b>, <b>--pretty</b></p>
<p>If <b>status</b> is invoked (or no explicit command is given) and one of these switches is specified, <b>hostnamectl</b> will print out just this selected hostname.</p><p>This selection does not apply to JSON output: with <b>--json=</b>, <b>status</b> always prints the full status object.</p>
<p>If used with <b>hostname</b>, only the selected hostnames will be updated. When more than one of these switches are specified, all the specified hostnames will be updated.</p>
<p>Added in version 195.</p> <p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating &quot;@&quot; character. If the special string &quot;.host&quot; is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: &quot;--user --machine=lennart@.host&quot;). If the &quot;@&quot; syntax is not used, the connection is made as root user. If the &quot;@&quot; syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and &quot;.host&quot; are implied.</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> if running on a terminal, and <b>--json=short</b> otherwise.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1), <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5), <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd-hostnamed.service</b>(8), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Icon Naming Specification</dd>
</dl>
<p>https://specifications.freedesktop.org/icon-naming/latest</p>
