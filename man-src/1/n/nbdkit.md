---
title: "nbdkit(1)"
name: "nbdkit"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit/"
description: "nbdkit – network block device (NBD) server"
---

<p>nbdkit – network block device (NBD) server</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit [-4|--ipv4-only] [-6|--ipv6-only]
        [-D|--debug PLUGIN|FILTER|nbdkit.FLAG=N]
        [--exit-with-parent] [-e|--exportname EXPORTNAME]
        [--filter=FILTER ...] [-f|--foreground]
        [-g|--group GROUP] [-i|--ipaddr IPADDR] [--keepalive]
        [--log=default|stderr|syslog|null|/path]
        [--mask-handshake=MASK] [--name=NAME]
        [-n|--newstyle] [--no-mc|--no-meta-contexts]
        [--no-sr|--no-structured-replies] [-o|--oldstyle]
        [-P|--pidfile PIDFILE] [-p|--port PORT] [--print-uri]
        [-r|--readonly] [--run 'COMMAND ARGS ...']
        [--selinux-label=LABEL] [-s|--single]
        [--swap] [-t|--threads THREADS]
        [--timeout=TIMEOUT] [--tls=off|on|require]
        [--tls-certificates=/path/to/certificates]
        [--tls-priority=PRIORITY]
        [--tls-psk=/path/to/pskfile] [--tls-verify-peer]
        [-U|--unix SOCKET|-] [-u|--user USER]
        [-v|--verbose] [--vsock]
        PLUGIN
        [[KEY=]VALUE [KEY=VALUE [...]]] | @PATH
 nbdkit --dump-config
 nbdkit PLUGIN --dump-plugin
 nbdkit --help
 nbdkit [-V|--version]
 nbdkit [--short-options|--long-options]</code></pre><h2>DESCRIPTION</h2>
<p>Network Block Device (NBD) is a network protocol for accessing block devices over the network. Block devices are hard disks and things that behave like hard disks such as disk images and virtual machines.</p>
<p>nbdkit is an NBD server, and also a powerful toolkit for creating your own NBD servers from “unconventional” sources. nbdkit ships with many plugins for performing common tasks like serving local files.</p> <h3>Plugins and filters</h3>
<p>nbdkit is different from other NBD servers because you can easily create new Network Block Device sources by writing a few glue functions, possibly in C, or perhaps in a high level language like Perl or Python. The liberal licensing of nbdkit is meant to allow you to link nbdkit with proprietary libraries or to include nbdkit in proprietary code.</p>
<p>If you want to write your own nbdkit plugin you should read <b>nbdkit-plugin</b>(3).</p>
<p>nbdkit also has a concept of filters which can be layered on top of plugins. Several filters are provided with nbdkit and if you want to write your own you should read <b>nbdkit-filter</b>(3).</p> <h2>EXAMPLES</h2> <h3>Basic file serving</h3>
<ul> <li>Serve file <i>disk.img</i> on port 10809 using <b>nbdkit-file-plugin</b>(1), and connect to it using <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1):  <pre> nbdkit file disk.img
 guestfish --rw --format=raw -a nbd://localhost
    </pre> </li> <li>Serve file <i>disk.img</i> on port 10809, requiring clients to use encrypted (TLS) connections:  <pre> nbdkit --tls=require file disk.img
    </pre> </li>
</ul> <h3>Other nbdkit plugins</h3>
<ul> <li>Create a small disk containing test patterns using <b>nbdkit-data-plugin</b>(1):  <pre> nbdkit data ' ( 0x55 0xAA )*2048 '
    </pre> </li> <li>Forward an NBD connection to a remote server over HTTPS or SSH using <b>nbdkit-curl-plugin</b>(1) or <b>nbdkit-ssh-plugin</b>(1):  <pre> nbdkit -r curl https://example.com/disk.img
    </pre>  <pre> nbdkit ssh host=example.com /var/tmp/disk.img
    </pre> </li> <li>Create a sparse 1 terabyte RAM disk using <b>nbdkit-memory-plugin</b>(1) and use it as a loop device (<b>nbdkit-loop</b>(1)):  <pre> nbdkit memory 1T
 nbd-client localhost /dev/nbd0
    </pre> </li> <li>Create a floppy disk image containing files from a local directory using <b>nbdkit-floppy-plugin</b>(1):  <pre> nbdkit floppy dir/
    </pre> </li>
</ul> <h3>Combining plugins and filters</h3>
<ul> <li>Serve only the first partition from compressed disk image <i>disk.img.xz</i>, combining <b>nbdkit-partition-filter</b>(1), <b>nbdkit-xz-filter</b>(1) and <b>nbdkit-file-plugin</b>(1).  <pre> nbdkit --filter=partition --filter=xz file disk.img.xz partition=1
    </pre> <p>To understand this command line:</p>  <pre>                             plugin name and plugin parameter
                                               │
                                       ┌───────┴──────┐
                                       │              │
 nbdkit --filter=partition --filter=xz file disk.img.xz partition=1
                 │              │                          │
                 └──────────────┴────┬─────────────────────┘
                                     │
                        filters and filter parameter
    </pre> </li> <li>Create a scratch, empty nbdkit device and inject errors and delays, for testing clients, using <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-error-filter</b>(1) and <b>nbdkit-delay-filter</b>(1):  <pre> nbdkit --filter=error --filter=delay memory 100M \
        error-rate=10% rdelay=1 wdelay=1
    </pre> </li>
