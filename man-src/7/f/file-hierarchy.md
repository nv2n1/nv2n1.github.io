---
title: "file-hierarchy(7)"
name: "file-hierarchy"
section: "7"
letter: "f"
url: "/docs/linux/man/7-file-hierarchy/"
description: "file-hierarchy – systemd file system hierarchy requirements"
---

<p>file-hierarchy – systemd file system hierarchy requirements</p> <h2>DESCRIPTION</h2>
<p>Operating systems using the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) system and service manager are organized based on a file system hierarchy inspired by UNIX, as described in <b>UAPI.9 Linux File System Hierarchy</b>[1]. Additional requirements on <i>when</i> given parts of the hierarchy must be available during boot are listed in <b>Mount Requirements</b>[2].</p>
<p>Many of the paths described here can be queried with the <b><a href="/docs/linux/man/1-systemd-path/">systemd-path</a></b>(1) tool.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-hier/">hier</a></b>(7)</p>
<p><b>File System Hierarchy</b>[3]</p>
<p><b>XDG Base Directory Specification</b>[4]</p>
<p><b>XDG User Directories</b>[5]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.9 Linux File System Hierarchy</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/linux_file_system_hierarchy/</p>
<dl> 
<dt> 2.</dt> 
<dd>Mount Requirements</dd>
</dl>
<p>https://systemd.io/MOUNT_REQUIREMENTS/</p>
<dl> 
<dt> 3.</dt> 
<dd>File System Hierarchy</dd>
</dl>
<p>http://refspecs.linuxfoundation.org/FHS_3.0/fhs-3.0.html</p>
<dl> 
<dt> 4.</dt> 
<dd>XDG Base Directory Specification</dd>
</dl>
<p>https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html</p>
<dl> 
<dt> 5.</dt> 
<dd>XDG User Directories</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/xdg-user-dirs</p>
