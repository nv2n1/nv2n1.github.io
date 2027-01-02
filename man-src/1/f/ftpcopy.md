---
title: "ftpcopy(1)"
name: "ftpcopy"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftpcopy/"
description: "ftpcopy – create and maintain a ftp mirror."
---

<p>ftpcopy – create and maintain a ftp mirror.</p>
 <h2>SYNOPSIS</h2>
<p>ftpcopy [options] host[:port] remotedir [localdir]</p><pre><code>   or: ftpcopy [options] ftp://host[:port]/remotedir [localdir]</code></pre><h2>DESCRIPTION</h2>
<p>ftpcopy copies a FTP site recursivly. It afterwards deletes all files in the local directory tree which were not found on the remote site.</p>
<p>local-directory defaults to `.' - the current working directory - if the --no-delete option is used. local-directory is not needed if the --interactive option is used. Otherwise you must provide a local-directory argument.</p> <h2>OPTIONS</h2> <h3>Connect / login / username / password options:</h3>
<dl> 
<dt>-u, --user=NAME</dt> 
<dd>Use <i>NAME</i> to login on the ftp server. <br/> The default is `anonymous'. Use an empty name to force the program to not log in.</dd> 
<dt>-p, --pass=PASSWORD</dt> 
<dd>Use PASS as password to login on the ftp server. <br/> The default is `anonymous@invalid.example'. If an empty password is given the programm will not send a password to the server.</dd> 
<dt>--account=ACCOUNT</dt> 
<dd>Send <i>ACCOUNT</i> as account name during login phase. <br/> Note: this is _not_ the user name, but the name of what could be called a subaccount implemented by a few servers. If you don't understand what it means you have a good chance to never need this option anyway. If you think you need it please try the --user option first.</dd> 
<dt>--tries=ARG</dt> 
<dd>Number of tries to connect and log in. <br/> The default is 1, meaning that the program will give up after the first error. <br/> This option was added in version 0.3.0.</dd> 
<dt>--data-connect-retries=ARG</dt> 
<dd>Number of tries to connect to data port. <br/> The program will try to reach the data port (for retrieval of listings or data) that many times and will give up after that many errors in a row. The default is 5, meaning that the program will give up after the fifth error. <br/> This option was added in version 0.6.6. The old behaviour was to give up after the first error.</dd> 
<dt>--login-sleep=ARG</dt> 
<dd>Seconds to sleep after a failed login. <br/> More precisely: the program will fall to sleep for this many seconds after a try to connect or login has failed. The default is 5. A 0 is treated as 1, and abuse, especially together with --tries, is likely to annory the servers adminstrators. <br/> This option was added in version 0.4.5.</dd> 
<dt>-4, --v4</dt> 
<dd>Only use IPv4, even if v6 is available. <br/> This option effectively disallows the use of IPv6, except for DNS queries. <br/> It was added in version 0.6.0.</dd> 
<dt>-6, --v6</dt> 
<dd>Only use IPv6, even if v4 is available. <br/> This option effectively disallows the use of IPv4, except for DNS queries. <br/> It was added in version 0.6.0.</dd>
</dl> <h3>Verbosity options:</h3>
<dl> 
<dt>-l, --loglevel=ARG</dt> 
<dd>Controls the amount of logging done. <br/> <pre>  0: nothing except warnings and error messages.
  1: downloads and deletes (this is the default).
  2: links/symlinks created, files we already got.
  3: useless stuff.
    </pre> </dd> 
<dt>--bps</dt> 
<dd>Log transfer rates. <br/> This option causes ftpcopy to log byte / kilobyte / megabyte per second information after successful transfers. <br/> This option was added in version 0.3.9.</dd> 
<dt>--progress</dt> 
<dd>Report progress to stderr. <br/> This will print a report of the download every second: a short form of the file name, the bytes got and expected and the percentage received. <br/> This option was added in version 0.6.0.</dd>
</dl> <h3>File selection options:</h3>
<dl> 
<dt>-m, --max-days=DAYS</dt> 
<dd>Download only files modified in the last <i>DAYS</i>. <br/> Locally existing copies of the not downloaded files will be kept. The default is not to restrict the age of files.</dd> 
<dt>--max-size=MAXBYTES</dt> 
<dd>Download only files up to <i>MAXBYTES</i> length. <br/> Locally existing copies of overlong files will be deleted during the clean-up step. The default is not to restrict the file size. <br/> This option was added in version 0.5.1.</dd> 
<dt>-x, --exclude=WILDCARD</dt> 
<dd>Exclude paths matching <i>WILDCARD</i>. <br/> If <i>WILDCARD</i> matches the full path of the remote file then the file will not be downloaded. <i>WILDCARD</i> is a shell style wildcard expression, not a regular expression like those of grep. You can repeat this option as often as you want, and you can intermix it with the --include option. <br/> If both includes and excludes are used then the last matching one will be honored. The list starts with an implicit '--include *'. <br/> If the --tolower option is used together with --exclude or --include then the in/exclude patterns have to be written in lower case. <br/> This option was added in version 0.3.0.</dd> 
<dt>-i, --include=WILDCARD</dt> 
<dd>Include paths matching <i>WILDCARD</i>. <br/> This is the opposite of the --exclude option. <br/> It was added in version 0.3.0.</dd> 
<dt>-X, --in-exclude-file=FILE</dt> 
<dd>Read in/exclude patterns from <i>FILE</i>. <br/> The include and exclude patterns are read from a file. If the first character of a line is a '+' the remainder of the line is treated as an argument of a --include optiona and if it is a '-' it is treated as an argument to a --exclude option. Lines starting with a '#' are ignored. <br/> <i>FILE</i> will be read after any --include and --exclude options given on the command line have been read. <br/> This option was added in version 0.6.6.</dd> 
<dt>--ignore-size</dt> 
<dd>Ignore file size. <br/> Do not compare file sizes when checking the remote file has to be downloaded. <br/> This option was added in version 0.4.4.</dd> 
<dt>--ignore-time</dt> 
<dd>Ignore modification times. <br/> Do not compare file modification times when checking the remote file has to be downloaded. This option may be combined with --ignore-size, in which case a file will never be downloaded regardless of changes in file size or modification time. In other words: ftpcopy will not download any updates. <br/> This option was added in version 0.4.4.</dd> 
<dt>--max-depth=ARG</dt> 
<dd>Descend at most LEVEL directories. <br/> <pre>  0 means `do not enter sub directories at all',
  1 means `enter sub-directories, but not their sub-directories'.
    </pre> The default is 2^32-1 meaning `enter all'.</dd>