</ul> <h3>Writing plugins in shell script</h3>
<ul> <li>Write a simple, custom plugin in shell script using <b>nbdkit-sh-plugin</b>(3):  <pre> nbdkit sh - &lt;&lt;'EOF'
   case &quot;$1&quot; in
     get_size) echo 1M ;;
     pread) dd if=/dev/zero count=$3 iflag=count_bytes ;;
     *) exit 2 ;;
   esac
 EOF
    </pre> </li> <li>The same example as above can be written entirely on the command line using <b>nbdkit-eval-plugin</b>(1):  <pre> nbdkit eval get_size='echo 1M' \
             pread='dd if=/dev/zero count=$3 iflag=count_bytes'
    </pre> </li>
</ul> <h3>Display information</h3>
<p>Display information about nbdkit or a specific plugin:</p>

<pre> nbdkit --help
 nbdkit --version
 nbdkit --dump-config
 nbdkit example1 --help
 nbdkit example1 --dump-plugin
</pre> <h3>NBD URIs and endpoints</h3>
<p>NBD has a way to specify the URI of an NBD endpoint to make it easy to interconnect NBD tools. Use the nbdkit <i>--print-uri</i> option to print the URI of this server instance. For example:</p>

<pre> $ nbdkit -U /tmp/socket --print-uri null
 nbd+unix://?socket=/tmp/socket
 Shell-quoted URI: &quot;nbd+unix://?socket=/tmp/socket&quot;
 Command to query the NBD endpoint:
   nbdinfo &quot;nbd+unix://?socket=/tmp/socket&quot;
</pre>
<p>For common URI formats and extensions supported by libnbd see <b>nbd_connect_uri</b>(3).</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief command line usage information and exit.</dd> 
<dt><b>-4</b></dt> 
 
<dt><b>--ipv4-only</b></dt> 
 
<dt><b>-6</b></dt> 
 
<dt><b>--ipv6-only</b></dt> 
<dd>When a non-numeric argument is passed to the <i>-i</i> option (such as a Fully Qualified Domain Name, or a host name from &quot;/etc/hosts&quot;), restrict the name resolution to IPv4 or IPv6 addresses. <p>When the <i>-i</i> option is omitted, listen on only the IPv4 or IPv6 address of all interfaces (0.0.0.0 or &quot;::&quot;, respectively).</p> <p>When both <i>-4</i> and <i>-6</i> options are present on the command line, the last one takes effect.</p> </dd> 
<dt><b>-D</b> PLUGIN<b>.</b>FLAG<b>=</b>N</dt> 
 
<dt><b>-D</b> FILTER<b>.</b>FLAG<b>=</b>N</dt> 
 
<dt><b>--debug</b> PLUGIN<b>.</b>FLAG<b>=</b>N</dt> 
 
<dt><b>--debug</b> FILTER<b>.</b>FLAG<b>=</b>N</dt> 
<dd>Set the plugin or filter Debug Flag called &quot;FLAG&quot; to the integer value &quot;N&quot;. See &quot;Debug Flags&quot; in <b>nbdkit-plugin</b>(3).</dd> 
<dt><b>-D</b> <b>nbdkit.</b>FLAG<b>=</b>N</dt> 
 
<dt><b>--debug</b> <b>nbdkit.</b>FLAG<b>=</b>N</dt> 
<dd>(nbdkit ≥ 1.18) <p>Set the nbdkit server Debug Flag called &quot;FLAG&quot; to the integer value &quot;N&quot;. See &quot;SERVER DEBUG FLAGS&quot; below.</p> </dd> 
<dt><b>--dump-config</b></dt> 
<dd>Dump out the compile-time configuration values and exit. See <b>nbdkit-probing</b>(1).</dd> 
<dt><b>--dump-plugin</b></dt> 
<dd>Dump out information about the plugin and exit. See <b>nbdkit-probing</b>(1).</dd> 
<dt><b>--exit-with-parent</b></dt> 
<dd>If the parent process exits, we exit. This can be used to avoid complicated cleanup or orphaned nbdkit processes. There are some important caveats with this, see &quot;EXIT WITH PARENT&quot; in <b>nbdkit-captive</b>(1). <p>An alternative to this is &quot;CAPTIVE NBDKIT&quot; in <b>nbdkit-captive</b>(1).</p> <p>This option implies <i>--foreground</i>.</p> </dd> 
<dt><b>-e</b> EXPORTNAME</dt> 
 
<dt><b>--export=</b>EXPORTNAME</dt> 
 
