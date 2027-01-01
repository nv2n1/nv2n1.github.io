---
title: "dbd(1)"
name: "dbd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbd/"
description: "dbd – CNID database maintenance utility"
---

<p>dbd – CNID database maintenance utility</p> <h2>Synopsis</h2>
<p>dbd [-cfFistuv] [volumepath]</p><p>dbd [-V]</p><h2>Description</h2>
<p><b>dbd</b> scans all file and directories of an AFP volume and updates the CNID database when discrepancies are found between the database and the filesystem. It must be run with appropriate permissions, i.e. as root.</p>
<p>When run with the <b>-f</b> parameter, it will completely wipe the existing volume table in the database and create a new one from scratch. This can be used for example to convert a volume from one CNID scheme to another.</p>
<p>Despite sharing a name with the <b>dbd</b> (Database Daemon) CNID backend module, this tool can be used with any CNID backend.</p> <h2>Options</h2>
<p><b>-c</b></p> <p>convert from <i>AppleDouble v2</i> to <i>Extended Attributes</i> filesystem metadata</p> <p><b>-f</b></p> <p>delete and recreate CNID database</p> <p><b>-F</b></p> <p>location of the <i>afp.conf</i> config file</p> <p><b>-i</b></p> <p>invalidate CNID hints stored in AppleDouble files, so existing database entries are used instead of stale AD hints; combine with <b>-f</b> to assign fresh CNIDs to all files and directories</p> <p><b>-s</b></p> <p>scan volume: treat the volume as read only and don’t perform any filesystem modifications</p> <p><b>-t</b></p> <p>show statistics while running</p> <p><b>-u</b></p> <p>username for use with AFP volumes using user variable $u</p> <p><b>-v</b></p> <p>verbose</p> <p><b>-V</b></p> <p>display version info</p> <h2>CNID usage</h2>
<p>The CNID backends maintains filename to ID mappings. If you change a filename outside <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8) (shell, samba), the CNID database will not reflect that change. Netatalk tries to recover from such inconsistencies as gracefully as possible.</p>
<p>For when you want to operate on a Netatalk volume outside of an AFP client without sacrificing the integrity of the CNID database, you can use the <b>nad</b>(1) tool which updates the CNID records while modifying files.</p> <h2>See also</h2>
<p>nad(1), <a href="/docs/linux/man/8-afpd/">afpd</a>(8), <a href="/docs/linux/man/8-cnid_dbd/">cnid_dbd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
