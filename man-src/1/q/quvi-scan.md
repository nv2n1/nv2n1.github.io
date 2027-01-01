---
title: "quvi-scan(1)"
name: "quvi-scan"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quvi-scan/"
description: "quvi-scan – The dumbed-down embedded media URL scanner"
---

<p>quvi-scan – The dumbed-down embedded media URL scanner</p> <h2>SYNOPSIS</h2>
<pre><code>quvi scan [OPTIONS] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>This command scans the input URLs for embedded media URLs and prints them to the stdout. The support is determined by the current selection of <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>The command passes the contents of the specified URLs to the <i>scan</i> scripts of the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) which will then search the contents for embedded media URLs.</p>
<p>By default, the command will print the found media URLs in the &quot;rfc2483&quot; format. The <i>--print-format</i> may be used to change this.</p> <h2>SUPPORT</h2>
<p>The support for the media hosts is determined by the current selection of <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p> <h2>CONFIGURATION</h2>
<p>See <b>quvirc</b>(5) for more information about the groups and the variables that quvi parses.</p> <h2>INPUT</h2>
<p>The command will read stdin by default. The input is expected to <i>contain</i> URLs. The command arguments are expected to be either URLs or file paths. If the input is read from either stdin or a file, the contents are read as RFC2483. The input may contain file URIs.</p> <h2>OPTIONS</h2> <h3>Core</h3>
<p>-p, --print-format FORMAT (default: varies)</p>
<p>Specify the format in which the properties should be printed. The command uses a different default value for this, depending on the input URL. FORMAT may be one of the following values:</p>
<p>• <i>enum</i></p>

<p>• <i>json</i> - available only if quvi was built with JsonGLib</p>

<p>• <i>rfc2483</i></p>

<p>• <i>xml</i> - available only if quvi was built with libxml</p> 
<p><br/>
<b>Note</b></p><p>The default value varies, see DEFAULT BEHAVIOUR.</p>
  <pre>config: core.print-format=&lt;FORMAT&gt;</pre> <p>-b, --verbosity LEVEL (default: verbose)</p>
<p>Specify the verbosity level of the command. LEVEL may be:</p>
<p>• <i>debug</i> - verbose + enable verbose output for libcurl (CURLOPT_VERBOSE)</p>

<p>• <i>verbose</i> - default</p>

<p>• <i>quiet</i> - errors only</p>

<p>• <i>mute</i> - nothing at all</p>
<p>config: core.verbosity=&lt;LEVEL&gt;</p> <h3>HTTP</h3>
<p>-c, --enable-cookies</p>
<p>Have libcurl parse the received cookies and use them in the subsequent HTTP requests.</p><p>config: http.enable-cookies=&lt;boolean&gt;</p> <p>-u, --user-agent USERAGENT (default: Mozilla/5.0)</p>
<p>Identify as USERAGENT to the HTTP server.</p>

<p><br/>
<b>Note</b></p><p><b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) may override this value</p>
  <pre>config: http.user-agent=&lt;USERAGENT&gt;</pre> <h2>EXAMPLES</h2>
<p>•Scan and print the media URLs in XML:</p> <pre>$ quvi -p xml scan URL</pre> 
<p>•Scan URL and extract the media:</p> <pre>$ quvi scan URL | quvi get</pre> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-quvi/">quvi</a></b>(1)</p> <h2>EXIT STATUS</h2>
<p>Either EXIT_SUCCESS or EXIT_FAILURE. The actual value depends on the platform, on POSIX systems they are 0 (success) and 1 (failure).</p> <h2>SEE ALSO</h2>
<p><b>quvirc</b>(5), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