<dt><b>--export-name=</b>EXPORTNAME</dt> 
 
<dt><b>--exportname=</b>EXPORTNAME</dt> 
<dd>Set a preferred exportname to expose in the shell environment created during <i>--run</i>. The use of this option without <i>--run</i> has no effect. This option does <i>not</i> change what nbdkit advertises as a server, but can aid in writing a captive client that wants to access particular content from a plugin that differentiates content based on the client's choice of export name. <p>If not set, the <i>--run</i> environment is set to access the default exportname &quot;&quot; (empty string).</p> </dd> 
<dt><b>--filter=</b>FILTER</dt> 
<dd>Add a filter before the plugin. This option may be given one or more times to stack filters in front of the plugin. They are processed in the order they appear on the command line. See &quot;FILTERS&quot; and <b>nbdkit-filter</b>(3).</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--foreground</b></dt> 
 
<dt><b>--no-fork</b></dt> 
<dd><i>Don't</i> fork into the background.</dd> 
<dt><b>-g</b> GROUP</dt> 
 
<dt><b>--group=</b>GROUP</dt> 
<dd>Change group to &quot;GROUP&quot; after starting up. A group name or numeric group ID can be used. <p>The server needs sufficient permissions to be able to do this. Normally this would mean starting the server up as root.</p> <p>See also <i>-u</i>.</p> </dd> 
<dt><b>-i</b> IPADDR</dt> 
 
<dt><b>--ip-addr=</b>IPADDR</dt> 
 
<dt><b>--ipaddr=</b>IPADDR</dt> 
<dd>Listen on the specified interface. The default is to listen on all interfaces. See also <i>-4</i>, <i>-6</i>, and <i>-p</i>.</dd> 
<dt><b>--keep-alive</b></dt> 
 
<dt><b>--keepalive</b></dt> 
<dd>Enable TCP keepalive (&quot;SO_KEEPALIVE&quot;) on TCP sockets. This can allow clients that reboot to be detected earlier. You may also have to adjust kernel parameters. For Linux see: https://tldp.org/HOWTO/TCP-Keepalive-HOWTO/usingkeepalive.html <p>Only has an effect if nbdkit uses a TCP socket (so not for <i>-U</i>, <i>-s</i>, etc.)</p> </dd> 
<dt><b>--log=stderr</b></dt> 
 
<dt><b>--log=syslog</b></dt> 
 
<dt><b>--log=null</b></dt> 
 
<dt><b>--log=</b>/path</dt> 
 
<dt><b>--log=default</b></dt> 
<dd>Send error messages to standard error (<i>--log=stderr</i>), or to the system log (<i>--log=syslog</i>), discard them completely (<i>--log=null</i>, not recommended for normal use), or append them to a file (which must be an absolute path). <p>The default (if <i>--log</i> is not used, or if you use <i>--log=default</i>) is: send error messages to stderr, unless nbdkit forks into the background in which case they are sent to syslog.</p> <p>These messages can be generated from plugins by calling <b>nbdkit_error</b>(3) or <b>nbdkit_verror</b>(3).</p> <p>Debug messages (<i>-v</i>/<i>--verbose</i>) always go to standard error and are never sent to the system log.</p> </dd> 
<dt><b>--long-options</b></dt> 
<dd>List the long command line options (those starting with <i>--</i>) supported by this build of nbdkit. The options are listed one per line, and then nbdkit exits. This is used mainly to implement tab completion. See also <i>--short-options</i>.</dd> 
<dt><b>--mask-handshake=</b>MASK</dt> 
<dd>This option can be used to mask off particular global features which are advertised during new-style handshake (defaulting to all supported bits set). See <b>nbdkit-protocol</b>(1).</dd> 
<dt><b>--name=</b>NAME</dt> 
<dd>Name this nbdkit instance. This allows you to associate names with nbdkit processes, if you have several. The name appears in error and debug messages, but is otherwise unused by nbdkit. The name can be any string, but usually a short string containing only letters, numbers and common punctuation is best. See also <b>nbdkit_name</b>(3).</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--new-style</b></dt> 
 
<dt><b>--newstyle</b></dt> 
<dd>Use the newstyle NBD protocol. This is the default in nbdkit ≥ 1.3. In earlier versions the default was oldstyle. See <b>nbdkit-protocol</b>(1).</dd> 
<dt><b>--no-mc</b></dt> 
 
<dt><b>--no-meta-contexts</b></dt> 
<dd>Do not advertise meta contexts. Normally, nbdkit handles all client requests for arbitrary meta context names, with the response being affirmative for only the &quot;base:allocation&quot; meta context (nbdkit synthesizes this context even when the plugin does not support extents), so that clients can use the block status command. However, meta contexts are not a mandatory part of the newstyle NBD protocol, so this option can be used to debug client fallbacks for dealing with older servers that lack meta context support. See <b>nbdkit-protocol</b>(1).</dd> 
<dt><b>--no-sr</b></dt> 
 
