---
title: "systemd-userdbd.service(8)"
name: "systemd-userdbd-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-userdbd-service/"
description: "systemd-userdbd.service, systemd-userdbd – JSON User/Group Record Query Multiplexer/NSS Compatibility"
---

<p>systemd-userdbd.service, systemd-userdbd – JSON User/Group Record Query Multiplexer/NSS Compatibility</p> <h2>SYNOPSIS</h2>
<p>systemd-userdbd.service</p><p>/usr/lib/systemd/systemd-userdbd</p><h2>DESCRIPTION</h2>
<p><b>systemd-userdbd</b> is a system service that multiplexes user/group lookups to all local services that provide JSON user/group record definitions to the system. In addition it synthesizes JSON user/group records from classic UNIX/glibc NSS user/group records in order to provide full backwards compatibility. It may also pick up statically defined JSON user/group records from files in /etc/userdb/, /run/userdb/, /run/host/userdb/ and /usr/lib/userdb/ with the &quot;.user&quot; or &quot;.group&quot; extension. For more details about the extensions read the <b><a href="/docs/linux/man/8-nss-systemd/">nss-systemd</a></b>(8) manpage.</p>
<p>Most of <b>systemd-userdbd</b>'s functionality is accessible through the <b>userdbctl</b>(1) command.</p>
<p>The user and group records this service provides access to follow the <b>JSON User Records</b>[1] and <b>JSON Group Record</b>[2] definitions. This service implements the <b>User/Group Record Lookup API via Varlink</b>[3], and multiplexes access other services implementing this API, too. It is thus both server and client of this API.</p>
<p>This service provides three distinct <b>Varlink</b>[4] services: <b>io.systemd.Multiplexer</b> provides a single, unified API for querying JSON user and group records. Internally it talks to all other user/group record services running on the system in parallel and forwards any information discovered. This simplifies clients substantially since they need to talk to a single service only instead of all of them in parallel. <b>io.systemd.NameServiceSwitch</b> provides compatibility with classic UNIX/glibc NSS user records, i.e. converts <b>struct passwd</b> and <b>struct group</b> records as acquired with APIs such as <b>getpwnam</b>(1) to JSON user/group records, thus hiding the differences between the services as much as possible. <b>io.systemd.DropIn</b> makes JSON user/group records from the aforementioned drop-in directories available.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-nss-systemd/">nss-systemd</a></b>(8), <b>userdbctl</b>(1), <b>systemd-homed.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>JSON User Records</dd>
</dl>
<p>https://systemd.io/USER_RECORD</p>
<dl> 
<dt> 2.</dt> 
<dd>JSON Group Record</dd>
</dl>
<p>https://systemd.io/GROUP_RECORD</p>
<dl> 
<dt> 3.</dt> 
<dd>User/Group Record Lookup API via Varlink</dd>
</dl>
<p>https://systemd.io/USER_GROUP_API</p>
<dl> 
<dt> 4.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
