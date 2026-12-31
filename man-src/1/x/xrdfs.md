---

title: "xrdfs(1)"
name: "xrdfs"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrdfs/"
description: "xrdfs – xrootd file and directory meta-data utility"
---

<p>xrdfs – xrootd file and directory meta-data utility</p> <h2>SYNOPSIS</h2>
<pre><code>xrdfs [--no-cwd] host[:port] [command [args]]
command: help, chmod, ls, locate, mkdir, mv, stat, statvfs, query, rm, rmdir,
           truncate, prepare, cat, tail, spaceinfo</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xrdfs</b> utility executes meta-data oriented operations (e.g., ls, mv, rm, etc.) on one or more xrootd servers. Command help is available by invoking <b>xrdfs</b> with no command line options or parameters and then typing &quot;help&quot; in response to the input prompt.</p>
 <h2>OPTIONS</h2>
<p><b>--no-cwd</b></p>
<p>No CWD is being preset in interactive mode.</p> <h2>COMMANDS</h2>
<p><b>chmod</b> <i>path</i> <i>&lt;user&gt;&lt;group&gt;&lt;other&gt;</i></p>
<p>Modify permissions of the <i>path</i>. Permission string example: <i>rwxr-x--x</i></p><p><b>ls</b> <i>[-l]</i> <i>[-u]</i> <i>[-R]</i> <i>[-D]</i> <i>[-Z]</i> <i>[-C]</i> <i>[dirname]</i></p><p>Get directory listing.
<br/>
<i>-l</i> stat every entry and print long listing
<br/>
<i>-u</i> print paths as URLs
<br/>
<i>-R</i> list subdirectories recursively
<br/>
<i>-D</i> show duplicate entries
<br/>
<i>-Z</i> check if file is a ZIP archive and if yes list its content
<br/>
<i>-C</i> checksum every entry</p><p><b>locate</b> <i>[-n]</i> <i>[-r]</i> <i>[-d]</i> <i>[-m]</i> <i>[-i]</i> <i>[-p]</i> <i>&lt;path&gt;</i></p><p>Get the locations of the path.
<br/>
<i>-r</i> refresh, don't use cached locations
<br/>
<i>-n</i> make the server return the response immediately even though it may be incomplete
<br/>
<i>-d</i> do a recursive, deep locate in order to find data servers
<br/>
<i>-m</i> prefer host names to IP addresses
<br/>
<i>-i</i> ignore network dependencies (IPv6/IPv4)
<br/>
<i>-p</i> be passive: ignore tried/triedrc cgi opaque info</p>
<p><b>mkdir</b> <i>[-p] [-m&lt;user&gt;&lt;group&gt;&lt;other&gt;] &lt;dirname&gt;</i></p><p>Creates a directory/tree of directories.
<br/>
<i>-p</i> create the entire directory tree recursively
<br/>
<i>-m</i><b>&lt;user&gt;&lt;group&gt;&lt;other&gt;</b> permissions for newly created directories</p><p><b>mv</b> <i>&lt;path1&gt; &lt;path2&gt;</i></p><p>Move path1 to path2 locally on the same server.</p><p><b>stat</b> <i>&lt;path&gt;</i> <i>[&lt;paths&gt;]</i></p><p>Get info about the file(s) or directory(ies).
<br/>
<i>-q</i> <b>&lt;flags&gt;</b> Makes xrdfs return error code 55 to the shell if the requested flag combination is not present; flags may be combined together using '|' or '&amp;'
<br/>
Available flags: <b>XBitSet</b>, <b>IsDir</b>, <b>Other</b>, <b>Offline</b>, <b>POSCPending</b>, <b>IsReadable</b>, <b>IsWriteable</b>, <b>BackUpExists</b></p><p><b>statvfs</b> <i>&lt;path&gt;</i></p><p>Get info about a virtual file system.</p><p><b>query</b> <i>&lt;code&gt; &lt;params&gt;</i></p><p>Obtain server information. Query codes:
<br/>
<i>config</i> <b>&lt;what&gt;</b> Server configuration; &lt;what&gt; is one of the following:</p><p>bind_max - the maximum number of parallel streams
<br/>
chksum - the supported checksum
<br/>
pio_max - maximum number of parallel I/O requests
<br/>
readv_ior_max - maximum size of a readv element
<br/>
readv_iov_max - maximum number of readv entries
<br/>
tpc - support for third party copies
<br/>
wan_port - the port to use for wan copies
<br/>
wan_window - the wan_port window size
<br/>
window - the tcp window size
<br/>
cms - the status of the cmsd
<br/>
role - the role in a cluster
<br/>
sitename - the site name
<br/>
version - the version of the server
</p><p><i>checksumcancel</i> <b>&lt;path&gt;</b> File checksum cancellation
<br/>
<i>checksum</i> <b>&lt;path&gt;</b> File checksum
<br/>
<i>opaque</i> <b>&lt;arg&gt;</b> Implementation dependent
<br/>
<i>opaquefile</i> <b>&lt;arg&gt;</b> Implementation dependent
<br/>
<i>space</i> <b>&lt;space&gt;</b> Logical space stats
<br/>
<i>stats</i> <b>&lt;what&gt;</b> Server stats; &lt;what&gt; is a list of letters indicating information to be returned:</p><p>a - all statistics
<br/>
p - protocol statistics
<br/>
b - buffer usage statistics
<br/>
s - scheduling statistics
<br/>
d - device polling statistics
<br/>
u - usage statistics
<br/>
i - server identification
<br/>
z - synchronized statistics
<br/>
l - connection statistics
</p><p><i>xattr</i> <b>&lt;path&gt;</b> Extended attributes
<br/>
<i>prepare</i> <b>&lt;reqid&gt; [filenames]</b> Prepare request status</p>
<p><b>rm</b> <i>&lt;filename&gt;</i> <i>[&lt;filenames&gt;]</i></p><p>Remove a file.</p><p><b>rmdir</b> <i>&lt;dirname&gt;</i></p><p>Remove a directory.</p><p><b>truncate</b> <i>&lt;filename&gt; &lt;length&gt;</i></p><p>Truncate a file.</p><p><b>prepare</b> <i>[-c]</i> <i>[-f]</i> <i>[-s]</i> <i>[-w]</i> <i>[-e]</i> <i>[-p priority]</i> <i>[-a requestid]</i> <i>filenames</i></p><p>Prepare one or more files for access.
<br/>
<i>-c</i> co-locate staged files if possible
<br/>
<i>-f</i> refresh file access time even if the location is known
<br/>
<i>-s</i> stage the files to disk if they are not online
<br/>
<i>-w</i> when files will be accessed for modification
<br/>
<i>-p</i> priority of the request, 0 (lowest) - 3 (highest)
<br/>
<i>-a</i> abort the request
<br/>
<i>-e</i> evict the file from disk cache</p><p><b>cat</b> <i>[-o localfile]</i> <i>files</i></p><p>Print contents of one or mote files to stdout
<br/>
<i>-o</i> print to the specified local file</p><p><b>tail</b> <i>[-c bytes] [-f]</i> <i>file</i></p><p>Output last part of files to stdout.
<br/>
<i>-c</i> num_bytes out last num_bytes
<br/>
<i>-f</i> output appended data as file grows</p><p><b>spaceinfo</b> <i>path</i></p><p>Get space statistics for given path.</p><p><b>xattr</b> <i>&lt;path&gt; &lt;code&gt; &lt;params&gt;</i></p><p>Operation on extended attributes. Codes:
<br/>
<i>set</i> <b>&lt;attr&gt;</b> Set extended attribute;
<br/> &lt;attr&gt; is string of form name=value
<br/>
<i>get</i> <b>&lt;name&gt;</b> Get extended attribute.
<br/>
<i>del</i> <b>&lt;name&gt;</b> Delete extended attribute.
<br/>
<i>list</i> List extended attributes.</p> <h2>RETURN CODES</h2>
<p><b>50</b> : generic error (e.g. config, internal, data, OS)</p>
<p><b>51</b> : socket related error</p>
<p><b>52</b> : postmaster related error</p>
<p><b>53</b> : XRootD related error</p>
<p><b>54</b> : redirection error</p>
<p><b>55</b> : query response was negative (this is not an error)</p>
 <h2>NOTES</h2>
<p>For the list of available environment variables please refere to xrdcopy(1)</p>
 <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status.</p>
 <h2>LICENSE</h2>
<p>LGPL</p>
 <h2>SUPPORT LEVEL</h2>
<p>The <b>xrdfs</b> command is supported by the XRootD Collaboration. Contact information can be found at</p>
<p> <br/> https://xrootd.org/contact.html <br/>
</p>