<dt><b>--no-structured-replies</b></dt> 
<dd>Do not advertise structured replies. A client must request structured replies to take advantage of block status and potential sparse reads; however, as structured reads are not a mandatory part of the newstyle NBD protocol, this option can be used to debug client fallbacks for dealing with older servers. See <b>nbdkit-protocol</b>(1).</dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--old-style</b></dt> 
 
<dt><b>--oldstyle</b></dt> 
<dd>Use the oldstyle NBD protocol. This <i>was</i> the default in nbdkit ≤ 1.2, but now the default is newstyle. Note this is incompatible with newer features such as export names and TLS. See <b>nbdkit-protocol</b>(1).</dd> 
<dt><b>-P</b> PIDFILE</dt> 
 
<dt><b>--pid-file=</b>PIDFILE</dt> 
 
<dt><b>--pidfile=</b>PIDFILE</dt> 
<dd>Write &quot;PIDFILE&quot; (containing the process ID of the server) after nbdkit becomes ready to accept connections. <p>If the file already exists, it is overwritten. nbdkit <i>does not</i> delete the file when it exits.</p> </dd> 
<dt><b>-p</b> PORT</dt> 
 
<dt><b>--port=</b>PORT</dt> 
<dd>Change the TCP/IP port number on which nbdkit serves requests. The default is 10809. See also <i>-i</i>.</dd> 
<dt><b>-p 0</b></dt> 
 
<dt><b>--port=0</b></dt> 
<dd>Setting port to 0 causes nbdkit to bind to a random free port number. On a dual-stack host it will usually bind to a <i>different</i> localhost port number for IPv4 and IPv6. <p>Currently <i>--print-uri</i> will still print the port as &quot;:0&quot; (this is a bug), but the true port is available using the $port variable in <i>--run</i> scripts.</p> </dd> 
<dt><b>--print-uri</b></dt> 
<dd>Print the URI. See &quot;NBD URIs and endpoints&quot; above.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--read-only</b></dt> 
 
<dt><b>--readonly</b></dt> 
<dd>The export will be read-only. If a client writes, then it will get an error. <p>Note that some plugins inherently don't support writes. With those plugins the <i>-r</i> option is added implicitly.</p> <p><b>nbdkit-cow-filter</b>(1) can be placed over read-only plugins to provide copy-on-write (or &quot;snapshot&quot;) functionality. If you are using qemu as a client then it also supports snapshots. <b>nbdkit-readonly-filter</b>(1) or <b>nbdkit-protect-filter</b>(1) can selectively add write-protection.</p> </dd> 
<dt><b>--run</b> 'COMMAND ARGS ...'</dt> 
<dd>Run nbdkit as a captive subprocess of the command. When the command exits, nbdkit is killed. See &quot;CAPTIVE NBDKIT&quot; in <b>nbdkit-captive</b>(1). <p>Note that the command is executed by <i>/bin/sh</i>. On some platforms like Debian this might not be a full-featured shell.</p> <p>This option implies <i>--foreground</i>.</p> <p>In nbdkit ≤ 1.34 you normally had to add <i>-U -</i>, otherwise nbdkit would use a TCP/IP port which was not what you wanted. In nbdkit ≥ 1.36, using <i>--run</i> implies <i>-U -</i>. If you want the old behaviour of nbdkit then you must use the <i>--port</i> option explicitly.</p> </dd> 
<dt><b>--selinux-label=</b>SOCKET-LABEL</dt> 
<dd>Apply the SELinux label &quot;SOCKET-LABEL&quot; to the nbdkit listening socket. <p>The common — perhaps only — use of this option is to allow libvirt guests which are using SELinux and sVirt confinement to access nbdkit Unix domain sockets. The example below shows how to do this. Note that the socket and filesystem labels are different.</p>  <pre> nbdkit -U /tmp/sock --selinux-label=system_u:object_r:svirt_socket_t:s0 ...
 chcon system_u:object_r:svirt_image_t:s0 /tmp/sock
    </pre> </dd> 
<dt><b>--short-options</b></dt> 
<dd>List the short command line options (single letter options starting with <i>-</i>) supported by this build of nbdkit. The options are listed one per line, and then nbdkit exits. This is used mainly to implement tab completion. See also <i>--long-options</i>.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--single</b></dt> 
 
<dt><b>--stdin</b></dt> 
<dd>Don't fork. Handle a single NBD connection on stdin/stdout. After stdin closes, the server exits. <p>You can use this option to run nbdkit from inetd or similar superservers; or just for testing; or if you want to run nbdkit in a non-conventional way. Note that if you want to run nbdkit from systemd, then it may be better to use &quot;SOCKET ACTIVATION&quot; in <b>nbdkit-service</b>(1) instead of this option.</p> <p>This option implies <i>--foreground</i>.</p> </dd> 
<dt><b>--swap</b></dt> 
<dd>(nbdkit ≥ 1.18) <p>Specifies that the NBD device will be used as swap space loop mounted on the same machine which is running nbdkit. To avoid deadlocks this locks the whole nbdkit process into memory using <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2). This may require additional permissions, such as starting the server as root or raising the &quot;RLIMIT_MEMLOCK&quot; (<b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1) <i>-l</i>) limit on the process.</p> </dd> 
<dt><b>-t</b> THREADS</dt> 
 
