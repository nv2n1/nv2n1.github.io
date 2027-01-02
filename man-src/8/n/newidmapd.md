---
title: "newidmapd(8)"
name: "newidmapd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-newidmapd/"
description: "newidmapd, newidmapd.service, newidmapd.socket – daemon to set UID and GID mappings for user namespaces"
---

<p>newidmapd, newidmapd.service, newidmapd.socket – daemon to set UID and GID mappings for user namespaces</p> <h2>SYNOPSIS</h2>
<p>newidmapd.service</p><p>newidmapd.socket</p><p>/usr/libexec/newidmapd [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p><b>newidmapd</b> is a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) socket-activated service that performs the privileged write of UID and GID mappings into a process's user namespace on behalf of unprivileged callers.</p>
<p>Writing to /proc/<i>pid</i>/uid_map and /proc/<i>pid</i>/gid_map normally requires elevated privileges. <b>newidmapd</b> accepts requests over a Varlink socket, validates them, and writes the mappings itself, so that tools such as <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1) and <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1) need no setuid bit.</p>
<p>Before writing any mapping, <b>newidmapd</b> verifies that:</p>

<p>•The calling process owns the target process (the /proc/<i>pid</i> directory is owned by the caller's UID and GID).</p>

<p>•Every requested subordinate ID range is listed for the caller in /etc/subuid (for UID mappings) or /etc/subgid (for GID mappings). A process is always allowed to map its own UID or GID.</p>

<p>•The number of mapping entries does not exceed the kernel limit of 340 ranges (enforced since Linux 4.16).</p>
<p>When launched by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) via socket activation, the daemon exits automatically after 30 seconds of inactivity.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--socket</b></p>
<p>Enable socket activation mode. In this mode the daemon inherits the listening socket from systemd and exits automatically after 30 seconds of idle time. This is the standard mode when running under systemd.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug mode (maximum log verbosity).</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose logging.</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Give the help list.</p>
<p><b>--version</b></p>
<p>Print program version.</p> <h2>VARLINK INTERFACE</h2>
<p><b>newidmapd</b> exposes the interface org.openSUSE.newidmapd over the Varlink socket /run/account/newidmapd-socket. The interface provides the following methods:</p>
<p><b>WriteMappings</b></p>
<p>Writes UID or GID mappings for the user namespace of a given process. The caller must own the target process. The requested ranges are validated against /etc/subuid or /etc/subgid as appropriate.</p><p>Input fields:</p>
<p><i>PID</i> (int)</p>
<p>Process ID of the target process whose namespace mapping is to be written.</p>
<p><i>Map</i> (string)</p>
<p>Which mapping file to write. Must be either uid_map or gid_map.</p>
<p><i>MapRanges</i> (array of MapRange)</p>
<p>Array of mapping entries. Each entry is a MapRange object with three integer fields: <i>upper</i> (first ID inside the namespace), <i>lower</i> (first ID outside the namespace), and <i>count</i> (length of the range). At most 340 entries are accepted.</p>
<p>Output fields:</p>
<p><i>Success</i> (bool)</p>
<p>Whether the operation succeeded.</p>
<p><i>ErrorMsg</i> (string, optional)</p>
<p>Human-readable error description on failure.</p> <p><b>Ping</b></p>
<p>Returns Alive=true if the service is running. Useful to check that the daemon is reachable before issuing other calls.</p>
<p><b>Quit</b></p>
<p>Requests the daemon to stop. An optional integer <i>ExitCode</i> can be supplied; it will be used as the process exit status.</p>
<p><b>SetLogLevel</b></p>
<p>Adjusts the maximum log level at runtime. The <i>Level</i> field uses BSD syslog integer values (0 = emergency ... 7 = debug).</p>
<p><b>GetEnvironment</b></p>
<p>Returns the daemon's current environment block as an array of strings in KEY=VALUE form.</p>
<p>The interface defines the following error types:</p>
<p>org.openSUSE.newidmapd.PermissionDenied</p>
<p>The caller does not own the target process, or the requested mapping ranges are not permitted by the subordinate ID configuration.</p>
<p>org.openSUSE.newidmapd.InvalidParameter</p>
<p>A required parameter was missing, out of range, or otherwise invalid.</p>
<p>org.openSUSE.newidmapd.InternalError</p>
<p>An unexpected internal error occurred while processing the request.</p> <h2>FILES</h2>
<p>/usr/libexec/newidmapd</p>
<p>The daemon binary.</p>
<p>/run/account/newidmapd-socket</p>
<p>Varlink socket used to communicate with the daemon. Created with mode 0666 so any local user can connect.</p>
<p>/etc/subuid</p>
<p>Defines the subordinate UID ranges allocated to each user. Consulted when validating uid_map requests.</p>
<p>/etc/subgid</p>
<p>Defines the subordinate GID ranges allocated to each user. Consulted when validating gid_map requests.</p>
<p>/proc/<i>pid</i>/uid_map</p>
<p>Kernel file written to apply UID mappings to a user namespace.</p>
<p>/proc/<i>pid</i>/gid_map</p>
<p>Kernel file written to apply GID mappings to a user namespace.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
