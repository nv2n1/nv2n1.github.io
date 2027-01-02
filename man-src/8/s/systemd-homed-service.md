---
title: "systemd-homed.service(8)"
name: "systemd-homed-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-homed-service/"
description: "systemd-homed.service, systemd-homed – Home Area/User Account Manager"
---

<p>systemd-homed.service, systemd-homed – Home Area/User Account Manager</p> <h2>SYNOPSIS</h2>
<p>systemd-homed.service</p><p>/usr/lib/systemd/systemd-homed</p><h2>DESCRIPTION</h2>
<p><b>systemd-homed</b> is a system service that may be used to create, remove, change or inspect home areas (directories and network mounts and real or loopback block devices with a filesystem, optionally encrypted).</p>
<p>Most of <b>systemd-homed</b>'s functionality is accessible through the <b>homectl</b>(1) command.</p>
<p>See the <b>Home Directories</b>[1] documentation for details about the format and design of home areas managed by systemd-homed.service.</p>
<p>Each home directory managed by systemd-homed.service synthesizes a local user and group. These are made available to the system using the <b>User/Group Record Lookup API via Varlink</b>[2], and thus may be browsed with <b>userdbctl</b>(1).</p>
<p>systemd-homed.service also manages blob directories for each home directory it manages. See <b>User Record Blob Directories</b>[3] for more details.</p> <h2>KEY MANAGEMENT</h2>
<p>User records are cryptographically signed with a public/private key pair (the signature is part of the JSON record itself). For a user to be permitted to log in locally the public key matching the signature of their user record must be installed. For a user record to be modified locally the private key matching the signature must be installed locally, too. The keys are stored in the /var/lib/systemd/home/ directory:</p>
<p>/var/lib/systemd/home/local.private</p>
<p>The private key of the public/private key pair used for local records. Currently, only a single such key may be installed.</p><p>Added in version 246.</p> <p>/var/lib/systemd/home/local.public</p>
<p>The public key of the public/private key pair used for local records. Currently, only a single such key may be installed.</p><p>Added in version 246.</p> <p>/var/lib/systemd/home/*.public</p>
<p>Additional public keys. Any users whose user records are signed with any of these keys are permitted to log in locally. An arbitrary number of keys may be installed this way.</p><p>Added in version 246.</p> <p>All key files listed above are in PEM format.</p>
<p>In order to migrate a home directory from a host &quot;foobar&quot; to another host &quot;quux&quot; it is hence sufficient to copy /var/lib/systemd/home/local.public from the host &quot;foobar&quot; to &quot;quux&quot;, maybe calling the file on the destination /var/lib/systemd/home/foobar.public, reflecting the origin of the key. If the user record should be modifiable on &quot;quux&quot; the pair /var/lib/systemd/home/local.public and /var/lib/systemd/home/local.private need to be copied from &quot;foobar&quot; to &quot;quux&quot;, and placed under the identical paths there, as currently only a single private key is supported per host. Note of course that the latter means that user records generated/signed before the key pair is copied in, lose their validity.</p> <h2>SIGNALS</h2>
<p><b>SIGUSR1</b></p>
<p>Upon reception of the <b>SIGUSR1</b> process signal <b>systemd-homed</b> will reestablish its file watches on /home/ and rescan the directory for home directories.</p><p>Added in version 258.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>homed.conf</b>(5), <b>homectl</b>(1), <b>pam_systemd_home</b>(8), <b>userdbctl</b>(1), <b>org.freedesktop.home1</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Home Directories</dd>
</dl>
<p>https://systemd.io/HOME_DIRECTORY</p>
<dl> 
<dt> 2.</dt> 
<dd>User/Group Record Lookup API via Varlink</dd>
</dl>
<p>https://systemd.io/USER_GROUP_API</p>
<dl> 
<dt> 3.</dt> 
<dd>User Record Blob Directories</dd>
</dl>
<p>https://systemd.io/USER_RECORD_BLOB_DIRS</p>