<dt><b>--threads=</b>THREADS</dt> 
<dd>Set the number of threads to be used per connection, which in turn controls the number of outstanding requests that can be processed at once. Only matters for plugins with thread_model=parallel (where it defaults to 16). To force serialized behavior (useful if the client is not prepared for out-of-order responses), set this to 1.</dd> 
<dt><b>--timeout=</b>TIMEOUT</dt> 
<dd>(nbdkit ≥ 1.42, not Windows) <p>If the client does not negotiate a full NBD session within &quot;TIMEOUT&quot; seconds, then drop the connection. This can be used as an additional security measure to ensure that clients don't consume resources by opening lots of connections and then not negotiating (or negotiating slowly) the full NBD session. It is particularly useful in conjunction with TLS client authentication (see <b>nbdkit-tls</b>(1)).</p> <p>The timeout is measured from the point of the initial TCP connection to the point where NBD session negotiation ends (including TLS, if used). If the timeout is exceeded during this negotiation, the connection is dropped. Setting this too low will cause problems for clients listing lots of exports.</p> <p>The default is <i>no timeout</i>.</p> <p>&quot;TIMEOUT&quot; can be any format supported by <b>nbdkit_parse_delay</b>(3).</p> </dd> 
<dt><b>--tls=off</b></dt> 
 
<dt><b>--tls=on</b></dt> 
 
<dt><b>--tls=require</b></dt> 
<dd>Disable, enable or require TLS (authentication and encryption support). See <b>nbdkit-tls</b>(1).</dd> 
<dt><b>--tls-certificates=</b>/path/to/certificates</dt> 
<dd>Set the path to the TLS certificates directory. If not specified, some built-in paths are checked. See <b>nbdkit-tls</b>(1) for more details.</dd> 
<dt><b>--tls-priority=</b>PRIORITY</dt> 
<dd>Override the TLS priority string. The TLS priority controls which ciphers, key exchange methods and MACs are used and in what order. See &quot;Priority strings&quot; in the GnuTLS manual <p>The default may be set when nbdkit is built (and if not set, defaults to &quot;NORMAL&quot;).</p> </dd> 
<dt><b>--tls-psk=</b>/path/to/pskfile</dt> 
<dd>Set the path to the pre-shared keys (PSK) file. If used, this overrides certificate authentication. There is no built-in path. See <b>nbdkit-tls</b>(1) for more details.</dd> 
<dt><b>--tls-verify-peer</b></dt> 
<dd>Enables TLS client certificate verification. The default is <i>not</i> to check the client's certificate.</dd> 
<dt><b>-U</b> SOCKET</dt> 
 
<dt><b>--unix=</b>SOCKET</dt> 
 
<dt><b>-U -</b></dt> 
 
<dt><b>--unix -</b></dt> 
<dd>Accept connections on the Unix domain socket &quot;SOCKET&quot; (which is a path). <p>nbdkit creates this socket, but it will probably have incorrect permissions (too permissive). If it is a problem that some unauthorized user could connect to this socket between the time that nbdkit starts up and the authorized user connects, then put the socket into a directory that has restrictive permissions.</p> <p>nbdkit does <b>not</b> delete the socket file when it exits. The caller should delete the socket file after use (else if you try to start nbdkit up again you will get an &quot;Address already in use&quot; error).</p> <p>If the socket name is <i>-</i> then nbdkit generates a randomly named private socket. This is implied by the <i>--run</i> option. See also &quot;CAPTIVE NBDKIT&quot; in <b>nbdkit-captive</b>(1).</p> </dd> 
<dt><b>-u</b> USER</dt> 
 
<dt><b>--user=</b>USER</dt> 
<dd>Change user to &quot;USER&quot; after starting up. A user name or numeric user ID can be used. <p>The server needs sufficient permissions to be able to do this. Normally this would mean starting the server up as root.</p> <p>See also <i>-g</i>.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages. <p>It's a good idea to use <i>-f</i> as well so the process does not fork into the background. The messages are sent to stderr. Note they are <i>not</i> affected by the <i>--log</i> option (which is only for error messages).</p> <p>These messages can be generated from plugins by calling <b>nbdkit_debug</b>(3) or <b>nbdkit_vdebug</b>(3).</p> </dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print the version number of nbdkit and exit. <p>The <i>--dump-config</i> option provides separate major and minor numbers and may be easier to parse from shell scripts.</p> </dd> 
<dt><b>--vsock</b></dt> 
<dd>(nbdkit ≥ 1.16) <p>Use the AF_VSOCK protocol (instead of TCP/IP). You must use this in conjunction with <i>-p</i>/<i>--port</i>. See &quot;AF_VSOCK&quot; in <b>nbdkit-service</b>(1).</p> </dd>
</dl> <h2>PLUGIN NAME</h2>
<p>You can give the full path to the plugin, like this:</p>

