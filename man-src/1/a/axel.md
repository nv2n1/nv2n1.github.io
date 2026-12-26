---

title: "axel(1)"
name: "axel"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axel/"
description: "axel – light command line download accelerator"
---

<p><b>axel </b>- light command line download accelerator <b></b></p> <h2>SYNOPSIS</h2>
<pre><code> axel [OPTIONS] url1 [url2] [url...]</code></pre><h2>DESCRIPTION</h2>
<p>Axel is a program that downloads a file from a FTP or HTTP server through multiple connection. Each connection downloads its own part of the file.</p>
<p>Unlike most other programs, Axel downloads all the data directly to the destination file. It saves some time at the end because the program does not have to concatenate all the downloaded parts.</p>
<p>Axel supports HTTP, HTTPS, FTP and FTPS protocols.</p> <h2>OPTIONS</h2>
<p>One argument is required, the URL to the file you want to download. When downloading from FTP, the filename may contain wildcards and the program will try to resolve the full filename. Multiple mirror URLs to an identical file can be specified as well and the program will use all those URLs for the download.</p>
<p>Please note that the program does not check whether the files are equal.</p>
<p>Other options:</p>
<dl> 
<dt><b><b>--max-speed</b>=x, <b>-s</b> x</b></dt> 
<dd>Specify a speed (bytes per second) to try to keep the average speed around this speed. This is useful if you do not want the program to suck up all of your bandwidth.</dd> 
<dt><b><b>--num-connections</b>=x, <b>-n</b> x</b></dt> 
<dd>Specify an alternative number of connections.</dd> 
<dt><b><b>--max-redirect</b>=x</b></dt> 
<dd>Specify an alternative number of redirections to follow when connecting to the server (default is 20).</dd> 
<dt><b><b>--output</b>=x, <b>-o</b> x</b></dt> 
<dd>Downloaded data will be put in a local file with the same name, unless you specify a different name using this option. You can specify a directory as well, the program will append the filename.</dd> 
<dt><b><b>--search</b>[=x], <b>-S</b>[x]</b></dt> 
<dd>Axel can do a search for mirrors using the filesearching.com search engine. This search will be done if you use this option. You can specify how many different mirrors should be used for the download as well. The search for mirrors can be time-consuming because the program tests every server's speed, and it checks whether the file's still available.</dd> 
<dt><b><b>--ipv6</b>, <b>-6</b></b></dt> 
<dd>Use the IPv6 protocol only when connecting to the host.</dd> 
<dt><b><b>--ipv4</b>, <b>-4</b></b></dt> 
<dd>Use the IPv4 protocol only when connecting to the host.</dd> 
<dt><b><b>--no-proxy</b>, <b>-N</b></b></dt> 
<dd>Do not use any proxy server to download the file. Not possible when a transparent proxy is active somewhere, of course.</dd> 
<dt><b><b>--insecure</b>, <b>-k</b></b></dt> 
<dd>Do not verify the SSL certificate. Only use this if you are getting certificate errors and you are sure of the sites authenticity.</dd>
</dl>
<p><b>--no-clobber</b>, <b>-c</b> Skip download if a file with the same name already exists in the current folder and no state file is found.</p>
<dl> 
<dt><b><b>--verbose</b>, <b>-v</b></b></dt> 
<dd>Show more status messages. Use it more than once to see more details.</dd> 
<dt><b><b>--quiet</b>, <b>-q</b></b></dt> 
<dd>No output to stdout.</dd> 
<dt><b><b>--alternate</b>, <b>-a</b></b></dt> 
<dd>This will show an alternate progress indicator. A bar displays the progress and status of the different threads, along with current speed and an estimate for the remaining download time.</dd> 
<dt><b><b>--header</b>=x, <b>-H</b> x</b></dt> 
<dd>Add an additional HTTP header. This option should be in the form &quot;Header: Value&quot;. See RFC 2616 section 4.2 and 14 for details on the format and standardized headers.</dd> 
<dt><b><b>--user-agent</b>=x, <b>-U</b> x</b></dt> 
<dd>Set the HTTP user agent to use. Some websites serve different content based upon this parameter. The default value will include &quot;Axel&quot;, its version and the platform.</dd> 
<dt><b><b>--help</b>, <b>-h</b></b></dt> 
<dd>A brief summary of all the options.</dd> 
<dt><b><b>--timeout</b>=x, <b>-T</b> x</b></dt> 
<dd>Set I/O and connection timeout</dd> 
<dt><b><b>--version</b>, <b>-V</b></b></dt> 
<dd>Get version information.</dd>
</dl> <h2>NOTE</h2>
<p>Long (double dash) options are supported only if your platform knows about the getopt_long call. If it does not (like *BSD), only the short options can be used.</p> <h2>RETURN VALUE</h2>
<p>The program returns 0 when the download was successful, 1 if something really went wrong and 2 if the download was interrupted. If something else comes back, it must be a bug.</p> <h2>EXAMPLES</h2>
<p>The trivial usage to download a file is similar to:</p>

<pre>    $ axel http://cdimage.debian.org/debian-cd/current/amd64/iso-cd/debian-9.1.0-amd64-netinst.iso
    $ axel ftp://ftp.nl.kernel.org/pub/linux/kernel/v2.2/linux-2.2.20.tar.bz2
</pre><p>This will use the Belgian, Dutch, English and German kernel.org mirrors to download a Linux 2.4.17 kernel image.</p>
<pre>    $ axel ftp://ftp.{be,nl,uk,de}.kernel.org/pub/linux/kernel/v2.4/linux-2.4.17.tar.bz2
</pre><p>This will do a search for the linux-2.4.17.tar.bz2 file on filesearching.com and it'll use the four (if possible) fastest mirrors for the download (possibly including ftp.kernel.org).</p>
<pre>    $ axel -S4 ftp://ftp.kernel.org/pub/linux/kernel/v2.4/linux-2.4.17.tar.bz2
</pre> <h2>FILES</h2>
<dl> 
<dt><b>/etc/axelrc</b></dt> 
<dd>System-wide configuration file.</dd> 
<dt><b>~/.axelrc</b></dt> 
<dd>Personal configuration file.</dd>
</dl>
<p>These files are not documented in a manpage, but the example file which comes with the program contains enough information. The position of the system-wide configuration file might be different. In source code this example file is at doc/ directory. It's generally installed under /usr/share/doc/<b>axel</b>/examples/, or the equivalent for your system.</p> <h2>COPYRIGHT</h2>
<p>Axel was originally written by Wilmer van der Gaast and other authors over time. Please, see the AUTHORS and CREDITS files.</p>
<p>The project homepage is &lt;https://github.com/<b>axel</b>-download-accelerator/<b>axel</b>&gt;</p> <h2>HELP THIS PROJECT</h2>
<p>If you intent to help, please, read the CONTRIBUTING.md file. On Debian systems, this file will be available at /usr/share/doc/<b>axel</b>/ directory.</p>
