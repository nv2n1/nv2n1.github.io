---
title: "systemd-journal-gatewayd(8)"
name: "systemd-journal-gatewayd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-journal-gatewayd/"
description: "systemd-journal-gatewayd.service, systemd-journal-gatewayd.socket, systemd-journal-gatewayd – HTTP server for journal events"
---

<p>systemd-journal-gatewayd.service, systemd-journal-gatewayd.socket, systemd-journal-gatewayd – HTTP server for journal events</p> <h2>SYNOPSIS</h2>
<p>systemd-journal-gatewayd.service</p><p>systemd-journal-gatewayd.socket</p><p>/usr/lib/systemd/systemd-journal-gatewayd [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p><b>systemd-journal-gatewayd</b> serves journal events over the network. Clients must connect using HTTP. The server listens on port 19531 by default. If <b>--cert=</b> is specified, the server expects HTTPS connections.</p>
<p>The program is started by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) and expects to receive a single socket. Use <b>systemctl start systemd-journal-gatewayd.socket</b> to start the service, and <b>systemctl enable systemd-journal-gatewayd.socket</b> to have it started on boot.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--cert=</b></p>
<p>Specify the path to a file or <b>AF_UNIX</b> stream socket to read the server certificate from. The certificate must be in PEM format. This option switches <b>systemd-journal-gatewayd</b> into HTTPS mode and must be used together with <b>--key=</b>.</p><p>Added in version 198.</p> <p><b>--key=</b></p>
<p>Specify the path to a file or <b>AF_UNIX</b> stream socket to read the secret server key corresponding to the certificate specified with <b>--cert=</b> from. The key must be in PEM format.</p><p>Added in version 198.</p> <p><b>--trust=</b></p>
<p>Specify the path to a file or <b>AF_UNIX</b> stream socket to read a CA certificate from. The certificate must be in PEM format.</p><p>Added in version 236.</p> <p><b>--system</b>, <b>--user</b></p>
<p>Limit served entries to entries from system services and the kernel, or to entries from services of current user. This has the same meaning as <b>--system</b> and <b>--user</b> options for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1). If neither is specified, all accessible entries are served.</p><p>Added in version 249.</p> <p><b>-m</b>, <b>--merge</b></p>
<p>Serve entries interleaved from all available journals, including other machines. This has the same meaning as <b>--merge</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 249.</p> <p><b>-D </b><b></b><i>DIR</i>, <b>--directory=</b><b></b><i>DIR</i></p>
<p>Takes a directory path as argument. If specified, <b>systemd-journal-gatewayd</b> will serve the specified journal directory <i>DIR</i> instead of the default runtime and system journal paths.</p><p>Added in version 232.</p> <p><b>--file=</b><b></b><i>GLOB</i></p>
<p>Takes a file glob as an argument. Serve entries from the specified journal files matching <i>GLOB</i> instead of the default runtime and system journal paths. May be specified multiple times, in which case files will be suitably interleaved. This has the same meaning as <b>--file=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 249.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SUPPORTED URLS</h2>
<p>The following URLs are recognized:</p>
<p>/boots</p>
<p>Returns json-seq (RFC 7464) response containing JSON objects, each one containing boot number, its ID and the timestamps of the first and last message. Boots are returned starting with the latest boot first and use the same schema as <b>journalctl --list-boots --output json</b>.</p><p>Added in version 258.</p> <p>/browse</p>
<p>Interactive browsing.</p><p>Added in version 197.</p> <p>/entries[?option1&amp;option2=value...]</p>
<p>Retrieval of events in various formats.</p><p>The <b>Accept:</b> part of the HTTP header determines the format. Supported values are described below.</p>
<p>The <b>Range:</b> part of the HTTP header determines the range of events returned. Supported values are described below.</p>
<p>GET parameters can be used to modify what events are returned. Supported parameters are described below.</p>
<p>Added in version 197.</p> <p>/machine</p>
<p>Return a JSON structure describing the machine.</p><p>Example:</p>
 <pre>{ &quot;machine_id&quot; : &quot;8cf7ed9d451ea194b77a9f118f3dc446&quot;,
  &quot;boot_id&quot; : &quot;3d3c9efaf556496a9b04259ee35df7f7&quot;,
  &quot;hostname&quot; : &quot;fedora&quot;,
  &quot;os_pretty_name&quot; : &quot;Fedora 19 (Rawhide)&quot;,
  &quot;virtualization&quot; : &quot;kvm&quot;,
  ...}</pre> <p>Added in version 197.</p> <p>/fields/<i>FIELD_NAME</i></p>
