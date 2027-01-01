---
title: "systemd-journal-upload.service(8)"
name: "systemd-journal-upload-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-journal-upload-service/"
description: "systemd-journal-upload.service, systemd-journal-upload – Send journal messages over the network"
---

<p>systemd-journal-upload.service, systemd-journal-upload – Send journal messages over the network</p> <h2>SYNOPSIS</h2>
<p>systemd-journal-upload.service</p><p>/usr/lib/systemd/systemd-journal-upload [OPTIONS...] [-u/--url=URL] [SOURCES...]</p><h2>DESCRIPTION</h2>
<p><b>systemd-journal-upload</b> will upload journal entries to the URL specified with <b>--url=</b>. This program reads journal entries from one or more journal files, similarly to <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1). Unless limited by one of the options specified below, all journal entries accessible to the user the program is running as will be uploaded, and then the program will wait and send new entries as they become available.</p>
<p><b>systemd-journal-upload</b> transfers the raw content of journal file and uses HTTP as a transport protocol.</p>
<p>systemd-journal-upload.service is a system service that uses <b>systemd-journal-upload</b> to upload journal entries to a server. It uses the configuration in <b>journal-upload.conf</b>(5). At least the <i>URL=</i> option must be specified.</p> <h2>OPTIONS</h2>
<p><b>-u</b>, <b>--url=</b><b>[https://]</b><b></b><i>URL</i><b>[:</b><b></b><i>PORT</i><b>]</b>, <b>--url=</b><b>[http://]</b><b></b><i>URL</i><b>[:</b><b></b><i>PORT</i><b>]</b></p>
<p>Upload to the specified address. <i>URL</i> may specify either just the hostname or both the protocol and hostname. <b>https</b> is the default. The port number may be specified after a colon (&quot;:&quot;), otherwise <b>19532</b> will be used by default.</p><p>Added in version 239.</p> <p><b>--system</b>, <b>--user</b></p>
<p>Limit uploaded entries to entries from system services and the kernel, or to entries from services of current user. This has the same meaning as <b>--system</b> and <b>--user</b> options for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1). If neither is specified, all accessible entries are uploaded.</p><p>Added in version 239.</p> <p><b>-m</b>, <b>--merge</b></p>
<p>Upload entries interleaved from all available journals, including other machines. This has the same meaning as <b>--merge</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 239.</p> <p><b>--namespace=</b><b></b><i>NAMESPACE</i></p>
<p>Takes a journal namespace identifier string as argument. Upload entries from the specified journal namespace <i>NAMESPACE</i> instead of the default namespace. This has the same meaning as <b>--namespace=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 254.</p> <p><b>-D</b>, <b>--directory=</b><b></b><i>DIR</i></p>
<p>Takes a directory path as argument. Upload entries from the specified journal directory <i>DIR</i> instead of the default runtime and system journal paths. This has the same meaning as <b>--directory=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 239.</p> <p><b>--file=</b><b></b><i>GLOB</i></p>
<p>Takes a file glob as an argument. Upload entries from the specified journal files matching <i>GLOB</i> instead of the default runtime and system journal paths. May be specified multiple times, in which case files will be suitably interleaved. This has the same meaning as <b>--file=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 239.</p> <p><b>--cursor=</b></p>
<p>Upload entries from the location in the journal specified by the passed cursor. This has the same meaning as <b>--cursor=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 239.</p> <p><b>--after-cursor=</b></p>
<p>Upload entries from the location in the journal <i>after</i> the location specified by the this cursor. This has the same meaning as <b>--after-cursor=</b> option for <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 239.</p> <p><b>--save-state</b>[=<i>PATH</i>]</p>
<p>Upload entries from the location in the journal <i>after</i> the location specified by the cursor saved in file at <i>PATH</i> (/var/lib/systemd/journal-upload/state by default). After an entry is successfully uploaded, update this file with the cursor of that entry.</p><p>Added in version 239.</p> <p><b>--follow</b>[=<i>BOOL</i>]</p>
<p>If set to yes, then <b>systemd-journal-upload</b> waits for input.</p><p>Added in version 239.</p> <p><b>--key=</b></p>
<p>Takes a path to a SSL key file in PEM format, or <b>-</b>. If <b>-</b> is set, then client certificate authentication checking will be disabled. Defaults to /etc/ssl/private/journal-upload.pem.</p><p>Added in version 239.</p> <p><b>--cert=</b></p>
<p>Takes a path to a SSL certificate file in PEM format, or <b>-</b>. If <b>-</b> is set, then client certificate authentication checking will be disabled. Defaults to /etc/ssl/certs/journal-upload.pem.</p><p>Added in version 239.</p> <p><b>--trust=</b></p>
<p>Takes a path to a SSL CA certificate file in PEM format, or <b>-</b>/<b>all</b>. If <b>-</b>/<b>all</b> is set, then certificate checking will be disabled. Defaults to /etc/ssl/ca/trusted.pem.</p><p>Added in version 239.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned; otherwise, a non-zero failure code is returned.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Setting up certificates for authentication</b></p>
<p>Certificates signed by a trusted authority are used to verify that the server to which messages are uploaded is legitimate, and vice versa, that the client is trusted.</p>
<p>A suitable set of certificates can be generated with <b>openssl</b>. Note, 2048 bits of key length is minimally recommended to use for security reasons:</p>
 <pre>openssl req -newkey rsa:2048 -days 3650 -x509 -nodes \
      -out ca.pem -keyout ca.key -subj '/CN=Certificate authority/'
cat &gt;ca.conf &lt;&lt;EOF
[ ca ]
default_ca = this
[ this ]
new_certs_dir = .
certificate = ca.pem
database = ./index
private_key = ca.key
serial = ./serial
default_days = 3650
default_md = default
policy = policy_anything
[ policy_anything ]
countryName             = optional
stateOrProvinceName     = optional
localityName            = optional
organizationName        = optional
organizationalUnitName  = optional
commonName              = supplied
emailAddress            = optional
EOF
touch index
echo 0001 &gt;serial
SERVER=server
CLIENT=client
openssl req -newkey rsa:2048 -nodes -out $SERVER.csr -keyout $SERVER.key -subj &quot;/CN=$SERVER/&quot;
openssl ca -batch -config ca.conf -notext -in $SERVER.csr -out $SERVER.pem
openssl req -newkey rsa:2048 -nodes -out $CLIENT.csr -keyout $CLIENT.key -subj &quot;/CN=$CLIENT/&quot;
openssl ca -batch -config ca.conf -notext -in $CLIENT.csr -out $CLIENT.pem</pre> <p>Generated files ca.pem, server.pem, and server.key should be installed on server, and ca.pem, client.pem, and client.key on the client. The location of those files can be specified using <i>TrustedCertificateFile=</i>, <i>ServerCertificateFile=</i>, and <i>ServerKeyFile=</i> in /etc/systemd/journal-remote.conf and /etc/systemd/journal-upload.conf, respectively. The default locations can be queried by using <b>systemd-journal-remote --help</b> and <b>systemd-journal-upload --help</b>.</p> <h2>SEE ALSO</h2>
<p><b>journal-upload.conf</b>(5), <b>systemd-journal-remote.service</b>(8), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), <b><a href="/docs/linux/man/8-systemd-journal-gatewayd-service/">systemd-journal-gatewayd.service</a></b>(8)</p>