<pre> nbdkit $libdir/nbdkit/plugins/nbdkit-file-plugin.so [...]
</pre>
<p>but it is usually more convenient to use this equivalent syntax:</p>

<pre> nbdkit file [...]
</pre>
<p>$libdir is set at compile time. To print it out, do:</p>

<pre> nbdkit --dump-config
</pre> <h2>PLUGIN CONFIGURATION</h2>
<p>After specifying the plugin name you can (optionally, it depends on the plugin) give plugin configuration on the command line in the form of &quot;key=value&quot;. For example:</p>

<pre> nbdkit file file=disk.img
</pre>
<p>To list all the options supported by a plugin, do:</p>

<pre> nbdkit --help file
</pre>
<p>To dump information about a plugin, do:</p>

<pre> nbdkit file --dump-plugin
</pre> <h3>Magic parameters</h3>
<p>Some plugins declare a special &quot;magic config key&quot;. This is a key which is assumed if no &quot;key=&quot; part is present. For example:</p>

<pre> nbdkit file disk.img
</pre>
<p>is assumed to be &quot;file=disk.img&quot; because the file plugin declares &quot;file&quot; as its magic config key. There can be ambiguity in the parsing of magic config keys if the value might look like a &quot;key=value&quot;. If there could be ambiguity then modify the value, eg. by prefixing it with &quot;./&quot;</p>
<p>There is also a special exception for plugins which do not declare a magic config key, but where the first plugin argument does not contain an '=' character: it is assumed to be &quot;script=value&quot;. This is used by scripting language plugins:</p>

<pre> nbdkit perl foo.pl [args...]
</pre>
<p>has the same meaning as:</p>

<pre> nbdkit perl script=foo.pl [args...]
</pre> <h3>@PATH</h3>
<p>If you need to pass a large number of key=value parameters, you can place them in an external file, for example:</p>

<pre> $ cat partitions.txt
 # The list of partitions to load:
 file=partition1.img
 file=partition2.img
 file=partition3.img
 $ nbdkit partitioning @./partitions.txt
</pre>
<p>The pathname after the &quot;@&quot; must contain at least one &quot;/&quot; character (this is to avoid compatibility problems with some existing plugins), so if the file is the current directory as in the example above, use &quot;@./filename&quot;</p>
<p>There must be one parameter per line. Lines beginning with &quot;#&quot; and blank lines are ignored.</p>
<p>This only works for &quot;key=value&quot; plugin &amp; filter parameters (not for the plugin name or <i>--options</i>). You can use multiple @PATH parameters.</p>
<p>You or use @PATH recursively in another @PATH file. The path in that case is taken relative to the containing file.</p> <h3>Shebang scripts</h3>
<p>You can use &quot;#!&quot; to run nbdkit plugins written in most scripting languages. The file should be executable. For example:</p>

<pre> #!/usr/sbin/nbdkit perl
 sub open {
   # etc
 }
</pre>
<p>(see <b>nbdkit-perl-plugin</b>(3) for a full example).</p> <h2>SERVER DEBUG FLAGS</h2>
<p>As well as enabling or disabling debugging in the server using <i>--verbose</i> you can control extra debugging in the server using the <i>-D nbdkit.*</i> flags listed in this section. Note these flags are an internal implementation detail of the server and may be changed or removed at any time in the future.</p>
<dl> 
<dt><b>-D nbdkit.backend.controlpath=0</b></dt> 
 
<dt><b>-D nbdkit.backend.controlpath=1</b></dt> 
 
<dt><b>-D nbdkit.backend.datapath=0</b></dt> 
 
<dt><b>-D nbdkit.backend.datapath=1</b></dt> 
<dd>These flags control the verbosity of nbdkit backend debugging messages (the ones which show every request processed by the server). The default for both settings is 1 (normal debugging) but you can set them to 0 to suppress these messages. <p><i>-D nbdkit.backend.datapath=0</i> is the more useful setting which lets you suppress messages about pread, pwrite, zero, trim, etc. commands. When transferring large amounts of data these messages are numerous and not usually very interesting.</p> <p><i>-D nbdkit.backend.controlpath=0</i> suppresses the non-datapath commands (config, open, close, can_write, etc.)</p> </dd> 
<dt><b>-D nbdkit.environ=1</b></dt> 
<dd>Print nbdkit's environment variables in the debug output at start up. This is insecure because environment variables may contain both sensitive and user-controlled information, so it should not be used routinely. But it is useful for tracking down problems related to environment variables.</dd> 
<dt><b>-D nbdkit.tls.log=</b>N</dt> 
<dd>Enable TLS logging. &quot;N&quot; can be in the range 0 (no logging) to 99. See <b><a href="/docs/linux/man/3-gnutls_global_set_log_level/">gnutls_global_set_log_level</a></b>(3).</dd> 
<dt><b>-D nbdkit.tls.session=1</b></dt> 
<dd>Print additional information about the TLS session, such as the type of authentication and encryption, and client certificate information.</dd>
</dl> <h2>SIGNALS</h2>
<p>nbdkit responds to the following signals:</p>
<dl> 
<dt>&quot;SIGINT&quot;</dt> 
 
