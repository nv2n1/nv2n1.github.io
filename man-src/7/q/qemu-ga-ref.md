---
title: "qemu-ga-ref(7)"
name: "qemu-ga-ref"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qemu-ga-ref/"
description: "qemu-ga-ref – QEMU Guest Agent Protocol Reference"
---

<p>qemu-ga-ref – QEMU Guest Agent Protocol Reference</p>
<p>This manual describes the commands supported by the QEMU Guest Agent Protocol.</p>
<p>For locating a particular item, please see the QGA Index.</p>
<p>The following notation is used in examples:</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; ... text sent by client (commands) ...
&lt;- ... text sent by server (command responses and events) ...
</pre>
<p>Example text is formatted for readability. However, in real protocol usage, its commonly emitted as a single line.</p>
<p>Please refer to the QEMU Machine Protocol Specification for the general format of commands, responses, and events.</p> <dl> 
<dt><b>Command guest-sync-delimited (Since: 1.1)</b></dt> 
<dd>Echo back a unique integer value, and prepend to response a leading sentinel byte (0xFF) the client can check scan for. <p>This is used by clients talking to the guest agent over the wire to ensure the stream is in sync and doesn't contain stale data from previous client. It must be issued upon initial connection, and after any client-side timeouts (including timeouts on receiving a response to this command).</p> <p>After issuing this request, all guest agent responses should be ignored until the response containing the unique integer value the client passed in is returned. Receival of the 0xFF sentinel byte must be handled as an indication that the client's lexer/tokenizer/parser state should be flushed/reset in preparation for reliably receiving the subsequent response. As an optimization, clients may opt to ignore all data until a sentinel value is receiving to avoid unnecessary processing of stale data.</p> <p>Similarly, clients should also precede this <i>request</i> with a 0xFF byte to make sure the guest agent flushes any partially read JSON data from a previous client connection.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>int</b>) -- randomly generated 64-bit integer</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- The unique integer id passed in by the client</dd>
</dl>
<dl> 
<dt><b>Command guest-sync (Since: 0.15.0)</b></dt> 
<dd>Echo back a unique integer value <p>This is used by clients talking to the guest agent over the wire to ensure the stream is in sync and doesn't contain stale data from previous client. All guest agent responses should be ignored until the provided unique integer value is returned, and it is up to the client to handle stale whole or partially-delivered JSON text in such a way that this response can be obtained.</p> <p>In cases where a partial stale response was previously received by the client, this cannot always be done reliably. One particular scenario being if qemu-ga responses are fed character-by-character into a JSON parser. In these situations, using <b>guest-sync-delimited</b> may be optimal.</p> <p>For clients that fetch responses line by line and convert them to JSON objects, <b>guest-sync</b> should be sufficient, but note that in cases where the channel is dirty some attempts at parsing the response may result in a parser error.</p> <p>Such clients should also precede this command with a 0xFF byte to make sure the guest agent flushes any partially read JSON data from a previous session.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>int</b>) -- randomly generated 64-bit integer</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- The unique integer id passed in by the client</dd>
</dl>
<dl> 
<dt><b>Command guest-ping (Since: 0.15.0)</b></dt> 
<dd>Ping the guest agent, a non-error return implies success</dd>
</dl><dl> 
<dt><b>Command guest-get-time (Since: 1.5)</b></dt> 
<dd>Get the information about guest's System Time relative to the Epoch of 1970-01-01 in UTC.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- Time in nanoseconds.</dd>
</dl>
<dl> 
<dt><b>Command guest-set-time (Since: 1.5)</b></dt> 
<dd>Set guest time. <p>When a guest is paused or migrated to a file then loaded from that file, the guest OS has no idea that there was a big gap in the time. Depending on how long the gap was, NTP might not be able to resynchronize the guest.</p> <p>This command tries to set guest's System Time to the given value, then sets the Hardware Clock (RTC) to the current System Time. This will make it easier for a guest to resynchronize without waiting for NTP. If no <b>time</b> is specified, then the time to set is read from RTC. However, this may not be supported on all platforms (i.e. Windows). If that's the case users are advised to always pass a value.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>time</b> (<b>int</b>, <i>optional</i>) -- time of nanoseconds, relative to the Epoch of 1970-01-01 in UTC.</dd>
</dl>
<dl> 
<dt><b>Object GuestAgentCommandInfo (Since: 1.1.0)</b></dt> 
<dd>Information about guest agent commands.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- name of the command</li> <li><b>enabled</b> (<b>boolean</b>) -- whether command is currently enabled by guest admin</li> <li><b>success-response</b> (<b>boolean</b>) -- whether command returns a response on success (since 1.7)</li>
</ul>
<dl> 
<dt><b>Object GuestAgentInfo (Since: 0.15.0)</b></dt> 
<dd>Information about guest agent.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>version</b> (<b>string</b>) -- guest agent version</li> <li><b>supported_commands</b> (<b>[</b><b>GuestAgentCommandInfo</b><b>]</b>) -- Information about guest agent commands</li>
</ul>
<dl> 
<dt><b>Command guest-info (Since: 0.15.0)</b></dt> 
<dd>Get some information about the guest agent.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestAgentInfo</b></dd>
</dl>
<dl> 
<dt><b>Command guest-shutdown (Since: 0.15.0)</b></dt> 
<dd>Initiate guest-activated shutdown. Note: this is an asynchronous shutdown request, with no guarantee of successful shutdown.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>mode</b> (<b>string</b>, <i>optional</i>) -- &quot;halt&quot;, &quot;powerdown&quot; (default), or &quot;reboot&quot;</dd>
</dl>
<p>This command does NOT return a response on success. Success condition is indicated by the VM exiting with a zero exit status or, when running with --no-shutdown, by issuing the <b>query-status</b> QMP command to confirm the VM status is &quot;shutdown&quot;.</p><dl> 
<dt><b>Command guest-file-open (Since: 0.15.0)</b></dt> 
<dd>Open a file in the guest and retrieve a file handle for it</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- Full path to the file in the guest to open.</li> <li><b>mode</b> (<b>string</b>, <i>optional</i>) -- open mode, as per fopen(), &quot;r&quot; is the default.</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- Guest file handle</dd>
</dl>
<dl> 
<dt><b>Command guest-file-close (Since: 0.15.0)</b></dt> 
<dd>Close an open file in the guest</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>handle</b> (<b>int</b>) -- filehandle returned by <b>guest-file-open</b></dd>
</dl>
<dl> 
<dt><b>Object GuestFileRead (Since: 0.15.0)</b></dt> 
<dd>Result of guest agent file-read operation</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>count</b> (<b>int</b>) -- number of bytes read (note: count is <i>before</i> base64-encoding is applied)</li> <li><b>buf-b64</b> (<b>string</b>) -- base64-encoded bytes read</li> <li><b>eof</b> (<b>boolean</b>) -- whether EOF was encountered during read operation.</li>
</ul>
<dl> 
<dt><b>Command guest-file-read (Since: 0.15.0)</b></dt> 
<dd>Read from an open file in the guest. Data will be base64-encoded. As this command is just for limited, ad-hoc debugging, such as log file access, the number of bytes to read is limited to 48 MB.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>handle</b> (<b>int</b>) -- filehandle returned by <b>guest-file-open</b></li> <li><b>count</b> (<b>int</b>, <i>optional</i>) -- maximum number of bytes to read (default is 4KB, maximum is 48MB)</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestFileRead</b></dd>
</dl>
<dl> 
<dt><b>Object GuestFileWrite (Since: 0.15.0)</b></dt> 
<dd>Result of guest agent file-write operation</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>count</b> (<b>int</b>) -- number of bytes written (note: count is actual bytes written, after base64-decoding of provided buffer)</li> <li><b>eof</b> (<b>boolean</b>) -- whether EOF was encountered during write operation.</li>
</ul>
<dl> 
<dt><b>Command guest-file-write (Since: 0.15.0)</b></dt> 
<dd>Write to an open file in the guest.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>handle</b> (<b>int</b>) -- filehandle returned by <b>guest-file-open</b></li> <li><b>buf-b64</b> (<b>string</b>) -- base64-encoded string representing data to be written</li> <li><b>count</b> (<b>int</b>, <i>optional</i>) -- bytes to write (actual bytes, after base64-decode), default is all content in buf-b64 buffer after base64 decoding</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestFileWrite</b></dd>
</dl>
<dl> 
<dt><b>Object GuestFileSeek (Since: 0.15.0)</b></dt> 
<dd>Result of guest agent file-seek operation</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>position</b> (<b>int</b>) -- current file position</li> <li><b>eof</b> (<b>boolean</b>) -- whether EOF was encountered during file seek</li>
</ul>
<dl> 
<dt><b>Enum QGASeek (Since: 2.6)</b></dt> 
<dd>Symbolic names for use in <b>guest-file-seek</b></dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>set</b> -- Set to the specified offset (same effect as 'whence':0)</li> <li><b>cur</b> -- Add offset to the current location (same effect as 'whence':1)</li> <li><b>end</b> -- Add offset to the end of the file (same effect as 'whence':2)</li>
</ul>
<dl> 
<dt><b>Alternate GuestFileWhence (Since: 2.6)</b></dt> 
<dd>Controls the meaning of offset to <b>guest-file-seek</b>.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>value</b> (<b>int</b>) -- Integral value (0 for set, 1 for cur, 2 for end), available for historical reasons, and might differ from the host's or guest's SEEK_* values (since: 0.15)</li> <li><b>name</b> (<b>QGASeek</b>) -- Symbolic name, and preferred interface</li>
</ul>
<dl> 
<dt><b>Command guest-file-seek (Since: 0.15.0)</b></dt> 
<dd>Seek to a position in the file, as with fseek(), and return the current file position afterward. Also encapsulates ftell()'s functionality, with offset=0 and whence=1.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>handle</b> (<b>int</b>) -- filehandle returned by <b>guest-file-open</b></li> <li><b>offset</b> (<b>int</b>) -- bytes to skip over in the file stream</li> <li><b>whence</b> (<b>GuestFileWhence</b>) -- Symbolic or numeric code for interpreting offset</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestFileSeek</b></dd>
</dl>
<dl> 
<dt><b>Command guest-file-flush (Since: 0.15.0)</b></dt> 
<dd>Write file changes buffered in userspace to disk/kernel buffers</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>handle</b> (<b>int</b>) -- filehandle returned by <b>guest-file-open</b></dd>
</dl>
<dl> 
<dt><b>Enum GuestFsfreezeStatus (Since: 0.15.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSFREEZE</b> <p>An enumeration of filesystem freeze states</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>thawed</b> -- filesystems thawed/unfrozen</li> <li><b>frozen</b> -- all non-network guest filesystems frozen</li>
</ul>
<dl> 
<dt><b>Command guest-fsfreeze-status (Since: 0.15.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSFREEZE</b> <p>Get guest fsfreeze state.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This may fail to properly report the current state as a result of some other guest processes having issued an fs freeze/thaw.</p>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestFsfreezeStatus</b></dd>
</dl>
<dl> 
<dt><b>Command guest-fsfreeze-freeze (Since: 0.15.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSFREEZE</b> <p>Sync and freeze all freezable, local guest filesystems. If this command succeeded, you may call <b>guest-fsfreeze-thaw</b> later to unfreeze.</p> <p>On error, all filesystems will be thawed. If no filesystems are frozen as a result of this call, then <b>guest-fsfreeze-status</b> will remain &quot;thawed&quot; and calling <b>guest-fsfreeze-thaw</b> is not necessary.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- Number of file systems currently frozen.</dd>
</dl>
<p><b>Note:</b></p> <p>On Windows, the command is implemented with the help of a Volume Shadow-copy Service DLL helper. The frozen state is limited for up to 10 seconds by VSS.</p><dl> 
<dt><b>Command guest-fsfreeze-freeze-list (Since: 2.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSFREEZE</b> <p>Sync and freeze specified guest filesystems. See also <b>guest-fsfreeze-freeze</b>.</p> <p>On error, all filesystems will be thawed.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>mountpoints</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- an array of mountpoints of filesystems to be frozen. If omitted, every mounted filesystem is frozen. Invalid mount points are ignored.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- Number of file systems currently frozen.</dd>
</dl>
<dl> 
<dt><b>Command guest-fsfreeze-thaw (Since: 0.15.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSFREEZE</b> <p>Unfreeze all frozen guest filesystems</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- Number of file systems thawed by this call</dd>
</dl>
<p><b>Note:</b></p> <p>If the return value does not match the previous call to <b>guest-fsfreeze-freeze</b>, this likely means some freezable filesystems were unfrozen before this call, and that the filesystem state may have changed before issuing this command.</p><dl> 
<dt><b>Object GuestFilesystemTrimResult (Since: 2.4)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSTRIM</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- path that was trimmed</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- an error message when trim failed</li> <li><b>trimmed</b> (<b>int</b>, <i>optional</i>) -- bytes trimmed for this path</li> <li><b>minimum</b> (<b>int</b>, <i>optional</i>) -- reported effective minimum for this path</li>
</ul>
<dl> 
<dt><b>Object GuestFilesystemTrimResponse (Since: 2.4)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSTRIM</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>paths</b> (<b>[</b><b>GuestFilesystemTrimResult</b><b>]</b>) -- list of <b>GuestFilesystemTrimResult</b> per path that was trimmed</dd>
</dl>
<dl> 
<dt><b>Command guest-fstrim (Since: 1.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_FSTRIM</b> <p>Discard (or &quot;trim&quot;) blocks which are not in use by the filesystem.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>minimum</b> (<b>int</b>, <i>optional</i>) -- Minimum contiguous free range to discard, in bytes. Free ranges smaller than this may be ignored (this is a hint and the guest may not respect it). By increasing this value, the fstrim operation will complete more quickly for filesystems with badly fragmented free space, although not all blocks will be discarded. The default value is zero, meaning &quot;discard every free block&quot;.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestFilesystemTrimResponse</b> -- status of all trimmed paths. (since 2.4)</dd>
</dl>
<dl> 
<dt><b>Command guest-suspend-disk (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b> <p>Suspend guest to disk.</p> <p>This command attempts to suspend the guest using three strategies, in this order:</p> </dd>
</dl> <ul> <li>systemd hibernate</li> <li>pm-utils (via pm-hibernate)</li> <li>manual write into sysfs</li>
</ul>
<p>This command does NOT return a response on success. There is a high chance the command succeeded if the VM exits with a zero exit status or, when running with --no-shutdown, by issuing the <b>query-status</b> QMP command to to confirm the VM status is &quot;shutdown&quot;. However, the VM could also exit (or set its status to &quot;shutdown&quot;) due to other reasons.</p> <dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If suspend to disk is not supported, Unsupported</dd>
</dl>

<p><b>Note:</b></p> <p>It's strongly recommended to issue the <b>guest-sync</b> command before sending commands when the guest resumes.</p><dl> 
<dt><b>Command guest-suspend-ram (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b> <p>Suspend guest to ram.</p> <p>This command attempts to suspend the guest using three strategies, in this order:</p> </dd>
</dl> <ul> <li>systemd hibernate</li> <li>pm-utils (via pm-hibernate)</li> <li>manual write into sysfs</li>
</ul>
<p>IMPORTANT: <b>guest-suspend-ram</b> requires working wakeup support in QEMU. You should check QMP command <b>query-current-machine</b> returns wakeup-suspend-support: true before issuing this command. Failure in doing so can result in a suspended guest that QEMU will not be able to awaken, forcing the user to power cycle the guest to bring it back.</p>
<p>This command does NOT return a response on success. There are two options to check for success:</p> <dl> 
<dt>1.</dt> 
<dd>Wait for the <b>SUSPEND</b> QMP event from QEMU</dd> 
<dt>2.</dt> 
<dd>Issue the <b>query-status</b> QMP command to confirm the VM status is &quot;suspended&quot;</dd>
</dl>

<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If suspend to ram is not supported, Unsupported</dd>
</dl>

<p><b>Note:</b></p> <p>It's strongly recommended to issue the <b>guest-sync</b> command before sending commands when the guest resumes.</p><dl> 
<dt><b>Command guest-suspend-hybrid (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Save guest state to disk and suspend to ram.</p> <p>This command attempts to suspend the guest by executing, in this order:</p> </dd>
</dl> <ul> <li>systemd hybrid-sleep</li> <li>pm-utils (via pm-suspend-hybrid)</li>
</ul>
<p>IMPORTANT: <b>guest-suspend-hybrid</b> requires working wakeup support in QEMU. You should check QMP command <b>query-current-machine</b> returns wakeup-suspend-support: true before issuing this command. Failure in doing so can result in a suspended guest that QEMU will not be able to awaken, forcing the user to power cycle the guest to bring it back.</p>
<p>This command does NOT return a response on success. There are two options to check for success:</p> <dl> 
<dt>1.</dt> 
<dd>Wait for the <b>SUSPEND</b> QMP event from QEMU</dd> 
<dt>2.</dt> 
<dd>Issue the <b>query-status</b> QMP command to confirm the VM status is &quot;suspended&quot;</dd>
</dl>

<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If hybrid suspend is not supported, Unsupported</dd>
</dl>

<p><b>Note:</b></p> <p>It's strongly recommended to issue the <b>guest-sync</b> command before sending commands when the guest resumes.</p><dl> 
<dt><b>Enum GuestIpAddressType (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_GETIFADDRS</b> <p>An enumeration of supported IP address types</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ipv4</b> -- IP version 4</li> <li><b>ipv6</b> -- IP version 6</li>
</ul>
<dl> 
<dt><b>Object GuestIpAddress (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_GETIFADDRS</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>ip-address</b> (<b>string</b>) -- IP address</li> <li><b>ip-address-type</b> (<b>GuestIpAddressType</b>) -- Type of <b>ip-address</b> (e.g. ipv4, ipv6)</li> <li><b>prefix</b> (<b>int</b>) -- Network prefix length of <b>ip-address</b></li>
</ul>
<dl> 
<dt><b>Object GuestNetworkInterfaceStat (Since: 2.11)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_GETIFADDRS</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>rx-bytes</b> (<b>int</b>) -- total bytes received</li> <li><b>rx-packets</b> (<b>int</b>) -- total packets received</li> <li><b>rx-errs</b> (<b>int</b>) -- bad packets received</li> <li><b>rx-dropped</b> (<b>int</b>) -- receiver dropped packets</li> <li><b>tx-bytes</b> (<b>int</b>) -- total bytes transmitted</li> <li><b>tx-packets</b> (<b>int</b>) -- total packets transmitted</li> <li><b>tx-errs</b> (<b>int</b>) -- packet transmit problems</li> <li><b>tx-dropped</b> (<b>int</b>) -- dropped packets transmitted</li>
</ul>
<dl> 
<dt><b>Object GuestNetworkInterface (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_GETIFADDRS</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- The name of interface for which info are being delivered</li> <li><b>hardware-address</b> (<b>string</b>, <i>optional</i>) -- Hardware address of <b>name</b></li> <li><b>ip-addresses</b> (<b>[</b><b>GuestIpAddress</b><b>]</b>, <i>optional</i>) -- List of addresses assigned to <b>name</b></li> <li><b>statistics</b> (<b>GuestNetworkInterfaceStat</b>, <i>optional</i>) -- various statistic counters related to <b>name</b> (since 2.11)</li>
</ul>
<dl> 
<dt><b>Command guest-network-get-interfaces (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_GETIFADDRS</b> <p>Get list of guest IP addresses, MAC addresses and netmasks.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestNetworkInterface</b><b>]</b></dd>
</dl>
<dl> 
<dt><b>Object GuestLogicalProcessor (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>logical-id</b> (<b>int</b>) -- Arbitrary guest-specific unique identifier of the VCPU.</li> <li><b>online</b> (<b>boolean</b>) -- Whether the VCPU is enabled.</li> <li><b>can-offline</b> (<b>boolean</b>, <i>optional</i>) -- Whether offlining the VCPU is possible. This member is always filled in by the guest agent when the structure is returned, and always ignored on input (hence it can be omitted then).</li>
</ul>
<dl> 
<dt><b>Command guest-get-vcpus (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b> <p>Retrieve the list of the guest's logical processors.</p> <p>This is a read-only operation.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestLogicalProcessor</b><b>]</b> -- The list of all VCPUs the guest knows about. Each VCPU is put on the list exactly once, but their order is unspecified.</dd>
</dl>
<dl> 
<dt><b>Command guest-set-vcpus (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Attempt to reconfigure (currently: enable/disable) logical processors inside the guest.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>vcpus</b> (<b>[</b><b>GuestLogicalProcessor</b><b>]</b>) -- The logical processors to be reconfigured. This list is processed node by node in order. In each node <b>logical-id</b> is used to look up the guest VCPU, for which <b>online</b> specifies the requested state. The set of distinct <b>logical-id</b>'s is only required to be a subset of the guest-supported identifiers. There's no restriction on list length or on repeating the same <b>logical-id</b> (with possibly different <b>online</b> field). Preferably the input list should describe a modified subset of <b>guest-get-vcpus</b>' return value.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>int</b> -- <p>The length of the initial sublist that has been successfully processed. The guest agent maximizes this value. Possible cases:</p> </dd>
</dl> <ul> <li>0: if the <b>vcpus</b> list was empty on input. Guest state has not been changed. Otherwise,</li> <li>&lt; length(<b>vcpus</b>): more than zero initial nodes have been processed, but not the entire <b>vcpus</b> list. Guest state has changed accordingly. To retrieve the error (assuming it persists), repeat the call with the successfully processed initial sublist removed. Otherwise,</li> <li>length(<b>vcpus</b>): call successful.</li>
</ul>

<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If the reconfiguration of the first node in <b>vcpus</b> failed. Guest state has not been changed.</dd>
</dl>

<dl> 
<dt><b>Enum GuestDiskBusType (Since: 2.2; 'Unknown' and all entries below since 2.4)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b> <p>An enumeration of bus type of disks</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ide</b> -- IDE disks</li> <li><b>fdc</b> -- floppy disks</li> <li><b>scsi</b> -- SCSI disks</li> <li><b>virtio</b> -- virtio disks</li> <li><b>xen</b> -- Xen disks</li> <li><b>usb</b> -- USB disks</li> <li><b>uml</b> -- UML disks</li> <li><b>sata</b> -- SATA disks</li> <li><b>sd</b> -- SD cards</li> <li><b>unknown</b> -- Unknown bus type</li> <li><b>ieee1394</b> -- Win IEEE 1394 bus type</li> <li><b>ssa</b> -- Win SSA bus type</li> <li><b>fibre</b> -- Win fiber channel bus type</li> <li><b>raid</b> -- Win RAID bus type</li> <li><b>iscsi</b> -- Win iScsi bus type</li> <li><b>sas</b> -- Win serial-attaches SCSI bus type</li> <li><b>mmc</b> -- Win multimedia card (MMC) bus type</li> <li><b>virtual</b> -- Win virtual bus type</li> <li><b>file-backed-virtual</b> -- Win file-backed bus type</li> <li><b>nvme</b> -- NVMe disks (since 7.1)</li>
</ul>
<dl> 
<dt><b>Object GuestPCIAddress (Since: 2.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>domain</b> (<b>int</b>) -- domain id</li> <li><b>bus</b> (<b>int</b>) -- bus id</li> <li><b>slot</b> (<b>int</b>) -- slot id</li> <li><b>function</b> (<b>int</b>) -- function id</li>
</ul>
<dl> 
<dt><b>Object GuestCCWAddress (Since: 6.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cssid</b> (<b>int</b>) -- channel subsystem image id</li> <li><b>ssid</b> (<b>int</b>) -- subchannel set id</li> <li><b>subchno</b> (<b>int</b>) -- subchannel number</li> <li><b>devno</b> (<b>int</b>) -- device number</li>
</ul>
<dl> 
<dt><b>Object GuestDiskAddress (Since: 2.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pci-controller</b> (<b>GuestPCIAddress</b>) -- controller's PCI address (fields are set to -1 if invalid)</li> <li><b>bus-type</b> (<b>GuestDiskBusType</b>) -- bus type</li> <li><b>bus</b> (<b>int</b>) -- bus id</li> <li><b>target</b> (<b>int</b>) -- target id</li> <li><b>unit</b> (<b>int</b>) -- unit id</li> <li><b>serial</b> (<b>string</b>, <i>optional</i>) -- serial number (since: 3.1)</li> <li><b>dev</b> (<b>string</b>, <i>optional</i>) -- device node (POSIX) or device UNC (Windows) (since: 3.1)</li> <li><b>ccw-address</b> (<b>GuestCCWAddress</b>, <i>optional</i>) -- CCW address on s390x (since: 6.0)</li>
</ul>
<dl> 
<dt><b>Object GuestNVMeSmart (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LIBUDEV</b> <p>NVMe smart information, based on NVMe specification, section &lt;SMART / Health Information (Log Identifier 02h)&gt;</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>critical-warning</b> (<b>int</b>) -- Not documented</li> <li><b>temperature</b> (<b>int</b>) -- Not documented</li> <li><b>available-spare</b> (<b>int</b>) -- Not documented</li> <li><b>available-spare-threshold</b> (<b>int</b>) -- Not documented</li> <li><b>percentage-used</b> (<b>int</b>) -- Not documented</li> <li><b>data-units-read-lo</b> (<b>int</b>) -- Not documented</li> <li><b>data-units-read-hi</b> (<b>int</b>) -- Not documented</li> <li><b>data-units-written-lo</b> (<b>int</b>) -- Not documented</li> <li><b>data-units-written-hi</b> (<b>int</b>) -- Not documented</li> <li><b>host-read-commands-lo</b> (<b>int</b>) -- Not documented</li> <li><b>host-read-commands-hi</b> (<b>int</b>) -- Not documented</li> <li><b>host-write-commands-lo</b> (<b>int</b>) -- Not documented</li> <li><b>host-write-commands-hi</b> (<b>int</b>) -- Not documented</li> <li><b>controller-busy-time-lo</b> (<b>int</b>) -- Not documented</li> <li><b>controller-busy-time-hi</b> (<b>int</b>) -- Not documented</li> <li><b>power-cycles-lo</b> (<b>int</b>) -- Not documented</li> <li><b>power-cycles-hi</b> (<b>int</b>) -- Not documented</li> <li><b>power-on-hours-lo</b> (<b>int</b>) -- Not documented</li> <li><b>power-on-hours-hi</b> (<b>int</b>) -- Not documented</li> <li><b>unsafe-shutdowns-lo</b> (<b>int</b>) -- Not documented</li> <li><b>unsafe-shutdowns-hi</b> (<b>int</b>) -- Not documented</li> <li><b>media-errors-lo</b> (<b>int</b>) -- Not documented</li> <li><b>media-errors-hi</b> (<b>int</b>) -- Not documented</li> <li><b>number-of-error-log-entries-lo</b> (<b>int</b>) -- Not documented</li> <li><b>number-of-error-log-entries-hi</b> (<b>int</b>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Object GuestDiskSmart (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LIBUDEV</b> <p>Disk type related smart information.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>GuestDiskBusType</b>) -- disk bus type</li> <li>When <b>type</b> is <b>nvme</b>: The members of <b>GuestNVMeSmart</b>.</li>
</ul>
<dl> 
<dt><b>Object GuestDiskInfo (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LIBUDEV</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- device node (Linux) or device UNC (Windows)</li> <li><b>partition</b> (<b>boolean</b>) -- whether this is a partition or disk</li> <li><b>dependencies</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- list of device dependencies; e.g. for LVs of the LVM this will hold the list of PVs, for LUKS encrypted volume this will contain the disk where the volume is placed. (Linux)</li> <li><b>address</b> (<b>GuestDiskAddress</b>, <i>optional</i>) -- disk address information (only for non-virtual devices)</li> <li><b>alias</b> (<b>string</b>, <i>optional</i>) -- optional alias assigned to the disk, on Linux this is a name assigned by device mapper</li> <li><b>smart</b> (<b>GuestDiskSmart</b>, <i>optional</i>) -- disk smart information (Since 7.1)</li>
</ul>
<dl> 
<dt><b>Command guest-get-disks (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LIBUDEV</b>.INDENT 7.0</dd> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestDiskInfo</b><b>]</b> -- The list of disks in the guest. For Windows these are only the physical disks. On Linux these are all root block devices of non-zero size including e.g. removable devices, loop devices, NBD, etc.</dd>
</dl><dl> 
<dt><b>Object GuestFilesystemInfo (Since: 2.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- disk name</li> <li><b>mountpoint</b> (<b>string</b>) -- mount point path</li> <li><b>type</b> (<b>string</b>) -- file system type string</li> <li><b>used-bytes</b> (<b>int</b>, <i>optional</i>) -- file system used bytes (since 3.0)</li> <li><b>total-bytes</b> (<b>int</b>, <i>optional</i>) -- filesystem capacity in bytes for unprivileged users (since 3.0)</li> <li><b>total-bytes-privileged</b> (<b>int</b>, <i>optional</i>) -- filesystem capacity in bytes for privileged users (since 9.1)</li> <li><b>disk</b> (<b>[</b><b>GuestDiskAddress</b><b>]</b>) -- an array of disk hardware information that the volume lies on, which may be empty if the disk type is not supported</li>
</ul>
<dl> 
<dt><b>Command guest-get-fsinfo (Since: 2.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestFilesystemInfo</b><b>]</b> -- The list of filesystems information mounted in the guest. The returned mountpoints may be specified to <b>guest-fsfreeze-freeze-list</b>. Network filesystems (such as CIFS and NFS) are not listed.</dd>
</dl><dl> 
<dt><b>Command guest-set-user-password (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_LINUX or CONFIG_FREEBSD</b>.INDENT 7.0</dd> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>username</b> (<b>string</b>) -- the user account whose password to change</li> <li><b>password</b> (<b>string</b>) -- the new password entry string, base64 encoded</li> <li><b>crypted</b> (<b>boolean</b>) -- true if password is already crypt()d, false if raw</li>
</ul>
<p>If the <b>crypted</b> flag is true, it is the caller's responsibility to ensure the correct crypt() encryption scheme is used. This command does not attempt to interpret or report on the encryption scheme. Refer to the documentation of the guest operating system in question to determine what is supported.</p>
<p>Not all guest operating systems will support use of the <b>crypted</b> flag, as they may require the clear-text password</p>
<p>The <b>password</b> parameter must always be base64 encoded before transmission, even if already crypt()d, to ensure it is 8-bit safe when passed as JSON. <br/> <br/>
</p> <dl> 
<dt><b>Object GuestMemoryBlock (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>phys-index</b> (<b>int</b>) -- Arbitrary guest-specific unique identifier of the MEMORY BLOCK.</li> <li><b>online</b> (<b>boolean</b>) -- Whether the MEMORY BLOCK is enabled in guest.</li> <li><b>can-offline</b> (<b>boolean</b>, <i>optional</i>) -- Whether offlining the MEMORY BLOCK is possible. This member is always filled in by the guest agent when the structure is returned, and always ignored on input (hence it can be omitted then).</li>
</ul>
<dl> 
<dt><b>Command guest-get-memory-blocks (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Retrieve the list of the guest's memory blocks.</p> <p>This is a read-only operation.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestMemoryBlock</b><b>]</b> -- The list of all memory blocks the guest knows about. Each memory block is put on the list exactly once, but their order is unspecified.</dd>
</dl>
<dl> 
<dt><b>Enum GuestMemoryBlockResponseType (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>An enumeration of memory block operation result.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>success</b> -- the operation of online/offline memory block is successful.</li> <li><b>not-found</b> -- can't find the corresponding memoryXXX directory in sysfs.</li> <li><b>operation-not-supported</b> -- for some old kernels, it does not support online or offline memory block.</li> <li><b>operation-failed</b> -- the operation of online/offline memory block fails, because of some errors happen.</li>
</ul>
<dl> 
<dt><b>Object GuestMemoryBlockResponse (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>phys-index</b> (<b>int</b>) -- same with the 'phys-index' member of <b>GuestMemoryBlock</b>.</li> <li><b>response</b> (<b>GuestMemoryBlockResponseType</b>) -- the result of memory block operation.</li> <li><b>error-code</b> (<b>int</b>, <i>optional</i>) -- the error number. When memory block operation fails, we assign the value of 'errno' to this member, it indicates what goes wrong. When the operation succeeds, it will be omitted.</li>
</ul>
<dl> 
<dt><b>Command guest-set-memory-blocks (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Attempt to reconfigure (currently: enable/disable) state of memory blocks inside the guest.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>mem-blks</b> (<b>[</b><b>GuestMemoryBlock</b><b>]</b>) -- The memory blocks to be reconfigured. This list is processed node by node in order. In each node <b>phys-index</b> is used to look up the guest MEMORY BLOCK, for which <b>online</b> specifies the requested state. The set of distinct <b>phys-index</b>'s is only required to be a subset of the guest-supported identifiers. There's no restriction on list length or on repeating the same <b>phys-index</b> (with possibly different <b>online</b> field). Preferably the input list should describe a modified subset of <b>guest-get-memory-blocks</b>' return value.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestMemoryBlockResponse</b><b>]</b> -- <p>The operation results, it is a list of <b>GuestMemoryBlockResponse</b>, which is corresponding to the input list.</p> <p>Note: it will return an empty list if the <b>mem-blks</b> list was empty on input, or there is an error, and in this case, guest state will not be changed.</p>  </dd>
</dl>
<dl> 
<dt><b>Object GuestMemoryBlockInfo (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>size</b> (<b>int</b>) -- the size (in bytes) of the guest memory blocks, which are the minimal units of memory block online/offline operations (also called Logical Memory Hotplug).</dd>
</dl>
<dl> 
<dt><b>Command guest-get-memory-block-info (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Get information relating to guest memory blocks.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestMemoryBlockInfo</b></dd>
</dl>
<dl> 
<dt><b>Object GuestExecStatus (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>exited</b> (<b>boolean</b>) -- true if process has already terminated.</li> <li><b>exitcode</b> (<b>int</b>, <i>optional</i>) -- process exit code if it was normally terminated.</li> <li><b>signal</b> (<b>int</b>, <i>optional</i>) -- signal number (linux) or unhandled exception code (windows) if the process was abnormally terminated.</li> <li><b>out-data</b> (<b>string</b>, <i>optional</i>) -- base64-encoded stdout of the process. This field will only be populated after the process exits.</li> <li><b>err-data</b> (<b>string</b>, <i>optional</i>) -- base64-encoded stderr of the process. Note: <b>out-data</b> and <b>err-data</b> are present only if 'capture-output' was specified for <b>guest-exec</b>. This field will only be populated after the process exits.</li> <li><b>out-truncated</b> (<b>boolean</b>, <i>optional</i>) -- true if stdout was not fully captured due to size limitation.</li> <li><b>err-truncated</b> (<b>boolean</b>, <i>optional</i>) -- true if stderr was not fully captured due to size limitation.</li>
</ul>
<dl> 
<dt><b>Command guest-exec-status (Since: 2.5)</b></dt> 
<dd>Check status of process associated with PID retrieved via <b>guest-exec</b>. Reap the process and associated metadata if it has exited.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pid</b> (<b>int</b>) -- pid returned from <b>guest-exec</b></dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestExecStatus</b></dd>
</dl>
<dl> 
<dt><b>Object GuestExec (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pid</b> (<b>int</b>) -- pid of child process in guest OS</dd>
</dl>
<dl> 
<dt><b>Enum GuestExecCaptureOutputMode (Since: 8.0)</b></dt> 
<dd>An enumeration of <b>guest-exec</b> capture modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- do not capture any output</li> <li><b>stdout</b> -- only capture stdout</li> <li><b>stderr</b> -- only capture stderr</li> <li><b>separated</b> -- capture both stdout and stderr, but separated into <b>GuestExecStatus</b> out-data and err-data, respectively</li> <li><b>merged</b> -- capture both stdout and stderr, but merge together into out-data. Not effective on windows guests.</li>
</ul>
<dl> 
<dt><b>Alternate GuestExecCaptureOutput (Since: 8.0)</b></dt> 
<dd>Controls what <b>guest-exec</b> output gets captures.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>flag</b> (<b>boolean</b>) -- captures both stdout and stderr if true. Equivalent to <b>GuestExecCaptureOutputMode</b>::all. (since 2.5)</li> <li><b>mode</b> (<b>GuestExecCaptureOutputMode</b>) -- capture mode; preferred interface</li>
</ul>
<dl> 
<dt><b>Command guest-exec (Since: 2.5)</b></dt> 
<dd>Execute a command in the guest</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- path or executable name to execute</li> <li><b>arg</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- argument list to pass to executable</li> <li><b>env</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- environment variables to pass to executable</li> <li><b>input-data</b> (<b>string</b>, <i>optional</i>) -- data to be passed to process stdin (base64 encoded)</li> <li><b>capture-output</b> (<b>GuestExecCaptureOutput</b>, <i>optional</i>) -- bool flag to enable capture of stdout/stderr of running process. Defaults to false.</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestExec</b> -- PID</dd>
</dl>
<dl> 
<dt><b>Object GuestHostName (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>host-name</b> (<b>string</b>) -- Fully qualified domain name of the guest OS</dd>
</dl>
<dl> 
<dt><b>Command guest-get-host-name (Since: 2.10)</b></dt> 
<dd>Return a name for the machine. <p>The returned name is not necessarily a fully-qualified domain name, or even present in DNS or some other name service at all. It need not even be unique on your local network or site, but usually it is.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestHostName</b> -- the host name of the machine</dd>
</dl>
<dl> 
<dt><b>Object GuestUser (Since: 2.10)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_UTMPX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>user</b> (<b>string</b>) -- Username</li> <li><b>domain</b> (<b>string</b>, <i>optional</i>) -- Logon domain (windows only)</li> <li><b>login-time</b> (<b>number</b>) -- Time of login of this user on the computer. If multiple instances of the user are logged in, the earliest login time is reported. The value is in fractional seconds since epoch time.</li>
</ul>
<dl> 
<dt><b>Command guest-get-users (Since: 2.10)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or HAVE_UTMPX</b> <p>Retrieves a list of currently active users on the VM.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestUser</b><b>]</b> -- A unique list of users.</dd>
</dl>
<dl> 
<dt><b>Object GuestTimezone (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>zone</b> (<b>string</b>, <i>optional</i>) -- Timezone name. These values may differ depending on guest/OS and should only be used for informational purposes.</li> <li><b>offset</b> (<b>int</b>) -- Offset to UTC in seconds, negative numbers for time zones west of GMT, positive numbers for east</li>
</ul>
<dl> 
<dt><b>Command guest-get-timezone (Since: 2.10)</b></dt> 
<dd>Retrieves the timezone information from the guest.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestTimezone</b></dd>
</dl>
<dl> 
<dt><b>Object GuestOSInfo (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>kernel-release</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: release field returned by <a href="/docs/linux/man/2-uname/">uname</a>(2)</li> <li>Windows: build number of the OS</li>
</ul>

<ul> <li><b>kernel-version</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: version field returned by <a href="/docs/linux/man/2-uname/">uname</a>(2)</li> <li>Windows: version number of the OS</li>
</ul>

<ul> <li><b>machine</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: machine field returned by <a href="/docs/linux/man/2-uname/">uname</a>(2)</li> <li>Windows: one of x86, x86_64, arm, ia64</li>
</ul>
<ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: contains string &quot;mswindows&quot;</li>
</ul>
<ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: contains string &quot;Microsoft Windows&quot;</li>
</ul>
<ul> <li><b>pretty-name</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: product name, e.g. &quot;Microsoft Windows 10 Enterprise&quot;</li>
</ul>
<ul> <li><b>version</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: long version string, e.g. &quot;Microsoft Windows Server 2008&quot;</li>
</ul>
<ul> <li><b>version-id</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: short version identifier, e.g. &quot;7&quot; or &quot;20012r2&quot;</li>
</ul>
<ul> <li><b>variant</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: contains string &quot;server&quot; or &quot;client&quot;</li>
</ul>
<ul> <li><b>variant-id</b> (<b>string</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>POSIX: as defined by <a href="/docs/linux/man/5-os-release/">os-release</a>(5)</li> <li>Windows: contains string &quot;server&quot; or &quot;client&quot;</li>
</ul>
<p><b>Note:</b></p> <p>On POSIX systems the fields <b>id</b>, <b>name</b>, <b>pretty-name</b>, <b>version</b>, <b>version-id</b>, <b>variant</b> and <b>variant-id</b> follow the definition specified in <a href="/docs/linux/man/5-os-release/">os-release</a>(5). Refer to the manual page for exact description of the fields. Their values are taken from the os-release file. If the file is not present in the system, or the values are not present in the file, the fields are not included.</p><p>On Windows the values are filled from information gathered from the system.</p>
<dl> 
<dt><b>Command guest-get-osinfo (Since: 2.10)</b></dt> 
<dd>Retrieve guest operating system information</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestOSInfo</b></dd>
</dl>
<dl> 
<dt><b>Enum GuestDeviceType</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b>.INDENT 7.0</dd> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pci</b> -- PCI device</dd>
</dl>
<dl> 
<dt><b>Object GuestDeviceIdPCI (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>vendor-id</b> (<b>int</b>) -- vendor ID</li> <li><b>device-id</b> (<b>int</b>) -- device ID</li>
</ul>
<dl> 
<dt><b>Object GuestDeviceId (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b> <p>Id of the device</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>GuestDeviceType</b>) -- device type</li> <li>When <b>type</b> is <b>pci</b>: The members of <b>GuestDeviceIdPCI</b>.</li>
</ul>
<dl> 
<dt><b>Object GuestDeviceInfo (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver-name</b> (<b>string</b>) -- name of the associated driver</li> <li><b>driver-date</b> (<b>int</b>, <i>optional</i>) -- driver release date, in nanoseconds since the epoch</li> <li><b>driver-version</b> (<b>string</b>, <i>optional</i>) -- driver version</li> <li><b>id</b> (<b>GuestDeviceId</b>, <i>optional</i>) -- device ID</li>
</ul>
<dl> 
<dt><b>Command guest-get-devices (Since: 5.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b> <p>Retrieve information about device drivers in Windows guest</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestDeviceInfo</b><b>]</b></dd>
</dl>
<dl> 
<dt><b>Object GuestAuthorizedKeys (Since: 5.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>keys</b> (<b>[</b><b>string</b><b>]</b>) -- public keys (in OpenSSH/sshd(8) authorized_keys format)</dd>
</dl>
<dl> 
<dt><b>Command guest-ssh-get-authorized-keys (Since: 5.2)</b></dt> 
<dd>Return the public keys from user .ssh/authorized_keys on Unix systems (not implemented for other systems).</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>username</b> (<b>string</b>) -- the user account to add the authorized keys</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestAuthorizedKeys</b></dd>
</dl>
<dl> 
<dt><b>Command guest-ssh-add-authorized-keys (Since: 5.2)</b></dt> 
<dd>Append public keys to user .ssh/authorized_keys on Unix systems (not implemented for other systems).</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>username</b> (<b>string</b>) -- the user account to add the authorized keys</li> <li><b>keys</b> (<b>[</b><b>string</b><b>]</b>) -- the public keys to add (in OpenSSH/sshd(8) authorized_keys format)</li> <li><b>reset</b> (<b>boolean</b>, <i>optional</i>) -- ignore the existing content, set it with the given keys only</li>
</ul>
<dl> 
<dt><b>Command guest-ssh-remove-authorized-keys (Since: 5.2)</b></dt> 
<dd>Remove public keys from the user .ssh/authorized_keys on Unix systems (not implemented for other systems). It's not an error if the key is already missing.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>username</b> (<b>string</b>) -- the user account to remove the authorized keys</li> <li><b>keys</b> (<b>[</b><b>string</b><b>]</b>) -- the public keys to remove (in OpenSSH/sshd(8) authorized_keys format)</li>
</ul>
<dl> 
<dt><b>Object GuestDiskStats (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>read-sectors</b> (<b>int</b>, <i>optional</i>) -- sectors read</li> <li><b>read-ios</b> (<b>int</b>, <i>optional</i>) -- reads completed successfully</li> <li><b>read-merges</b> (<b>int</b>, <i>optional</i>) -- read requests merged</li> <li><b>write-sectors</b> (<b>int</b>, <i>optional</i>) -- sectors written</li> <li><b>write-ios</b> (<b>int</b>, <i>optional</i>) -- writes completed</li> <li><b>write-merges</b> (<b>int</b>, <i>optional</i>) -- write requests merged</li> <li><b>discard-sectors</b> (<b>int</b>, <i>optional</i>) -- sectors discarded</li> <li><b>discard-ios</b> (<b>int</b>, <i>optional</i>) -- discards completed successfully</li> <li><b>discard-merges</b> (<b>int</b>, <i>optional</i>) -- discard requests merged</li> <li><b>flush-ios</b> (<b>int</b>, <i>optional</i>) -- flush requests completed successfully</li> <li><b>read-ticks</b> (<b>int</b>, <i>optional</i>) -- time spent reading(ms)</li> <li><b>write-ticks</b> (<b>int</b>, <i>optional</i>) -- time spent writing(ms)</li> <li><b>discard-ticks</b> (<b>int</b>, <i>optional</i>) -- time spent discarding(ms)</li> <li><b>flush-ticks</b> (<b>int</b>, <i>optional</i>) -- time spent flushing(ms)</li> <li><b>ios-pgr</b> (<b>int</b>, <i>optional</i>) -- number of I/Os currently in flight</li> <li><b>total-ticks</b> (<b>int</b>, <i>optional</i>) -- time spent doing I/Os (ms)</li> <li><b>weight-ticks</b> (<b>int</b>, <i>optional</i>) -- weighted time spent doing I/Os since the last update of this field(ms)</li>
</ul>
<dl> 
<dt><b>Object GuestDiskStatsInfo</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- disk name</li> <li><b>major</b> (<b>int</b>) -- major device number of disk</li> <li><b>minor</b> (<b>int</b>) -- minor device number of disk</li> <li><b>stats</b> (<b>GuestDiskStats</b>) -- I/O statistics</li>
</ul>
<dl> 
<dt><b>Command guest-get-diskstats (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Retrieve information about disk stats.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestDiskStatsInfo</b><b>]</b> -- List of disk stats of guest.</dd>
</dl>
<dl> 
<dt><b>Enum GuestCpuStatsType (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Guest operating systems supporting CPU statistics</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>linux</b> -- Linux</dd>
</dl>
<dl> 
<dt><b>Object GuestLinuxCpuStats (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>CPU statistics of Linux</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu</b> (<b>int</b>) -- CPU index in guest OS</li> <li><b>user</b> (<b>int</b>) -- Time spent in user mode</li> <li><b>nice</b> (<b>int</b>) -- Time spent in user mode with low priority (nice)</li> <li><b>system</b> (<b>int</b>) -- Time spent in system mode</li> <li><b>idle</b> (<b>int</b>) -- Time spent in the idle task</li> <li><b>iowait</b> (<b>int</b>, <i>optional</i>) -- Time waiting for I/O to complete (since Linux 2.5.41)</li> <li><b>irq</b> (<b>int</b>, <i>optional</i>) -- Time servicing interrupts (since Linux 2.6.0-test4)</li> <li><b>softirq</b> (<b>int</b>, <i>optional</i>) -- Time servicing softirqs (since Linux 2.6.0-test4)</li> <li><b>steal</b> (<b>int</b>, <i>optional</i>) -- Stolen time by host (since Linux 2.6.11)</li> <li><b>guest</b> (<b>int</b>, <i>optional</i>) -- ime spent running a virtual CPU for guest operating systems under the control of the Linux kernel (since Linux 2.6.24)</li> <li><b>guestnice</b> (<b>int</b>, <i>optional</i>) -- Time spent running a niced guest (since Linux 2.6.33)</li>
</ul>
<dl> 
<dt><b>Object GuestCpuStats (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Get statistics of each CPU in millisecond.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>GuestCpuStatsType</b>) -- guest operating system</li> <li>When <b>type</b> is <b>linux</b>: The members of <b>GuestLinuxCpuStats</b>.</li>
</ul>
<dl> 
<dt><b>Command guest-get-cpustats (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Retrieve information about CPU stats.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestCpuStats</b><b>]</b> -- List of CPU stats of guest.</dd>
</dl>
<dl> 
<dt><b>Object GuestLoadAverage (Since: 10.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_GETLOADAVG</b> <p>Statistics about process load information</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>load1m</b> (<b>number</b>) -- 1-minute load avage</li> <li><b>load5m</b> (<b>number</b>) -- 5-minute load avage</li> <li><b>load15m</b> (<b>number</b>) -- 15-minute load avage</li>
</ul>
<dl> 
<dt><b>Command guest-get-load (Since: 10.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32 or CONFIG_GETLOADAVG</b> <p>Retrieve CPU process load information</p> <p><b>Note:</b></p> </dd>
</dl> <p>Windows does not have load average API, so QGA emulates it by calculating the average CPU usage in the last 1, 5, 15 minutes similar as Linux does this. Calculation starts from the first time this command is called.</p>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>GuestLoadAverage</b> -- load information</dd>
</dl>
<dl> 
<dt><b>Object GuestNetworkRoute (Since: 9.1 (Linux only); 11.0 (Windows))</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b> <p>Route information. Supported on Linux (since 9.1) and Windows (since 11.0).</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>iface</b> (<b>string</b>) -- The destination network or host's egress network interface in the routing table</li> <li><b>destination</b> (<b>string</b>) -- The IP address of the target network or host, The final destination of the packet</li> <li><b>metric</b> (<b>int</b>) -- Route metric</li> <li><b>gateway</b> (<b>string</b>, <i>optional</i>) -- The IP address of the next hop router</li> <li><b>mask</b> (<b>string</b>, <i>optional</i>) -- Subnet Mask (IPv4 only)</li> <li><b>irtt</b> (<b>int</b>, <i>optional</i>) -- Initial round-trip delay (not for windows, IPv4 only)</li> <li><b>flags</b> (<b>int</b>, <i>optional</i>) -- Route flags (not for windows)</li> <li><b>refcnt</b> (<b>int</b>, <i>optional</i>) -- The route's reference count (not for windows)</li> <li><b>use</b> (<b>int</b>, <i>optional</i>) -- Route usage count (not for windows)</li> <li><b>window</b> (<b>int</b>, <i>optional</i>) -- TCP window size, used for flow control (not for windows, IPv4 only)</li> <li><b>mtu</b> (<b>int</b>, <i>optional</i>) -- Data link layer maximum packet size (not for windows)</li> <li><b>desprefixlen</b> (<b>string</b>, <i>optional</i>) -- Destination prefix length (for IPv6)</li> <li><b>source</b> (<b>string</b>, <i>optional</i>) -- Source IP address (for IPv6)</li> <li><b>srcprefixlen</b> (<b>string</b>, <i>optional</i>) -- Source prefix length (for IPv6)</li> <li><b>nexthop</b> (<b>string</b>, <i>optional</i>) -- Next hop IP address (for IPv6)</li> <li><b>version</b> (<b>int</b>) -- IP version (4 or 6)</li>
</ul>
<dl> 
<dt><b>Command guest-network-get-route (Since: 9.1 (Linux only); 11.0 (Windows))</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX or CONFIG_WIN32</b> <p>Retrieve information about route of network.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GuestNetworkRoute</b><b>]</b> -- List of route info of guest.</dd>
</dl>
<h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
