---
title: "borg2-webdav(1)"
name: "borg2-webdav"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-webdav/"
description: "borg-webdav – Serve archive contents via a read-only WebDAV / HTTP server on localhost."
---

<p>borg-webdav - Serve archive contents via a read-only WebDAV / HTTP server on localhost.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] webdav [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command serves the contents of the selected archives via a read-only WebDAV / HTTP server, so the archive contents can be:</p> <ul> <li>browsed and downloaded with a web browser,</li> <li>mounted as a read-only network file system, using the WebDAV client built into most operating systems and file managers.</li>
</ul><p>Mounting examples:</p> <ul> <li>Windows Explorer: &quot;Map network drive&quot; -&gt; <b>http://localhost:8000/</b> (or on the command line: <b>net use Z: http://localhost:8000/</b>).</li> <li>macOS Finder: &quot;Go &gt; Connect to Server&quot; (Cmd-K) -&gt; <b>http://localhost:8000</b>.</li> <li>GNOME Files / KDE Dolphin: open <b>dav://localhost:8000/</b>.</li> <li>Linux kernel mount: <b>mount -t davfs http://localhost:8000/ /mnt/point</b> (needs the davfs2 package).</li>
</ul><p>The server listens on localhost (127.0.0.1) only and offers no authentication and no encryption - anything that can connect to localhost TCP ports on the machine can read the served archive contents.</p>
<p>The top level lists the selected archives (use the archive filter options to select fewer archives), named as for <b>borg mount</b> (see the <b>BORG_MOUNT_ARCHIVE_DIR_FORMAT</b> environment variable there); below that, the archive contents can be browsed like a directory tree. The directory tree of an archive is built in memory when it is first entered, so expect some delay for big archives.</p>
<p>Any directory can be downloaded as a tar archive by appending <b>?tar</b> to its URL (the web browser listings show a download icon next to the heading for this). Unlike a plain file download, the tar preserves POSIX metadata (owner, group, mode, sub-second timestamps, symlinks, special files, xattrs, ACLs), so it is the metadata- lossless way to restore a whole directory tree over this server. It is a PAX format tarball, streamed uncompressed.</p>
<p>Notes:</p> <ul> <li>Plain (non-tar) file downloads do not preserve any POSIX metadata (owner, group, mode, timestamps, xattrs, ACLs). Use the <b>?tar</b> download above, or <b>borg extract</b> / <b>borg export-tar</b>, for full-fidelity restores.</li> <li>Symbolic links and special files (devices, fifos, sockets) are shown in the web browser listings, but are neither followed nor downloadable individually, and they are not visible in WebDAV-mounted directories (WebDAV has no concept of them). They are, however, included in <b>?tar</b> downloads.</li> <li>Damaged files (with chunks missing in the repository) cause the download connection to be aborted - the server never silently serves corrupted file content.</li> <li>The Windows WebDAV client limits file downloads to about 47 MiB by default (<b>FileSizeLimitInBytes</b> registry value) - use a web browser or another WebDAV client to download bigger files.</li>
</ul><p>Recently used file content chunks are kept decrypted in an in-memory cache, so that the many small, sequential range requests a mounted file system does for a big file do not re-fetch and re-decrypt the same chunk over and over. As for <b>borg mount</b>, the <b>BORG_MOUNT_DATA_CACHE_ENTRIES</b> environment variable sets the number of cached chunks (default: number of CPUs); additional memory usage can be up to the chunk size times this number.</p>
<p>Unless the <b>--foreground</b> option is given, the command daemonizes and runs in the background until it is stopped by sending it a signal (e.g. <b>kill</b> sends SIGTERM), which shuts the server down and releases the repository lock. In the foreground, ^C / SIGINT stops it. Daemonizing is not available on Windows, so the command always stays in the foreground there.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>-f<i>,</i><b> --foreground</b></b></dt> 
<dd>stay in foreground, do not daemonize</dd> 
<dt><b>--port</b><i> PORT</i></dt> 
<dd>TCP port to listen on (on localhost); default: 8000</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-a</b><i> PATTERN,<b></b></i><b><b> --match-archives</b></b><i><b> PATTERN</b></i></dt> 
<dd>only consider archives matching all patterns. See &quot;borg help match-archives&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id, tags, host, user; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider the first N archives after other filters are applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider the last N archives after other filters are applied</dd> 
<dt><b>--oldest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the oldest archive's timestamp and (oldest + TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the newest archive's timestamp and (newest - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--older</b><i> TIMESPAN</i></dt> 
<dd>consider archives older than (now - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newer</b><i> TIMESPAN</i></dt> 
<dd>consider archives newer than (now - TIMESPAN), e.g., 7d or 12m.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Serve all archives of the repository on http://127.0.0.1:8000/,
# then browse and download files with a web browser.
$ borg webdav
# Serve only one archive on a different port.
$ borg webdav --port 8123 --match-archives my-archive
</pre>
<h3>Client notes and known issues</h3>
<p>WebDAV's rough edges are almost all on the client side, and a <i>read-only</i> server (like this one) hits a specific subset of them. A plain web browser avoids most of these - the notes below matter mainly when <i>mounting</i> the server as a file system.</p>
<p><b>Windows Explorer</b> (the &quot;WebClient&quot; / mini-redirector)</p> <ul> <li>Downloads are limited to about 50 MB by default (the <b>FileSizeLimitInBytes</b> registry value). Bigger files fail when copied from a mapped drive - use a web browser (including for the <b>?tar</b> directory download) or another WebDAV client.</li> <li>The <b>WebClient</b> service must be running for <b>net use</b> / &quot;Map network drive&quot; to work; if it is stopped, mounting silently fails.</li>
</ul><p><b>macOS Finder</b> (<b>mount_webdav</b> / WebDAVFS)</p> <ul> <li>Finder tries to write <b>.DS_Store</b>, <b>._*</b> (AppleDouble) and <b>.Trash</b> files into every folder it opens. On this read-only server those writes are rejected (the file system is read-only); Finder tolerates it but may occasionally show a spurious &quot;operation could not be completed&quot; dialog. This is harmless.</li> <li>WebDAVFS caches directory listings; a stale view usually clears on unmount and remount.</li>
</ul><p><b>Linux davfs2</b></p> <ul> <li>davfs2 uses WebDAV locking by default and will try to LOCK files it opens, which a read-only server rejects. Set <b>use_locks 0</b> in <b>davfs2.conf</b> (or the per-mount config) to avoid the failed lock attempts. davfs2 also caches whole files in a local cache directory.</li> <li>The GNOME (gvfs) and KDE (KIO) DAV backends work without such tweaks.</li>
</ul><p><b>Protocol-level (any client)</b></p> <ul> <li><b>PROPFIND</b> with <b>Depth: infinity</b> (a recursive enumeration that can be very expensive) is refused with <b>403</b>, as permitted by RFC 4918. Well-behaved clients use <b>Depth: 0</b> or <b>1</b>.</li> <li>Collections must be addressed with a trailing slash; a request for <b>/dir</b> is redirected to <b>/dir/</b>.</li> <li>Symbolic links and special files (devices, fifos, sockets) have no representation in WebDAV, so they are not visible in a mounted file system. They are shown in the web browser listings and are included in <b>?tar</b> downloads.</li> <li>WebDAV transfers file contents plus modification time and size, but no owner, group, mode, xattrs or ACLs. Use the <b>?tar</b> directory download (or <b>borg extract</b> / <b>borg export-tar</b>) when you need a full-fidelity restore.</li>
</ul><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
