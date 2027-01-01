---

title: "quvi(1)"
name: "quvi"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quvi/"
description: "quvi – The silly suite to access the flash media stream properties"
---

<p>quvi – The silly suite to access the flash media stream properties</p> <h2>SYNOPSIS</h2>
<pre><code>quvi [--version|--help] COMMAND [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>quvi is a Free Software suite to access the flash media stream properties. It can parse flash media streams from a variety of websites including YouTube, Vimeo and DailyMotion.</p>
<p>You can use the suite to parse media stream properties, copy media streams to local files, scan URLs for embedded media URLs and load entire playlists.</p>
<p>The functionality of quvi is typically utilized from the command line, or you can use the features from programs using the C API.</p>
<p>quvi includes a number of commands. In the paragraph below, you will find a brief description for each command line utility.</p>
<p><b>quvi-dump</b>(1)</p>
<p>Print {media,playlist,subtitle} properties in different data-interchangeable formats, e.g. json or xml.</p>
<p><b>quvi-get</b>(1)</p>
<p>Save a media stream to a file.</p>
<p><b>quvi-info</b>(1)</p>
<p>Inspect the configuration and the script properties.</p>
<p><b>quvi-scan</b>(1)</p>
<p>Scan an URL for embedded media URLs.</p> <h2>CONFIGURATION</h2>
<p>See <b>quvirc</b>(5) for more information about the groups and the variables that quvi parses.</p> <h2>ENVIRONMENT</h2>
<p>QUVI_SHOW_CONFIG</p>
<p>If defined, the program will output information about the process of parsing the configuration files.</p>
<p>QUVI_CONFIG</p>
<p>Full path of the <b>quvirc</b>(5) file to read. If defined, the program will parse only the specified file, skipping the search of other default paths for the configuration file.</p>
<p>See also <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) for the other supported environment variables.</p> <h2>SEE ALSO</h2>
<p><b>quvirc</b>(5), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
