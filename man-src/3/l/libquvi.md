---

title: "libquvi(3)"
name: "libquvi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libquvi/"
description: "libquvi – Overview of the library"
---

<p>libquvi – Overview of the library</p> <h2>DESCRIPTION</h2>
<p>libquvi is a cross-platform library with C API for parsing adobe flash media properties. &quot;quvi&quot; is an acronym for &quot;query video&quot;.</p> <h2>ENVIRONMENT</h2>
<p>LIBQUVI_EXCLUSIVE_SCRIPTS_DIR</p>
<p>When defined, the library will <b>only</b> use those scripts found at the directories specified by the LIBQUVI_SCRIPTS_DIR.</p>
<p><br/>
<b>Note</b>
<br/>
Useful, for example, when the current set of the scripts at $top_srcdir/share/ (of libquvi-scripts) are being tested by the testsuite of the libquvi-scripts. The library would, otherwise, include the scripts from the libquvi-scripts instance built with the library and likely interfere with the tests.</p> <p>LIBQUVI_SCRIPTS_DIR</p>
<p>The library will additionally look in the colon-separated list of directories specified by the LIBQUVI_SCRIPTS_DIR environment variable.</p>
<p>LIBQUVI_SCRIPTS_VERBOSE</p>
<p>When defined, enables the output from any libquvi scripts using the debug facility (<i>quvi/debug</i> module).</p>
<p>LIBQUVI_SHOW_DIR</p>
<p>When defined, the library will output the paths of the searched directories to the stderr.</p>
<p>LIBQUVI_SHOW_SCRIPT</p>
<p>When defined, the library will output the file names of the found scripts to stderr. The output will also indicate whether the script was accepted by the library.</p>
<p>Proxy</p>
<p>libquvi uses <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3). See the libcurl documentation (C API and/or <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)) for a complete list of the supported proxy environment variables.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7), <b><a href="/docs/linux/man/1-quvi/">quvi</a></b>(1), <b>quvi-object</b>(7), <b><a href="/docs/linux/man/7-quvi-modules/">quvi-modules</a></b>(7), <b><a href="/docs/linux/man/7-quvi-modules-3rdparty/">quvi-modules-3rdparty</a></b>(7)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/libquvi.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/libquvi.git</p> <p>C API reference</p>
<p>The latest C API reference documentation may be viewed online at http://quvi.sourceforge.net/r/api/0.9/.</p>
<p>GLib</p> <p>http://developer.gnome.org/glib/stable/glib-Base64-Encoding.html</p> <p>libcurl</p> <p>http://curl.haxx.se/libcurl/c/curl_easy_setopt.html#CURLOPTUSERAGENT http://curl.haxx.se/libcurl/c/curl_easy_setopt.html#CURLOPTCOOKIE</p> <p>libgcrypt reference manual</p> <p>http://www.gnupg.org/documentation/manuals/gcrypt/</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>libquvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>LIBQUVI</h2>
<p>Part of the <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) suite</p>
