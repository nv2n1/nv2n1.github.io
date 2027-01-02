---
title: "tftpd(8)"
name: "tftpd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tftpd/"
description: "tftpd – Trivial File Transfer Protocol server"
---

<p><b>tftpd</b> - Trivial File Transfer Protocol server</p> <h2>SYNOPSIS</h2>
<pre><code>in.tftpd [options...] directory...</code></pre><h2>DESCRIPTION</h2>
<p><b>tftpd</b> is a server for the Trivial File Transfer Protocol. The TFTP protocol is extensively used to support remote booting of diskless devices. The server is normally started by <b>inetd</b>, but can also run standalone.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ipv4</b>, <b>-4</b></dt> 
<dd>Connect with IPv4 only, even if IPv6 support was compiled in.</dd> 
<dt><b>--ipv6</b>, <b>-6</b></dt> 
<dd>Connect with IPv6 only, if compiled in.</dd> 
<dt><b>-l</b>, <b>--listen</b></dt> 
<dd>Run the server in standalone (listen) mode, rather than run from <b>inetd</b>. In listen mode, the <b>--timeout</b> option is ignored, and the <b>--address</b> option can be used to specify a specific local address or port to listen to.</dd> 
<dt><b>--foreground</b>, <b>-L</b></dt> 
<dd>Similar to <b>--listen</b> but do not detach from the foreground process. Implies <b>--listen</b>.</dd> 
<dt><b>--address</b> <i>[address][:port]</i>, <b>-a</b> <i>[address][:port]</i></dt> 
<dd>Specify a specific <i>address</i> and <i>port</i> to listen to when called with the <b>--listen</b> or <b>--foreground</b> option. The default is to listen to the <i>tftp</i> port specified in <i>/etc/services</i> on all local addresses. <p><b>Please note:</b> Numeric IPv6 adresses must be enclosed in square brackets to avoid ambiguity with the optional port information.</p> </dd> 
<dt><b>--create</b>, <b>-c</b></dt> 
<dd>Allow new files to be created. By default, <b>tftpd</b> will only allow upload of files that already exist. Files are created with default permissions allowing anyone to read or write them, unless the <b>--permissive</b> or <b>--umask</b> options are specified.</dd> 
<dt><b>--secure</b>, <b>-s</b></dt> 
<dd>Change root directory on startup using <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2).<b>This</b>means<b>the</b>remote<b>host</b>does<b>not</b> need to pass along the directory as part of the transfer, and may add security. When <b>--secure</b> is specified, exactly one <i>directory</i> should be specified on the command line.</dd>
<dd>Note that when <b>--secure</b> is used, none of the path name checks described under <i>PATH VALIDATION</i> below are performed; any desired checks will have to be implemented using explicit remap rules.</dd></dl>
<dl> 
<dt><b>--user</b> <i>username</i>, <b>-u</b> <i>username</i></dt> 
<dd>Specify the username which <b>tftpd</b> will run as; the default is &quot;nobody&quot;. The user ID, group ID, and (if possible on the platform) the supplementary group IDs will be set to the ones specified in the system permission database for this username.</dd> 
<dt><b>--umask</b> <i>umask</i>, <b>-U</b> <i>umask</i></dt> 
<dd>Sets the <i>umask</i> for newly created files to the specified value. The default is zero (anyone can read or write) if the <b>--permissive</b> option is not specified, or inherited from the invoking process if <b>--permissive</b> is specified.</dd> 
<dt><b>--permissive</b>, <b>-p</b></dt> 
<dd>Perform no additional permissions checks above the normal system-provided access controls for the user specified via the <b>--user</b> option.</dd> 
<dt><b>--pidfile</b> <i>pidfile</i>, <b>-P</b> <i>pidfile</i></dt> 
<dd>When run in standalone mode, write the process ID of the listening server into <i>pidfile</i>. On normal termination (SIGTERM or SIGINT) the pid file is automatically removed.</dd> 
<dt><b>--timeout</b> <i>timeout</i>, <b>-t</b> <i>timeout</i></dt> 
<dd>When run from <b>inetd</b> this specifies how long, in seconds, to wait for a second connection before terminating the server. <b>inetd</b> will then respawn the server when another request comes in. The default is 900 (15 minutes.)</dd> 
<dt><b>--retransmit</b> <i>timeout, </i><b>-T</b> <i>timeout</i></dt> 
<dd>Determine the default timeout, in microseconds, before the first packet is retransmitted. This can be modified by the client if the <b>timeout</b> or <b>utimeout</b> option is negotiated. The default is 1000000 (1 second.)</dd> 
<dt><b>--map-file</b> <i>remap-file</i>, <b>-m</b> <i>remap-file</i></dt> 
<dd>Specify the use of filename remapping. The <i>remap-file</i> is a file containing the remapping rules. See the section on filename remapping below. This option may not be compiled in, see the output of <b>in.tftpd -V</b> to verify whether or not it is available.</dd> 
<dt><b>--map-steps</b> <i>steps</i></dt> 
<dd>Specify the number of remapping rules that may be executed before the filename mapping fails. The default is 4096.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increase the logging verbosity of <b>tftpd</b>. This flag can be specified multiple times for even higher verbosity.</dd> 
<dt><b>--verbosity</b> <i>value</i></dt> 
<dd>Set the verbosity value to <i>value</i>.</dd> 
<dt><b>--refuse</b> <i>tftp-option</i>, <b>-r</b> <i>tftp-option</i></dt> 
<dd>Indicate that a specific RFC 2347 TFTP option should never be accepted.</dd> 
<dt><b>--blocksize</b> <i>max-block-size</i>, <b>-B</b> <i>max-block-size</i></dt> 
<dd>Specifies the maximum permitted block size. The permitted range for this parameter is from 512 to 65464. Some embedded clients request large block sizes and yet do not handle fragmented packets correctly; for these clients, it is recommended to set this value to the smallest MTU on your network minus 32 bytes (20 bytes for IP, 8 for UDP, and 4 for TFTP; less if you use IP options on your network.) For example, on a standard Ethernet (MTU 1500) a value of 1468 is reasonable.</dd> 
<dt><b>--port-range</b> <i>port:port</i>, <b>-R</b> <i>port:port</i></dt> 
<dd>Force the server port number (the Transaction ID) to be in the specified range of port numbers.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print the version number and configuration to standard output, then exit gracefully.</dd>
</dl> <h2>RFC 2347 OPTION NEGOTIATION</h2>
<p>This version of <b>tftpd</b> supports RFC 2347 option negotation. Currently implemented options are:</p>
<dl> 
<dt><b>blksize</b> (RFC 2348)</dt> 
<dd>Set the transfer block size to anything less than or equal to the specified option. This version of <b>tftpd</b> can support any block size up to the theoretical maximum of 65464 bytes.</dd> 
<dt><b>blksize2</b> (nonstandard)</dt> 
<dd>Set the transfer block size to anything less than or equal to the specified option, but restrict the possible responses to powers of 2. The maximum is 32768 bytes (the largest power of 2 less than or equal to 65464.)</dd> 
<dt><b>tsize</b> (RFC 2349)</dt> 
<dd>Report the size of the file that is about to be transferred. This version of <b>tftpd</b> only supports the <b>tsize</b> option for binary (octet) mode transfers.</dd> 
<dt><b>timeout</b> (RFC 2349)</dt> 
<dd>Set the time before the server retransmits a packet, in seconds.</dd> 
<dt><b>utimeout</b> (nonstandard)</dt> 
<dd>Set the time before the server retransmits a packet, in microseconds.</dd> 
<dt><b>rollover</b> (nonstandard)</dt> 
<dd>Set the block number to resume at after a block number rollover. The default and recommended value is zero.</dd>
</dl>
<p>The <b>--refuse</b> option can be used to disable specific options; this may be necessary to work around bugs in specific TFTP client implementations. For example, some TFTP clients have been found to request the <b>blksize</b> option, but crash with an error if they actually get the option accepted by the server.</p> <h2>FILENAME REMAPPING</h2>
<p>The <b>--map-file</b> option specifies a file which contains filename remapping rules. Each non-comment line (comments begin with hash marks, <b>#</b>) contains either a label, preceeded by a colon:</p>
<dl> 
 
<dd><b>:</b><i>label</i></dd>
</dl>
<p>or an <i>operation</i>, specified below, followed by a <i>regex</i> (an extended regular expression in the style of and optionally a <i>replacement pattern</i>. The operation indicated by <i>operation</i> is performed if the <i>regex</i> matches all or part of the filename. Rules are processed from the top down, and by default, all rules are processed even if there is a match.</p>
<p>Sometimes it is useful to have a rule that <i>always</i> matches, in that case, the regular expression:</p>
<dl> 
 
<dd><b>^</b></dd>
</dl>
<p>(a single caret symbol) can be used.</p>
<p>The <i>operation</i> can be any valid combination of the following characters:</p>
<dl> 
<dt><b>r</b></dt> 
<dd>Replace the substring matched by <i>regex</i> by the <i>replacement pattern</i>. The replacement pattern may contain escape sequences; see below. <br/> <b>r</b> cannot be used with <b>~</b>, <b>a</b>, or <b>j</b>.</dd> 
<dt><b>g</b></dt> 
<dd>Repeat the replacement until it no longer matches, searching the whole string, including replacements, from the beginning each time. <br/> <b>g</b> is always used with <b>r</b>.</dd> 
<dt><b>gg</b></dt> 
<dd>Repeat the replacement until it no longer matches, but only on the portion of the string that has not yet been matched, similar to how the <b>s</b> command with the <b>g</b> option works in <br/> <b>gg</b> is always used with <b>r</b>.</dd> 
<dt><b>i</b></dt> 
<dd>Match the <i>regex</i> case-insensitively. By default it is case sensitive.</dd> 
<dt><b>e</b></dt> 
<dd>If this rule matches, end rule processing after executing the rule. <br/> <b>e</b> cannot be used with <b>a</b>, <b>E</b>, <b>j</b>, or <b>s</b>.</dd> 
<dt><b>E</b></dt> 
<dd>If this rule matches, <i>and the result matches a filename that can be transferred</i>, end rule processing after executing the rule. If this is used with <b>r</b>, then if the substitution does <i>not</i> result in a valid filename, the substitution is undone. <br/> <b>E</b> cannot be used with <b>a</b>, <b>e</b>, <b>j</b>, or <b>s</b>.</dd> 
<dt><b>s</b></dt> 
<dd>If this rule matches, start rule processing over from the very first rule after executing this rule. <br/> <b>s</b> cannot be used with <b>a</b>, <b>e</b>, <b>E</b>, or <b>j</b>.</dd> 
<dt><b>a</b></dt> 
<dd>If this rule matches, refuse the request and send an access denied error to the client. <br/> <b>a</b> cannot be used with <b>e</b>, <b>E</b>, <b>j</b>, <b>r</b>, or <b>s</b>.</dd> 
<dt><b>j</b></dt> 
<dd>If this rule matches, jump to the label specified by <i>replacement pattern</i>.</dd> 
<dt><b>G</b></dt> 
<dd>This rule applies to GET (RRQ) requests only.</dd> 
<dt><b>P</b></dt> 
<dd>This rule applies to PUT (WRQ) requests only.</dd> 
<dt><b>4</b></dt> 
<dd>This rule applies to IPv4 sessions only.</dd> 
<dt><b>6</b></dt> 
<dd>This rule applies to IPv6 sessions only.</dd> 
<dt><b>~</b></dt> 
<dd>Inverse the sense of this rule, i.e. execute the <i>operation</i> only if the <i>regex</i> <i>doesn't</i> match. <br/> <b>~</b> cannot be used with <b>r</b>.</dd>
</dl>
<p>The following escape sequences are recognized as part of a <i>replacement pattern</i>:</p>
<dl> 
<dt><b>\0</b></dt> 
<dd>The entire string matched by the <i>regex</i>.</dd> 
<dt><b>\1</b> to <b>\9</b></dt> 
<dd>The strings matched by each of the first nine parenthesized subexpressions, \( ... \), of the <i>regex</i> pattern.</dd> 
<dt><b>\i</b></dt> 
<dd>The IP address of the requesting host, in dotted-quad notation for IPv4 (e.g. 192.0.2.169) or conventional colon form for IPv6 (e.g. 2001:db8::1).</dd> 
<dt><b>\x</b></dt> 
<dd>The IP address of the requesting host, in expanded hexadecimal notation (e.g. C00002A9 for IPv4, or 20010DB8000000000000000000000001 for IPv6).</dd> 
<dt><b>\\</b></dt> 
<dd>Literal backslash.</dd> 
<dt><b>\</b><i>whitespace</i></dt> 
<dd>Literal whitespace.</dd> 
<dt><b>\#</b></dt> 
<dd>Literal hash mark.</dd> 
<dt><b>\U</b></dt> 
<dd>Turns all subsequent letters to upper case.</dd> 
<dt><b>\L</b></dt> 
<dd>Turns all subsequent letters to lower case.</dd> 
<dt><b>\E</b></dt> 
<dd>Cancels the effect of <b>\U</b> or <b>\L</b>.</dd>
</dl>
<p>If the mapping file is changed, you need to send <b>SIGHUP</b> to any outstanding <b>tftpd</b> process.</p> <h2>SECURITY</h2>
<p>The use of TFTP services does not require an account or password on the server system. Due to the lack of authentication information, <b>tftpd</b> will allow only publicly readable files (o+r) to be accessed, unless the <b>--permissive</b> option is specified. Files may be written only if they already exist and are publicly writable, unless the <b>--create</b> option is specified. Note that this extends the concept of ``public'' to include all users on all hosts that can be reached through the network; this may not be appropriate on all systems, and its implications should be considered before enabling TFTP service. Typically, some kind of firewall or packet-filter solution should be employed. If appropriately compiled (see the output of <b>in.tftpd --version</b>) <b>tftpd</b> will query the <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) database for access control information. This may be slow; sites requiring maximum performance may want to compile without this option and rely on firewalling or kernel-based packet filters instead.</p>
<p>The server should be set to run as the user with the lowest possible privilege; please see the <b>--user</b> flag. It is probably a good idea to set up a specific user account for <b>tftpd</b>, rather than letting it run as &quot;nobody&quot;, to guard against privilege leaks between applications.</p>
<p>Access to files is restricted by the list of directories passed to <b>tftpd</b> on the command line. Alternatively, the <b>--secure</b> flag is used to set up a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) environment for the server to run in once a connection has been set up.</p>
<p>The filename mapping facility (<b>--map-file</b> flag) support can be used to provide fine-grained control of permissions as well handle nonstandard path names requested by clients, such as Windows clients expecting to be able to use <b>\</b> as path separators.</p> <h2>PATH VALIDATION</h2>
<p>If the <b>--secure</b> flag is <i>not</i> given on the command line, <b>tftpd</b> will perform the following validation and canonicalization of the final path name, before verifying that the path falls inside one of the directories specified on the command line (similarly canonicalized):</p>
<dl> 
<dt>1.</dt> 
<dd>The path name must begin with “<b>/</b>”.</dd> 
<dt>2.</dt> 
<dd>The path must not contain “<b>.</b>” or “<b>..</b>” components.</dd> 
<dt>3.</dt> 
<dd>The path name must not contain ASCII control characters (0-31).</dd> 
<dt>4.</dt> 
<dd>Consecutive and terminal slashes are removed.</dd> 
<dt>5.</dt> 
<dd>On Windows platforms, the characters <b>&lt; &gt; : &quot; \ | ? *</b> that are invalid in filenames are prohibited. Only forward slashes (“<b>/</b>”) are permitted as a path separator. A path name component cannot end in a “<b>.</b>” or space character, and each path name component is checked against the list of hard-coded Windows reserved filenames.</dd>
</dl>
<p>Validation and canonicalization are performed <i>after</i> filename remapping, if remapping is used.</p>
<p>When <b>--secure</b> is used, no path validation is performed by <b>tftpd</b> itself.</p> <h2>CONFORMING TO</h2>
<p>RFC 1123, <i>Requirements for Internet Hosts - Application and Support</i>. <br/> RFC 1350, <i>The TFTP Protocol (revision 2)</i>. <br/> RFC 2347, <i>TFTP Option Extension</i>. <br/> RFC 2348, <i>TFTP Blocksize Option</i>. <br/> RFC 2349, <i>TFTP Timeout Interval and Transfer Size Options</i>.</p> <h2>AUTHOR</h2>
<p>This version of <b>tftpd</b> is maintained by H. Peter Anvin &lt;hpa@zytor.com&gt;. It was derived from, but has substantially diverged from, an OpenBSD source base, with added patches by Markus Gutschke and Gero Kulhman.</p>