</dl> <h3>Deletion options:</h3>
<dl> 
<dt>-n, --no-delete</dt> 
<dd>Do not delete files. <br/> This influences the cleanup step when getting rid of things the server doesn't have anymore. It does not stop ftpcopy from deleting files when it detects something in it's way during a download.</dd> 
<dt>-M, --max-deletes=COUNT</dt> 
<dd>Do not delete more then <i>COUNT</i> files. <br/> This option may be useful to limit the impact of a tempoary loss of files on the server. This only influences the cleanup step and does not stop ftpcopy to delete files in it's way during a download. The default is 0, meaning unlimited. <br/> This option was added in version 0.4.5.</dd>
</dl> <h3>Operational options:</h3>
<dl> 
<dt>-d, --directories-only</dt> 
<dd>Only create the directory hierarchie. <br/> Do not download files. Any file in the tree will be deleted unless the -n option is also given. <br/> This option will be removed in future versions, unless someone objects.</dd> 
<dt>--dry-run</dt> 
<dd>Don't do anything. <br/> ftpcopy will only show what would be done. <br/> This option was added in version 0.3.6.</dd> 
<dt>-T, --timeout=SECONDS</dt> 
<dd>Timeout to use for network read/write. <br/> The default is 30 seconds and is usually sufficient. <br/> This option was added in version 0.3.8.</dd> 
<dt>--rate-limit=BYTES_PER_SECOND</dt> 
<dd>Limit file download speed. <br/> Limit the transfer rate of file downloads to about that many bytes per seconds. The implementation is crude and simple, by sleeping up to one second between network reads, and therefore does not even try to limit the rate exactly to that number. On the other hand it usually works and is unlikely to break things by causing timeouts. <br/> The default is unlimited. <br/> This option was added in version 0.4.7.</dd> 
<dt>--interactive</dt> 
<dd>Read directories from stdin. <br/> This option tells ftpcopy to ignore any directories given on the command line, and to read commands from the standard input. Each command consists of two lines, the first being a directory on the remote server, and the second a local directory. ftpcopy will print an END-OF-COPY line after each operation. <br/> This option was added in version 0.3.6 and will be removed in future versions, unless someone objects.</dd>
</dl> <h3>Workaround options:</h3>
<dl> 
<dt>--ascii-listings</dt> 
<dd>Do directory listings in ASCII mode. <br/> Use this option if the FTP server is unable to correctly list directories in binary mode, for example, if you see a message like this (usually on one line): <br/> `fatal: received unwanted answer to LIST: 426 Data connection: Illegal seek.' <br/> This option was added in version 0.5.2.</dd> 
<dt>-L, --list-options=OPTS</dt> 
<dd>Add <i>OPTS</i> to LIST command. <br/> This allows to pass arbitrary options to the FTP servers LIST command. Note that ftpcopy does not cope well with recursive directory listings. <br/> This option was added in version 0.3.0.</dd> 
<dt>-s, --symlink-hack</dt> 
<dd>Deal with symbolic links. <br/> This is only useful to mirror sites which create listings through /bin/ls, and will fail if a file name in a link contains a ` -&gt; ' sequence.</dd> 
<dt>--force-select</dt> 
<dd>Use select, not poll. <br/> Do not use the poll() system call even if it's available, but use select() instead. This allows the program to be used together with runsocks from the socks5 reference implementation. <br/> Please note that you will need a directly reachable name server anyway, as the DNS library in use does not support SOCKS (you can always use IP addresses). <br/> This option was added in version 0.3.8.</dd> 
<dt>--mdtm</dt> 
<dd>Use the MDTM command to get the remote time. <br/> The default is to take the times from the directory listings. This doesn't work if the server implements an inferior listing format (most do) and doesn't send time stamps in universal coordinated time (UTC). The damage caused by this is limited to file time stamps being wrong by a few hours. <br/> This option makes ftpcopy send a MDTM command for any file it might want to download. The drawback is that this eats performance: ftpcopy usually sends just one command for a complete directory its traverses. With the --mdtm option it has to send an additional command for any file. <br/> This option was added in version 0.3.10.</dd> 
<dt>--allow-pasv-ip=IP4</dt> 
<dd>Allow data connections to the address <i>IP4</i>. <br/> Normally ftpls only accepts data connections to the IP addresses it received as an answer to the DNS request, or the IP address in the URL. Sometimes this is not enough, especially when NAT or masquerading are active. ftpcopy then prints an error message `illegal redirect by FTP server'. With this option, which may be given more than once, you can add additional addresses to the internal list of allowed data connection targets. <i>IP4</i> has to be an IPv4 address or a list of IPv4 addresses, separated by commas. <br/> The environment variable FTPCOPY_ALLOW_PASV_IP serves the same purpose. <br/> Note: Do not use this option without thinking: FTP redirects may be used to launch denial of service attacks against innocent targets. <br/> This option was added in version 0.6.1.</dd> 
<dt>--no-resume</dt> 
<dd>Do not try to resume downloads. <br/> The REST command, needed to resume a failed <br/> download, is badly specified and likely to be misinterpreted and -implemented. Use this option in case of trouble. <br/> This option was added in version 0.6.0.</dd> 
<dt>--tolower</dt> 
<dd>Change all local file names to lowercase. <br/> Use this only if you are absolutely sure that the remote side does not contain any files or directories whose lower cased names collide with each other. Otherwise this option will waste bandwidth. <br/> If this option is used together with the --exclude or --include options then the in/exclude patterns have to be written in lower case. <br/> This option was added in version 0.3.8.</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>--include-exclude-help</dt> 
<dd>How --include and --exclude work.</dd> 
<dt>--examples</dt> 
<dd>Show usage examples.</dd> 
<dt>--see-also</dt> 
<dd>Where to find related information.</dd> 
<dt>--version</dt> 
<dd>Show version: ftpcopy (ftpcopy) 0.6.7.</dd> 
<dt>--help</dt> 
<dd>Show a list of options or the long help on one. <br/> The use with an argument shows the long help text <br/> of that option, without an argument it will list <br/> all options.</dd> 
<dt>--longhelp</dt> 
<dd>Show longer help texts for all or one option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>mirror cr.yp.to:</p>
<pre>  ftpcopy  \
  --exclude '*.cdb'  \
  --exclude '*software/precompiled*' \
  cr.yp.to / /private/file/0/mirror/cr.yp.to</pre>
<p>This means:</p>
<pre>  * i'm not interested in .cdb files.
  * precompiled stuff is also not downloaded.
  * the host to connect to is cr.yp.to.
  * the remote directory is /, and
  * and /private/file/0/mirror/cr.yp.to is the local directory.</pre> <h2>IN/EXCLUDE</h2>
<p>In- and exclude lists are internally mixed together, keeping the order in which they were given. The list starts with an implicit `include *'. ftpcopy honors the last match.</p>
<p>The wildcard matching is done against the full remote path of the file. The `/' character has no special meaning for the matching and is treated like any other.</p>
<p>Note: you have to include top level directories of files or directories you want to include. Something like this will NOT work:</p>
<pre>    --exclude '*' --include '/w/h/e/r/e/file.c'</pre><p>You need to include /w, /w/h and so on.</p><h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Uwe Ohse.</p>
<p>The software comes with NO WARRANTY, to the extent permitted by law.</p>
<p>This package is published unter the terms of the GNU General Public License version 2. Later versions of the GPL may or may not apply, see http://www.ohse.de/uwe/licenses/</p> <h2>AUTHOR</h2>
<p>Uwe Ohse, &lt;uwe@ohse.de&gt;.</p> <h2>MORE INFORMATION</h2>
<p>Please report bugs to &lt;ftpcopy@lists.ohse.de&gt;</p> <h2>SEE ALSO</h2>
<p>ftpls(1) lists ftp directories. ftpcp(1) is a frontend for ftpcopy.</p>
<p>The ftpcopy package has a mailing list. Send an empty mail to &lt;ftpcopy-subscribe@lists.ohse.de&gt; to subscribe to it.</p>
<p>The ftpcopy homepage is at</p>
<pre>  http://www.ohse.de/uwe/ftpcopy.html</pre>
