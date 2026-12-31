---

title: "clamdscan(1)"
name: "clamdscan"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamdscan/"
description: "clamdscan – scan files and directories for viruses using Clam AntiVirus Daemon"
---

<p>clamdscan – scan files and directories for viruses using Clam AntiVirus Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>clamdscan [options] [file/directory]</code></pre><h2>DESCRIPTION</h2>
<p>clamdscan is a clamd client which may be used as a clamscan replacement. It accepts all the options implemented in clamscan but most of them will be ignored because its scanning abilities only depend on clamd.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be quiet - only output error messages.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write all messages (except for libclamav output) to the standard output (stdout).</dd> 
<dt><b>-c, --config-file=FILE</b></dt> 
<dd>Read clamd settings from FILE.</dd> 
<dt><b>-l FILE, --log=FILE</b></dt> 
<dd>Save the scan report to FILE.</dd> 
<dt><b>-f FILE, --file-list=FILE</b></dt> 
<dd>Scan files listed line by line in FILE.</dd> 
<dt><b>-p A[:I], --ping A[:I]</b></dt> 
<dd>Ping clamd up to [A] times at optional interval [I] until it responds.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Wait up to 30 seconds for clamd to start. Optionally use alongside ping to set attempts [A] and interval [I] to check clamd.</dd> 
<dt><b>-m, --multiscan</b></dt> 
<dd>Use multiscan mode. For local directory scans where the daemon opens paths directly, clamd attempts to scan directory contents in parallel using available threads. Single files are not affected. When this option is combined with --stream, with --fdpass on a local socket, or with a quarantine action, clamdscan walks the requested paths itself and submits individual file scans while still allowing clamd to process multiple files in parallel.</dd> 
<dt><b>-z, --allmatch</b></dt> 
<dd>After a match, continue scanning within the file for additional matches.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove infected files. <b>Be careful.</b></dd> 
<dt><b>--move=DIRECTORY</b></dt> 
<dd>Move infected files into DIRECTORY.</dd> 
<dt><b>--copy=DIRECTORY</b></dt> 
<dd>Copy infected files into DIRECTORY.</dd> 
<dt><b>--no-summary</b></dt> 
<dd>Do not display summary at the end of scanning.</dd> 
<dt><b>--reload</b></dt> 
<dd>Request clamd to reload virus database.</dd> 
<dt><b>-i, --infected</b></dt> 
<dd>Only print infected files</dd> 
<dt><b>--fdpass</b></dt> 
<dd>Open the file and pass the opened file descriptor to clamd. This is useful if clamd is running as a different user or if clamd sees a different filesystem tree. This is faster than streaming the file to clamd. Only available if connected to clamd via Unix/local socket.</dd> 
<dt><b>--stream</b></dt> 
<dd>Force clamdscan to send file contents to clamd instead of asking clamd to open file paths. This is generally not needed because clamdscan detects automatically if sending file contents is required. This option mostly exists for debugging and testing. In other local-socket cases, --fdpass is usually preferred.  </dd>
</dl> <h2>OPTION INTERACTIONS</h2>
<p>clamdscan behavior depends first on the socket type, and then on command-line options.</p>
<dl> 
<dt><b>Unix/local socket</b></dt> 
<dd>By default, clamdscan asks the local daemon to open the paths you provide. The daemon must be able to see those paths and have permission to read them.</dd>
</dl> <ul> <li>With --fdpass, clamdscan opens each file itself and passes the open file to the daemon. This is useful when the daemon runs as a different user or sees a different filesystem view. This option only works with a Unix/local socket and fd-passing support.</li> <li>With --stream, clamdscan sends file contents to the daemon instead of asking the daemon to open paths.</li> <li>With --multiscan, directory scans can use multiple daemon worker threads. If --stream, --fdpass, or a quarantine action is also used, clamdscan walks the requested paths itself and submits individual file scans while still allowing the daemon to process multiple files in parallel.</li> <li>--allmatch is only effective when clamdscan is asking the daemon to open paths directly and is not using --multiscan, --stream, or --fdpass.</li>
</ul> <dl> 
<dt><b>TCP socket</b></dt> 
<dd>When the daemon is remote, clamdscan sends file contents instead of local paths because client paths may not exist on the daemon host. When the daemon is local and clamdscan can determine that it is local, clamdscan may ask the daemon to open local paths directly.</dd>
</dl> <ul> <li>--stream forces clamdscan to send file contents, even when the daemon is local.</li> <li>--fdpass is not available over TCP. Use either --stream or --fdpass for a scan, based on the socket type and how the daemon can access the files.</li> <li>With --multiscan, local directory scans may use multiple daemon worker threads. Remote scans, --stream scans, and scans with quarantine actions are handled as individual file scans, while still allowing the daemon to process multiple files in parallel.</li> <li>--allmatch is only effective when clamdscan is asking a local daemon to open paths directly and is not using --multiscan or --stream.</li>
</ul> <dl> 
<dt><b>Option guidance</b></dt> 
<dd>--allmatch is not useful with --multiscan; use it only for scans where clamdscan is asking a local daemon to open paths directly. For quarantine, choose one action for a scan: --move, --copy, or --remove.</dd> 
<dt><b>Quarantine actions with multiscan</b></dt> 
<dd>Quarantine actions such as --move, --copy, and --remove are performed by clamdscan, not by clamd. For directory scans with quarantine actions enabled, clamdscan resolves the action path for each file before requesting the scan. When --multiscan is also enabled, clamdscan submits individual file scans so it can preserve the scan result to action-path association while still allowing clamd to process multiple files in parallel.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>(0) To scan a one file:</dt> 
<dd> <p><b>clamdscan file</b></p> </dd> 
<dt>(1) To scan a current working directory:</dt> 
<dd> <p><b>clamdscan</b></p> </dd> 
<dt>(2) To scan all files in /home:</dt> 
<dd> <p><b>clamdscan /home</b></p> </dd> 
<dt>(3) To scan a file when clamd is running as a different user:</dt> 
<dd> <p><b>clamdscan --fdpass ~/downloads</b></p> </dd> 
<dt>(4) To scan from standard input:</dt> 
<dd> <p><b>clamdscan - &lt; file_to_scan</b></p> <p><b>cat file_to_scan | clamdscan -</b></p> </dd>
</dl> <h2>RETURN CODES</h2>
<p>0 : No virus found.</p>
<dl> 
<dt>1 : Virus(es) found.</dt> 
 
<dt>2 : An error occurred.</dt> 

</dl> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/1-clamscan/">clamscan</a>(1)</p>
