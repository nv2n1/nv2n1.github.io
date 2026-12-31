---
title: "netcap(8)"
name: "netcap"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netcap/"
description: "netcap – a program to review network capability posture"
---

<p>netcap – a program to review network capability posture</p> <h2>SYNOPSIS</h2>
<pre><code>netcap [--advanced [--interface IFACE ] [--list-interfaces] [--json] [--no-color]]</code></pre><h2>DESCRIPTION</h2>
<p><b>netcap</b> is a program that prints out a report of process capabilities. By default, it runs in its historical filtered mode: if an application is using tcp, udp, raw, or packet family sockets AND has any capabilities, it will be in the report. If the process has partial capabilities, it is further examined to see if it has an open-ended bounding set. If this is found to be true, a '+' symbol is added. If the process has ambient capabilities, a '@' symbol is added. Bluetooth sockets are not discovered in this historical filtered mode; use <b>--advanced</b> when Bluetooth listener discovery is needed.</p>
<p>With <b>--advanced</b>, <b>netcap</b> switches to bind/listener inventory mode for the current network namespace. In this mode, reachable binds/listeners are reported regardless of whether the owning process has capabilities, including Bluetooth listeners that are not visible in classic mode.</p>
<p>Some directories in the /proc file system are readonly by root. The program will try to access and report what it can. Full output normally requires root, or a combination of <b>CAP_DAC_READ_SEARCH</b> (to read other processes' <b>/proc/&lt;pid&gt;/fd</b>) and <b>CAP_NET_ADMIN</b> (for <b>NETLINK_SOCK_DIAG</b> queries that cover SCTP, DCCP, and, when built with VSOCK support, VSOCK). Without these permissions, the report is partial; missing sock_diag-derived protocols are omitted without an explicit warning.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--advanced</b></dt> 
<dd>Enable the posture/tree view. This mode inventories reachable binds in the current network namespace and shows per-process capabilities, defenses, and flags.</dd> 
<dt><b>--interface</b><i> IFACE</i></dt> 
<dd>With <b>--advanced</b>, limit the report to the named interface. Output format and wrapping are unchanged; only interface-scoped rows for that interface are kept. This also filters <b>--list-interfaces</b> output to the named interface.</dd> 
<dt><b>--list-interfaces</b></dt> 
<dd>With <b>--advanced</b>, list the current network namespace interface names instead of the exposure tree.</dd> 
<dt><b>--json</b></dt> 
<dd>With <b>--advanced</b>, emit machine-readable JSON instead of the tree view. When combined with <b>--list-interfaces</b>, emit machine-readable interface inventory JSON instead of text.</dd> 
<dt><b>--no-color</b></dt> 
<dd>Suppress colored output. By default, when stdout is a terminal, keywords are colorized by severity to highlight problems, cautions, and positive hardening state.  </dd>
</dl> <h2>ADVANCED MODE</h2>
<p>Advanced mode is an attack-surface and posture inventory for the current network namespace. It is intended for administrators who need a structured view of bind ownership and process hardening state.</p>
<p>With <b>--advanced --list-interfaces</b>, the advanced-mode interface snapshot is rendered directly without enumerating listeners. This is intended as a simple interface enumeration step before later per-interface analysis. With <b>--advanced --interface IFACE</b>, the same inventory and tree/JSON renderers are used, but only endpoints projected onto that interface are retained.</p>
<p>The tree layout is:</p>

<p>Planes -&gt; interface -&gt; protocol -&gt; bind -&gt; port -&gt; process -&gt; caps/defenses/flags</p>
<p>For VSOCK, the interface/address hierarchy is skipped and rendered as:</p>

<p>Planes -&gt; endpoint -&gt; process -&gt; caps/defenses/flags</p>
<p>For BLUETOOTH, the interface is the HCI adapter (for example <b>hci0</b>). Bluetooth bind nodes are the local controller address or <b>*</b> for wildcard binds.</p>
<p>Planes are grouped as INET (external), INET (loopback), BLUETOOTH, VSOCK, and LINK-LAYER. These names match the tree output exactly.</p>
<p>The console tree is a causal exposure chain: protocol, then bind address, then port, then owning process. Wildcard binds are printed as <b>*</b>. In tree view, a single <b>0.0.0.0</b> or <b>::</b> listener is expanded onto every non-loopback interface in the current namespace. The same daemon may therefore appear under multiple interfaces, reflecting wildcard-bind reachability. Some endpoints may appear under interface <b>multicast/group</b> when bound to multicast addresses that do not map to a single interface; these represent group-joined sockets rather than point-to-point listeners.</p>
<p>Under each protocol, <b>bind</b> nodes are socket bind addresses (exposure), and <b>port</b> nodes are children of binds. Each process entry may include a <b>unit</b> field showing the systemd service or scope name, extracted from the process cgroup hierarchy; it is omitted when the process is not managed by systemd. Each process line also includes an optional <b>exe</b> field showing the full executable path read from <b>/proc/&lt;pid&gt;/exe</b>; it is omitted for kernel threads or when the path is unreadable. The kernel <b>Name:</b> field shown as <b>comm</b> is truncated to 15 characters, so <b>exe</b> provides the complete binary path.</p>
<p>Socket selection is protocol-specific:</p>
<dl> 
<dt>•</dt> 
<dd>TCP: LISTEN sockets only.</dd> 
<dt>•</dt> 
<dd>UDP/UDPLITE: bound sockets.</dd> 
<dt>•</dt> 
<dd>RFCOMM: all owned RFCOMM sockets (state and channel are not exposed by the kernel's proc interface).</dd> 
<dt>•</dt> 
<dd>HCI: all bound raw management sockets; semantics differ from port listeners and are analogous to packet sockets.</dd> 
<dt>•</dt> 
<dd>SCTP/DCCP: listener sockets only; established flows are not shown. These protocols are discovered via <b>NETLINK_SOCK_DIAG</b>, which requires <b>CAP_NET_ADMIN</b>; without that capability, SCTP and DCCP listeners are silently absent from the report.</dd> 
<dt>•</dt> 
<dd>VSOCK: when built with <b>linux/vm_sockets.h</b>, stream LISTEN sockets, plus bound datagram/seqpacket sockets.</dd> 
<dt>•</dt> 
<dd>RAW/PACKET: shown as binds; semantics differ from port listeners. <p>The defenses section is best-effort: <b>no_new_privs</b> and <b>seccomp</b> mode are read from <b>/proc/&lt;pid&gt;/status</b> when available, and the LSM label is read from <b>/proc/&lt;pid&gt;/attr/current</b> when available. <b>runs_as_nonroot</b> is always reported.</p> <p>Flags annotate notable conditions:</p> </dd> 
<dt>•</dt> 
<dd><b>wildcard-bind</b>: bind is bound to a wildcard address (for example 0.0.0.0 or ::).</dd> 
<dt>•</dt> 
<dd><b>hypervisor-plane</b>: bind is in the VSOCK communication plane.</dd> 
<dt>•</dt> 
<dd><b>proximity-plane</b>: bind is reachable by any Bluetooth device within radio range.</dd> 
<dt>•</dt> 
<dd><b>ssh-on-vsock-port-22</b>: VSOCK bind uses port 22.</dd> 
<dt>•</dt> 
<dd><b>privileged-caps</b>: process has capabilities considered privileged for attack-surface review (CAP_SYS_ADMIN, CAP_SYS_PTRACE, CAP_DAC_READ_SEARCH, CAP_NET_ADMIN, and CAP_NET_RAW). <p>The <b>caps</b> field may include bracketed annotations: <b>[ambient-present]</b> indicates ambient capabilities are set, and <b>[open-ended-bounding]</b> indicates the bounding set is non-empty (the process or its children can potentially gain additional capabilities).</p>  </dd>
</dl> <h2>JSON OUTPUT</h2>
<p>When <b>--advanced --json</b> is used, the top-level object contains:</p>
<dl> 
<dt>•</dt> 
<dd><b>schema_version</b> (integer).</dd> 
<dt>•</dt> 
<dd><b>planes</b> (array). <p>Each plane object contains <b>name</b>, optional <b>scope</b> (<b>external</b> or <b>loopback</b>), and either:</p> </dd> 
<dt>•</dt> 
<dd><b>ifaces</b> (INET/LINK-LAYER/BLUETOOTH planes), or</dd> 
<dt>•</dt> 
<dd><b>endpoints</b> (VSOCK plane). <p>Under <b>ifaces</b>: each interface has <b>name</b> and <b>addrs</b> (array). Each addr object has <b>addr</b> and <b>endpoints</b> (array).</p> <p>For INET, LINK-LAYER, and BLUETOOTH planes, each endpoint object has <b>label</b>, <b>proto</b>, <b>bind</b>, <b>port</b>, and <b>processes</b> (array). For BLUETOOTH planes, interface names are HCI adapter names (for example <b>hci0</b>); <b>port</b> is 0 for HCI sockets and for RFCOMM sockets whose channel is not exposed by procfs. For VSOCK planes, endpoint objects use <b>label</b>, <b>vsock_type</b> (socket type string: <b>stream</b>/<b>dgram</b>/<b>seqpacket</b>), <b>cid</b> (source CID or the string <b>ANY</b>), <b>port</b>, and <b>processes</b>; they do not include <b>proto</b> or <b>bind</b>. When built without <b>linux/vm_sockets.h</b>, the VSOCK plane and VSOCK flags are omitted.</p> <p>Each process object has <b>comm</b>, optional <b>exe</b>, <b>pid</b>, <b>uid</b>, optional <b>unit</b>, <b>caps</b>, <b>ambient_present</b> (boolean), <b>open_ended_bounding</b> (boolean), <b>defenses</b> object, and <b>flags</b> array.</p> <p><b>ambient_present</b> and <b>open_ended_bounding</b> are the structured equivalents of the <b>[ambient-present]</b> and <b>[open-ended-bounding]</b> annotations that may appear in the caps text string; both fields are always present in JSON output.</p> <p>Fields under endpoints/processes/defenses may be omitted when unavailable. When process defenses are present, they include <b>runs_as_nonroot</b>, derived from the real UID (first field of <b>Uid:</b> in <b>/proc/&lt;pid&gt;/status</b>): <b>yes</b> when real uid != 0, <b>no</b> when real uid == 0. A process that started as root and later changed only effective UID via setuid still reports <b>no</b>.</p> <p>If a plane has no discovered binds, it appears with an empty list. If a consumer does not receive a given plane, treat it as none found or omitted by the producer.</p> <p>When <b>--advanced --list-interfaces --json</b> is used, the top-level object contains <b>schema_version</b> (integer) and <b>interfaces</b> (array of interface-name strings).</p>  </dd>
</dl> <h2>INTERPRETATION</h2>
<p><b>netcap</b> reports processes that are both network-facing and running with capabilities. The capability set shown is the permitted set. A '+' annotation means the process has an open-ended bounding set, and an '@' annotation means the process has ambient capabilities.</p>
<p>Colorized tree output is intended to prioritize remediation quickly: orange highlights problems to fix, yellow highlights cautionary conditions to review, green highlights good hardening state, and uncolored output is neutral context.</p>
<p>The <b>caps</b> line shows permitted capabilities. Orange-tier capabilities represent severe privilege that is rarely necessary for network-facing daemons: <b>sys_ptrace</b>, <b>sys_module</b>, <b>sys_rawio</b>, <b>setuid</b>, <b>setgid</b>, <b>setpcap</b>, and <b>audit_control</b>. Yellow-tier capabilities are common but still materially increase attack impact: <b>sys_admin</b>, <b>dac_override</b>, <b>dac_read_search</b>, <b>net_admin</b>, <b>net_raw</b>, <b>chown</b>, <b>fowner</b>, <b>mknod</b>, and <b>sys_chroot</b>. <b>caps: (full)</b> means all capabilities are present (effectively full root privilege). <b>caps: (none)</b> is ideal.</p>
<p>Ambient capabilities are inherited across <b>execve</b> by child processes (unless constrained by <b>no_new_privs</b>), so their presence on a network daemon is typically a problem. The <b>ambient:</b> line lists active ambient capabilities.</p>
<p><b>[open-ended-bounding]</b> means the process has not trimmed its bounding set ceiling. This is not active privilege by itself, but it leaves future privilege-acquisition paths open (for example via file capabilities or ambient inheritance). For libcap-ng users, trimming is typically a one-flag change (<b>CAPNG_SELECT_BOUNDS</b>) in existing capability-set calls; with libcap, bounding capabilities are dropped individually.</p>
<p>Defense fields summarize exploit-resistance posture: <b>no_new_privs: yes</b> blocks privilege gain through setuid/file-capability exec paths and is often the highest-value single toggle. <b>seccomp: filter</b> restricts available syscalls (<b>disabled</b> means no syscall filtering). <b>runs_as_nonroot: yes</b> indicates non-UID-0 execution.</p>
<p>Flags provide reachability and interception context: <b>wildcard-bind</b> means the daemon listens on every interface, <b>hypervisor-plane</b> indicates host/ guest boundary exposure (VSOCK), <b>proximity-plane</b> indicates that the bind is reachable by Bluetooth devices within radio range, and <b>reuseport</b> means another process with the same UID could bind and potentially intercept traffic.</p>
<p><b>raw</b>/<b>raw6</b> and <b>packet</b> protocol nodes denote sockets with IP- or link-layer packet craft/sniff capabilities, significantly expanding what an attacker can do post-compromise. Bluetooth protocol nodes denote proximity-based attack surface. <b>hci</b> nodes provide raw controller management access and are shown in yellow. <b>rfcomm</b> sockets are reachable by nearby devices without prior host access and, unless the adapter is configured to require pairing, may be reachable without authentication. Adapter BD_ADDR resolution requires HCI ioctl access; without it, adapter identity is shown as <b>hci?</b>/<b>*</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pscap/">pscap</a></b>(8), <b><a href="/docs/linux/man/8-filecap/">filecap</a></b>(8), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