<dt>&quot;SIGQUIT&quot;</dt> 
 
<dt>&quot;SIGTERM&quot;</dt> 
<dd>The server exits cleanly.</dd> 
<dt>&quot;SIGPIPE&quot;</dt> 
<dd>This signal is ignored.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;LISTEN_FDNAMES&quot;</dt> 
 
<dt>&quot;LISTEN_FDS&quot;</dt> 
 
<dt>&quot;LISTEN_PID&quot;</dt> 
<dd>If present in the environment when nbdkit starts up, these are used for &quot;SOCKET ACTIVATION&quot; in <b>nbdkit-service</b>(1).</dd> 
<dt>&quot;GLIBC_TUNABLES=glibc.cpu.x86_shstk=off&quot;</dt> 
<dd>Set this environment variable if you see the error below when loading a plugin or filter:  <pre> error: dlopen: &lt;plugin.so&gt;: rebuild shared object with SHSTK support enabled
    </pre> <p>or recompile the plugin/filter with shadow stack support enabled if you can.</p> </dd>
</dl> <h2>SEE ALSO</h2> <h3>Other topics</h3>
<p><b>nbdkit-captive</b>(1) — Run nbdkit under another process and have it reliably cleaned up.</p>
<p><b>nbdkit-client</b>(1) — How to mount NBD filesystems on a client machine.</p>
<p><b>nbdkit-loop</b>(1) — Use nbdkit with the Linux kernel client to create loop devices and loop mounts.</p>
<p><b>nbdkit-probing</b>(1) — How to probe for nbdkit configuration and plugins.</p>
<p><b>nbdkit-protocol</b>(1) — Which parts of the NBD protocol nbdkit supports.</p>
<p><b>nbdkit-security</b>(1) — Lists past security issues in nbdkit.</p>
<p><b>nbdkit-service</b>(1) — Running nbdkit as a service, and systemd socket activation.</p>
<p><b>nbdkit-tls</b>(1) — Authentication and encryption of NBD connections (sometimes incorrectly called &quot;SSL&quot;).</p>
<p><b>nbdkit-tracing</b>(3) — Adding user statically defined tracing (USDT) probes to nbdkit.</p> <h3>Plugins</h3>
<p><b>nbdkit-blkio-plugin</b>(1), <b>nbdkit-cdi-plugin</b>(1), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-eval-plugin</b>(1), <b>nbdkit-example1-plugin</b>(1), <b>nbdkit-example2-plugin</b>(1), <b>nbdkit-example3-plugin</b>(1), <b>nbdkit-example4-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-full-plugin</b>(1), <b>nbdkit-gcs-plugin</b>(1), <b>nbdkit-guestfs-plugin</b>(1), <b>nbdkit-info-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1), <b>nbdkit-libvirt-plugin</b>(1), <b>nbdkit-linuxdisk-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-nbd-plugin</b>(1), <b>nbdkit-nfs-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-ondemand-plugin</b>(1), <b>nbdkit-ones-plugin</b>(1), <b>nbdkit-partitioning-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1), <b>nbdkit-random-plugin</b>(1), <b>nbdkit-S3-plugin</b>(1), <b>nbdkit-sparse-random-plugin</b>(1), <b>nbdkit-split-plugin</b>(1), <b>nbdkit-ssh-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1), <b>nbdkit-torrent-plugin</b>(1), <b>nbdkit-vddk-plugin</b>(1), <b>nbdkit-vram-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1) ; <b>nbdkit-cc-plugin</b>(3), <b>nbdkit-golang-plugin</b>(3), <b>nbdkit-lua-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3), <b>nbdkit-python-plugin</b>(3), <b>nbdkit-rust-plugin</b>(3), <b>nbdkit-sh-plugin</b>(3), <b>nbdkit-tcl-plugin</b>(3) .</p> <h3>Filters</h3>
<p><b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-blocksize-policy-filter</b>(1), <b>nbdkit-bzip2-filter</b>(1), <b>nbdkit-cache-filter</b>(1), <b>nbdkit-checkwrite-filter</b>(1), <b>nbdkit-count-filter</b>(1), <b>nbdkit-cow-filter</b>(1), <b>nbdkit-ddrescue-filter</b>(1), <b>nbdkit-delay-filter</b>(1), <b>nbdkit-error-filter</b>(1), <b>nbdkit-evil-filter</b>(1), <b>nbdkit-exitlast-filter</b>(1), <b>nbdkit-exitwhen-filter</b>(1), <b>nbdkit-exportname-filter</b>(1), <b>nbdkit-ext2-filter</b>(1), <b>nbdkit-extentlist-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-gzip-filter</b>(1), <b>nbdkit-indexed-gzip-filter</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-log-filter</b>(1), <b>nbdkit-luks-filter</b>(1), <b>nbdkit-lzip-filter</b>(1), <b>nbdkit-map-filter</b>(1), <b>nbdkit-multi-conn-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-nofilter-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-nozero-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-openonce-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-pause-filter</b>(1), <b>nbdkit-protect-filter</b>(1), <b>nbdkit-qcow2dec-filter</b>(1), <b>nbdkit-rate-filter</b>(1), <b>nbdkit-readahead-filter</b>(1), <b>nbdkit-readonly-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-retry-request-filter</b>(1), <b>nbdkit-rotational-filter</b>(1), <b>nbdkit-scan-filter</b>(1), <b>nbdkit-spinning-filter</b>(1), <b>nbdkit-stats-filter</b>(1), <b>nbdkit-swab-filter</b>(1), <b>nbdkit-tar-filter</b>(1), <b>nbdkit-time-limit-filter</b>(1), <b>nbdkit-tls-fallback-filter</b>(1), <b>nbdkit-truncate-filter</b>(1), <b>nbdkit-xor-filter</b>(1), <b>nbdkit-xz-filter</b>(1) .</p> <h3>For developers</h3>
<p><b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3).</p> <h3>Writing plugins in other programming languages</h3>
<p><b>nbdkit-cc-plugin</b>(3), <b>nbdkit-golang-plugin</b>(3), <b>nbdkit-lua-plugin</b>(3), <b>nbdkit-ocaml-plugin</b>(3), <b>nbdkit-perl-plugin</b>(3), <b>nbdkit-python-plugin</b>(3), <b>nbdkit-rust-plugin</b>(3), <b>nbdkit-sh-plugin</b>(3), <b>nbdkit-tcl-plugin</b>(3) .</p> <h3>Release notes for previous releases of nbdkit</h3>
<p><b>nbdkit-release-notes-1.48</b>(1), <b>nbdkit-release-notes-1.46</b>(1), <b>nbdkit-release-notes-1.44</b>(1), <b>nbdkit-release-notes-1.42</b>(1), <b>nbdkit-release-notes-1.40</b>(1), <b>nbdkit-release-notes-1.38</b>(1), <b>nbdkit-release-notes-1.36</b>(1), <b>nbdkit-release-notes-1.34</b>(1), <b>nbdkit-release-notes-1.32</b>(1), <b>nbdkit-release-notes-1.30</b>(1), <b>nbdkit-release-notes-1.28</b>(1), <b>nbdkit-release-notes-1.26</b>(1), <b>nbdkit-release-notes-1.24</b>(1), <b>nbdkit-release-notes-1.22</b>(1), <b>nbdkit-release-notes-1.20</b>(1), <b>nbdkit-release-notes-1.18</b>(1), <b>nbdkit-release-notes-1.16</b>(1), <b>nbdkit-release-notes-1.14</b>(1), <b>nbdkit-release-notes-1.12</b>(1), <b>nbdkit-release-notes-1.10</b>(1), <b>nbdkit-release-notes-1.8</b>(1), <b>nbdkit-release-notes-1.6</b>(1), <b>nbdkit-release-notes-1.4</b>(1).</p> <h3>NBD clients</h3>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b>libnbd</b>(3), <b>nbd-client</b>(1), <b>nbdcopy</b>(1), <b>nbdfuse</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1).</p> <h3>nbdkit links</h3>
<p>http://gitlab.com/nbdkit/nbdkit — Source code.</p> <h3>Other NBD servers</h3>
<dl> 
<dt><b>qemu-nbd</b>(1)</dt> 
<dd>The QEMU project ships with an NBD server which can natively open many formats supported by QEMU, especially qcow2.</dd> 
<dt><b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1)</dt> 
<dd>The original Linux NBD server.</dd>
</dl> <h3>Documentation for the NBD protocol</h3>
<p>https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md, https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md, https://nbd.sourceforge.io/.</p> <h3>Similar protocols</h3>
<p>https://en.wikipedia.org/wiki/iSCSI, https://en.wikipedia.org/wiki/ATA_over_Ethernet, https://en.wikipedia.org/wiki/Fibre_Channel_over_Ethernet.</p> <h3>Other manual pages of interest</h3>
<p><b><a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a></b>(3), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>psktool</b>(1), <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5).</p> <h2>AUTHORS</h2>
<ul> <li>Hilko Bengen</li> <li>Daniel P. Berrangé</li> <li>Eric Blake</li> <li>Brian Carnes</li> <li>Shasheen Ediriweera</li> <li>Laszlo Ersek</li> <li>Carl-Daniel Hailfinger</li> <li>Mykola Ivanets</li> <li>Richard W.M. Jones</li> <li>Martin Kletzander</li> <li>Jan Felix Langenbach</li> <li>Yann E. MORIN</li> <li>Nikolaus Rath</li> <li>François Revol</li> <li>Nir Soffer</li> <li>Alan Somers</li> <li>Pino Toscano</li> <li>Ming Xie</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
