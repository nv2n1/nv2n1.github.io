---
title: "systemd-journal-remote.service(8)"
name: "systemd-journal-remote-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-journal-remote-service/"
description: "systemd-journal-remote.service, systemd-journal-remote.socket, systemd-journal-remote – Receive journal messages over the network"
---

<p>systemd-journal-remote.service, systemd-journal-remote.socket, systemd-journal-remote – Receive journal messages over the network</p> <h2>SYNOPSIS</h2>
<p>systemd-journal-remote.service</p><p>systemd-journal-remote.socket</p><p>/usr/lib/systemd/systemd-journal-remote [OPTIONS...] [-o/--output=DIR|FILE] [SOURCES...]</p><h2>DESCRIPTION</h2>
<p><b>systemd-journal-remote</b> is a command to receive serialized journal events and store them to journal files. Input streams are in the <b>Journal Export Format</b>[1], i.e. like the output from <b>journalctl --output=export</b>. For transport over the network, this serialized stream is usually carried over an HTTPS connection.</p>
<p>systemd-journal-remote.service is a system service that uses <b>systemd-journal-remote</b> to listen for connections. systemd-journal-remote.socket configures the network address that systemd-journal-remote.service listens on. By default, this is port 19532. What connections are accepted and how the received data is stored can be configured through the <b><a href="/docs/linux/man/5-journal-remote-conf/">journal-remote.conf</a></b>(5) configuration file.</p> <h2>SOURCES</h2>
<p>Sources can be either &quot;active&quot; (<b>systemd-journal-remote</b> requests and pulls the data), or &quot;passive&quot; (<b>systemd-journal-remote</b> waits for a connection and then receives events pushed by the other side).</p>
<p><b>systemd-journal-remote</b> can read more than one event stream at a time. They will be interleaved in the output file. In case of &quot;active&quot; connections, each &quot;source&quot; is one stream, and in case of &quot;passive&quot; connections, each connection can result in a separate stream. Sockets can be configured in &quot;accept&quot; mode (i.e. only one connection), or &quot;listen&quot; mode (i.e. multiple connections, each resulting in a stream).</p>
<p>When there are no more connections, and no more can be created (there are no listening sockets), then <b>systemd-journal-remote</b> will exit.</p>
<p>Active sources can be specified in the following ways:</p>
<p>[SOURCES]</p>
<p>When <b>-</b> is given as a positional argument, events will be read from standard input. Other positional arguments will be treated as filenames to open and read from.</p><p>Added in version 239.</p> <p><b>--url=</b><b></b><i>ADDRESS</i></p>
<p>With the <b>--url=</b><b></b><i>ADDRESS</i> option, events will be retrieved using HTTP from <i>ADDRESS</i>. This URL should refer to the root of a remote <b><a href="/docs/linux/man/8-systemd-journal-gatewayd/">systemd-journal-gatewayd</a></b>(8) instance, e.g. http://some.host:19531/ or https://some.host:19531/.</p><p>Added in version 239.</p> <p><b>--getter='</b><b></b><i>PROG</i><b> </b><b>[OPTIONS]</b><b>'</b></p>
<p>Program to invoke to retrieve data. The journal event stream must be generated on standard output.</p><p>Examples:</p>
 <pre>--getter='curl &quot;-HAccept: application/vnd.fdo.journal&quot; https://some.host:19531/'</pre>  <pre>--getter='wget --header=&quot;Accept: application/vnd.fdo.journal&quot; -O- https://some.host:19531/'</pre> <p>Added in version 239.</p> <p>Passive sources can be specified in the following ways:</p>