<p>Return a list of values of this field present in the logs.</p><p>Added in version 197.</p> <h2>ACCEPT HEADER</h2>
<p><b>Accept: </b><b></b><i>format</i></p>
<p>Recognized formats:</p>
<p><b>text/plain</b></p>
<p>The default. Plaintext syslog-like output, one line per journal entry (like <b>journalctl --output short</b>).</p><p>Added in version 197.</p> <p><b>application/json</b></p>
<p>Entries are formatted as JSON data structures, one per line (like <b>journalctl --output json</b>). See <b>Journal JSON Format</b>[1] for more information.</p><p>Added in version 197.</p> <p><b>text/event-stream</b></p>
<p>Entries are formatted as JSON data structures, wrapped in a format suitable for <b>Server-Sent Events</b>[2] (like <b>journalctl --output json-sse</b>).</p><p>Added in version 229.</p> <p><b>application/vnd.fdo.journal</b></p>
<p>Entries are serialized into a binary (but mostly text-based) stream suitable for backups and network transfer (like <b>journalctl --output export</b>). See <b>Journal Export Format</b>[3] for more information.</p><p>Added in version 197.</p> <h2>RANGE HEADER</h2>
<p><b>Range: entries=[</b><b></b><i>cursor</i><b>][[:</b><b></b><i>num_skip</i><b>]:[</b><b></b><i>num_entries</i><b>]]</b></p>
<p><b>Range: realtime=[</b><b></b><i>since</i><b>]:[</b><b></b><i>until</i><b>][[:</b><b></b><i>num_skip</i><b>]:</b><b></b><i>num_entries</i><b>]</b></p>
<p>where <i>cursor</i> is a cursor string, defaults to the first entry, <i>since</i> and <i>until</i> are timestamps (seconds since 1970-01-01 00:00:00 UTC), <i>num_skip</i> is an integer, <i>num_entries</i> is an unsigned integer.</p>
<p>Range defaults to all available events.</p>
<p>If <i>num_skip</i> is negative and no <i>cursor</i> is given, the last entry will be the reference point.</p> <h2>URL GET PARAMETERS</h2>
<p>Following parameters can be used as part of the URL:</p>
<p>follow</p>
<p>wait for new events (like <b>journalctl --follow</b>, the number of events returned is not limited, unless <i>num_entries</i> is specified in the <i>Range</i> header).</p><p>Added in version 197.</p> <p>discrete</p>
<p>Test that the specified cursor refers to an entry in the journal. Returns just this entry.</p><p>Added in version 197.</p> <p>boot</p>
<p>Limit events to the current boot of the system (like <b>journalctl -b</b>).</p><p>Added in version 197.</p> <p><i>KEY</i>=<i>match</i></p>
<p>Match journal fields. See <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7).</p><p>Added in version 197.</p> <h2>EXAMPLES</h2>
<p>Retrieve events from this boot from local journal in <b>Journal Export Format</b>[3]:</p>
 <pre>curl --silent -H'Accept: application/vnd.fdo.journal' \
       'http://localhost:19531/entries?boot'</pre> <p>Listen for core dumps:</p>
 <pre>curl 'http://localhost:19531/entries?follow&amp;MESSAGE_ID=fc2e22bc6ee647b6b90729ab34a250b1'</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), <b>systemd-journal-remote.service</b>(8), <b>systemd-journal-upload.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Journal JSON Format</dd>
</dl>
<p>https://systemd.io/JOURNAL_EXPORT_FORMATS#journal-json-format</p>
<dl> 
<dt> 2.</dt> 
<dd>Server-Sent Events</dd>
</dl>
<p>https://developer.mozilla.org/en-US/docs/Server-sent_events/Using_server-sent_events</p>
<dl> 
<dt> 3.</dt> 
<dd>Journal Export Format</dd>
</dl>
<p>https://systemd.io/JOURNAL_EXPORT_FORMATS#journal-export-format</p>
