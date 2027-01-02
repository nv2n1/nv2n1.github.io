---
title: "ftpls(1)"
name: "ftpls"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftpls/"
description: "ftpls – generate a ftp directory listing."
---

<p>ftpls – generate a ftp directory listing.</p>
 <h2>SYNOPSIS</h2>
<p>ftpls [options] host[:port] [remotedir]</p><pre><code>   or: ftpls [options] URL</code></pre><h2>DESCRIPTION</h2>
<p>ftpls generates a listing of files and directories in a FTP directory. By default it prints a human readable ascii output, but may also create HTML and machine parsable output.</p> <h2>OPTIONS</h2> <h3>Connect / login / username / password options:</h3>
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
</dl> <h3>Operational options:</h3>
<dl> 
<dt>--interactive</dt> 
<dd>Read directories from stdin. <br/> This option tells ftpls to ignore any directories given on the command line, and to read the directories to list from the standard input, reading one directory per line.ftpls will print an END-OF-COPY line after each operation. Do not use this option together with --html. <br/> This option was added in version 0.3.6 and will be removed in future versions, unless someone objects.</dd> 
<dt>-T, --timeout=SECONDS</dt> 
<dd>Timeout to use for network read/write. <br/> The default is 30 seconds and is usually sufficient. <br/> This option was added in version 0.3.8.</dd> 
<dt>-R, --recursive</dt> 
<dd>Do recursive listing. <br/> This option makes ftpls descend through the directory hierarchy and list all the directories and files it files. A top level directories content will be printed completely before the sub directories will be traversed.</dd> 
<dt>--raw</dt> 
<dd>Raw output in original format. <br/> This will preserve the original format and sort order.</dd> 
<dt>--max-depth=ARG</dt> 
<dd>Descend at most LEVEL directories. <br/> <pre>  0 means `do not enter sub directories at all',
  1 means `enter sub-directories, but not their sub-directories'.
    </pre> The default is 2^32-1 meaning `enter all'. <br/> This option enables the --recursive option.</dd>
</dl> <h3>Sorting options:</h3>
<dl> 
<dt>-a, --alpha</dt> 
<dd>sort alphabetical.</dd> 
<dt>-z, --omega</dt> 
<dd>sort reverse alphabetical.</dd> 
<dt>-n, --newest</dt> 
<dd>sort youngest first.</dd> 
<dt>-o, --oldest</dt> 
<dd>sort oldest first.</dd> 
<dt>-s, --shortest</dt> 
<dd>sort shortest first.</dd> 
<dt>-l, --longest</dt> 
<dd>sort longest first.</dd>
</dl> <h3>Output options:</h3>
<dl> 
<dt>-h, --html</dt> 
<dd>OBSOLETE: Create HTML index. <br/> This option is no longer supported.</dd> 
<dt>-m, --machine</dt> 
<dd>Create machine parsable output.</dd> 
<dt>-t, --title=TEXT</dt> 
<dd>Title text to use on the HTML output.</dd> 
<dt>-U, --urlprefix=URL</dt> 
<dd><i>URL</i>-Prefix to use in listings. <br/> If this option is not given then an <i>URL</i> given on the command line will be used instead, and if this has not been given an <i>URL</i> will be created from host, port and directory given on the command line.</dd> 
<dt>--print-dir</dt> 
<dd>Print sub directory names. <br/> This option makes ftpls print the name of a directory before it lists it's content. Note that the name of the top level directory of each listing will not be printed. This option is meant to be used together with --raw, and will not create useful output together with --html.</dd>
</dl> <h3>Workaround options:</h3>
<dl> 
<dt>--ascii-listings</dt> 
<dd>Do directory listings in ASCII mode. <br/> Use this option if the FTP server is unable to correctly list directories in binary mode, for example, if you see a message like this (usually on one line): <br/> `fatal: received unwanted answer to LIST: 426 Data connection: Illegal seek.' <br/> This option was added in version 0.5.2.</dd> 
<dt>-L, --list-options=OPTS</dt> 
<dd>Add <i>OPTS</i> to LIST command. <br/> This allows to pass arbitrary options to the FTP servers LIST command. Note that ftpcopy does not cope well with recursive directory listings. <br/> This option was added in version 0.3.0.</dd> 
<dt>--allow-pasv-ip=IP4</dt> 
<dd>Allow data connections to the address <i>IP4</i>. <br/> Normally ftpls only accepts data connections to the IP addresses it received as an answer to the DNS request, or the IP address in the URL. Sometimes this is not enough, especially when NAT or masquerading are active. ftpcopy then prints an error message `illegal redirect by FTP server'. With this option, which may be given more than once, you can add additional addresses to the internal list of allowed data connection targets. <i>IP4</i> has to be an IPv4 address or a list of IPv4 addresses, separated by commas. <br/> The environment variable FTPCOPY_ALLOW_PASV_IP serves the same purpose. <br/> Note: Do not use this option without thinking: FTP redirects may be used to launch denial of service attacks against innocent targets. <br/> This option was added in version 0.6.1.</dd> 
<dt>--force-select</dt> 
<dd>Use select, not poll. <br/> Do not use the poll() system call even if it's available, but use select() instead. This allows the program to be used together with runsocks from the socks5 reference implementation. <br/> Please note that you will need a directly reachable name server anyway, as the DNS library in use does not support SOCKS (you can always use IP addresses). <br/> This option was added in version 0.3.8.</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>--examples</dt> 
<dd>Show usage examples.</dd> 
<dt>--see-also</dt> 
<dd>Where to find related information.</dd> 
<dt>--version</dt> 
<dd>Show version: ftpls (ftpcopy) 0.6.7.</dd> 
<dt>--help</dt> 
<dd>Show a list of options or the long help on one. <br/> The use with an argument shows the long help text <br/> of that option, without an argument it will list <br/> all options.</dd> 
<dt>--longhelp</dt> 
<dd>Show longer help texts for all or one option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate a HTML index page:</p>
<pre>  ftpls \
  --html --title 'CVS tree index by date' \
  --urlprefix ftp://ftp.ohse.de/uwe/cvs-trees/  \
  --newest \
  ftp://serak.ohse.de/uwe/cvs-trees \
  &gt; SOMEWHERE/cvs-trees/index-by-date.html</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Uwe Ohse.</p>
<p>The software comes with NO WARRANTY, to the extent permitted by law.</p>
<p>This package is published unter the terms of the GNU General Public License version 2. Later versions of the GPL may or may not apply, see http://www.ohse.de/uwe/licenses/</p> <h2>AUTHOR</h2>
<p>Uwe Ohse, &lt;uwe@ohse.de&gt;.</p> <h2>MORE INFORMATION</h2>
<p>Please report bugs to &lt;ftpcopy@lists.ohse.de&gt;</p> <h2>SEE ALSO</h2>
<p>ftpcopy(1) creates and maintains ftp mirrors.</p>
<p>The ftpcopy package has a mailing list. Send an empty mail to &lt;ftpcopy-subscribe@lists.ohse.de&gt; to subscribe to it.</p>
<p>The ftpcopy homepage is at</p>
<pre>  http://www.ohse.de/uwe/ftpcopy.html</pre>