<p><b>--listen-raw=</b><b></b><i>ADDRESS</i></p>
<p><i>ADDRESS</i> must be an address suitable for <b>ListenStream=</b> (cf. <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5)). <b>systemd-journal-remote</b> will listen on this socket for connections. Each connection is expected to be a stream of journal events.</p><p>Added in version 239.</p> <p><b>--listen-http=</b><b></b><i>ADDRESS</i>, <b>--listen-https=</b><b></b><i>ADDRESS</i></p>
<p><i>ADDRESS</i> must be either a negative integer, in which case it will be interpreted as the (negated) file descriptor number, or an address suitable for <b>ListenStream=</b> (c.f. <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5)). In the first case, the server listens on port 19532 by default, and the matching file descriptor must be inherited through <i>$LISTEN_FDS</i>/<i>$LISTEN_PID</i>. In the second case, an HTTP or HTTPS server will be spawned on this port, respectively for <b>--listen-http=</b> and <b>--listen-https=</b>. Currently, only POST requests to /upload with &quot;Content-Type: application/vnd.fdo.journal&quot; are supported.</p><p>Added in version 239.</p> <p><i>$LISTEN_FDS</i></p>
<p><b>systemd-journal-remote</b> supports the <i>$LISTEN_FDS</i>/<i>$LISTEN_PID</i> protocol. Open sockets inherited through socket activation behave like those opened with <b>--listen-raw=</b> described above, unless they are specified as an argument in <b>--listen-http=-</b><b></b><i>n</i> or <b>--listen-https=-</b><b></b><i>n</i> above. In the latter case, an HTTP or HTTPS server will be spawned using this descriptor and connections must be made over the HTTP protocol.</p><p>Added in version 239.</p> <p><b>--key=</b></p>
<p>Takes a path to a SSL secret key file in PEM format. Defaults to /etc/ssl/private/journal-remote.pem. This option can be used with <b>--listen-https=</b>. If the path refers to an <b>AF_UNIX</b> stream socket in the file system a connection is made to it and the key read from it.</p><p>Added in version 239.</p> <p><b>--cert=</b></p>
<p>Takes a path to a SSL certificate file in PEM format. Defaults to /etc/ssl/certs/journal-remote.pem. This option can be used with <b>--listen-https=</b>. If the path refers to an <b>AF_UNIX</b> stream socket in the file system a connection is made to it and the certificate read from it.</p><p>Added in version 239.</p> <p><b>--trust=</b></p>
<p>Takes a path to a SSL CA certificate file in PEM format, or <b>all</b>. If <b>all</b> is set, then certificate checking will be disabled. Defaults to /etc/ssl/ca/trusted.pem. This option can be used with <b>--listen-https=</b>. If the path refers to an <b>AF_UNIX</b> stream socket in the file system a connection is made to it and the certificate read from it.</p><p>Added in version 239.</p> <p><b>--gnutls-log=</b></p>
<p>Takes a comma separated list of gnutls logging categories. This option can be used with <b>--listen-http=</b> or <b>--listen-https=</b>.</p><p>Added in version 239.</p> <h2>SINKS</h2>
<p>The location of the output journal can be specified with <b>-o</b> or <b>--output=</b>.</p>
<p><b>-o </b><b></b><i>FILE</i>, <b>--output=</b><b></b><i>FILE</i></p>
<p>Will write to this journal file. The filename must end with .journal. The file will be created if it does not exist. If necessary (journal file full, or corrupted), the file will be renamed following normal journald rules and a new journal file will be created in its stead.</p><p>Added in version 239.</p> <p><b>-o </b><b></b><i>DIR</i>, <b>--output=</b><b></b><i>DIR</i></p>
<p>Will create journal files underneath directory <i>DIR</i>. The directory must exist. If necessary (journal files over size, or corrupted), journal files will be rotated following normal journald rules. Names of files underneath <i>DIR</i> will be generated using the rules described below.</p><p>Added in version 239.</p> <p>If <b>--output=</b> is not used, the output directory /var/log/journal/remote/ will be used. In case the output file is not specified, journal files will be created underneath the selected directory. Files will be called remote-<i>hostname</i>.journal, where the <i>hostname</i> part is the escaped hostname of the source endpoint of the connection, or the numerical address if the hostname cannot be determined.</p>
<p>In the case that &quot;active&quot; sources are given by the positional arguments or <b>--getter=</b> option, the output file name must always be given explicitly.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--split-mode</b></p>
<p>One of <b>none</b> or <b>host</b>. For the first, only one output journal file is used. For the latter, a separate output file is used, based on the hostname of the other endpoint of a connection.</p><p>In the case that &quot;active&quot; sources are given by the positional arguments or <b>--getter=</b> option, the output file name must always be given explicitly and only <b>none</b> is allowed.</p>
<p>Added in version 239.</p> <p><b>--compress</b> [<i>BOOL</i>]</p>
<p>If this is set to &quot;yes&quot; then compress the data in the journal using XZ. The default is &quot;yes&quot;.</p><p>Added in version 239.</p> <p><b>--seal</b> [<i>BOOL</i>]</p>
<p>If this is set to &quot;yes&quot; then periodically sign the data in the journal using Forward Secure Sealing. The default is &quot;no&quot;.</p><p>Added in version 239.</p> <p><b>--max-use=</b>, <b>--keep-free=</b>, <b>--max-file-size=</b>, <b>--max-files=</b></p>
<p>These options override the corresponding settings from the configuration file (see <b><a href="/docs/linux/man/5-journal-remote-conf/">journal-remote.conf</a></b>(5)). See that page for the descriptions of these options.</p><p>Added in version 261.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXAMPLES</h2>
<p>Copy local journal events to a different journal directory:</p>
 <pre>journalctl -o export | systemd-journal-remote -o /tmp/dir/foo.journal -</pre> <p>Retrieve all available events from a remote <b><a href="/docs/linux/man/8-systemd-journal-gatewayd/">systemd-journal-gatewayd</a></b>(8) instance and store them in /var/log/journal/remote/remote-some.host.journal:</p>
 <pre>systemd-journal-remote --url http://some.host:19531/</pre> <p>Retrieve current boot events and wait for new events from a remote <b><a href="/docs/linux/man/8-systemd-journal-gatewayd/">systemd-journal-gatewayd</a></b>(8) instance, and store them in /var/log/journal/remote/remote-some.host.journal:</p>
 <pre>systemd-journal-remote --url http://some.host:19531/entries?boot&amp;follow</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-journal-remote-conf/">journal-remote.conf</a></b>(5), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/8-systemd-journal-gatewayd-service/">systemd-journal-gatewayd.service</a></b>(8), <b>systemd-journal-upload.service</b>(8), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Journal Export Format</dd>
</dl>
<p>https://systemd.io/JOURNAL_EXPORT_FORMATS#journal-export-format</p>
