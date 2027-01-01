---
title: "quvi-dump(1)"
name: "quvi-dump"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quvi-dump/"
description: "quvi-dump – The dull-witted property printer"
---

<p>quvi-dump – The dull-witted property printer</p> <h2>SYNOPSIS</h2>
<pre><code>quvi dump [OPTIONS] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>This command queries the properties for an URL and prints them to the stdout.</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>The command will attempt to determine if any of the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) accept the input URL before exiting with an error. The script type {playlist,media,...} determines how the command will handle the input URL.</p>
<p>Playlist URLs</p>
<p>The playlist properties (media URLs) are printed in the &quot;rfc2483&quot; format.</p>
<p>Media URLs</p>
<p>The media properties will be printed in the &quot;enum&quot; format.</p>
<p>Available {subtitles,streams}</p>
<p>Printed in the &quot;rfc2483&quot; format.</p>
<p>The <i>--print-format</i> may be used to change the default behaviour.</p> <h2>SUPPORT</h2>
<p>The support for the media hosts is determined by the current selection of <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p> <h2>CONFIGURATION</h2>
<p>See <b>quvirc</b>(5) for more information about the groups and the variables that quvi parses.</p> <h2>INPUT</h2>
<p>The command will read stdin by default. The input is expected to <i>contain</i> URLs. The command arguments are expected to be either URLs or file paths. If the input is read from either stdin or a file, the contents are read as RFC2483. The input may contain file URIs.</p> <h2>OPTIONS</h2> <h3>Core</h3>
<p>-o, --check-mode-offline</p>
<p>Do not resolve URL redirections before passing the URL to the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) to determine whether the URL is accepted by any of the scripts.</p><p>config: core.check-mode-offline=&lt;boolean&gt;</p> <p>-B, --print-subtitles</p>
<p>Query and print the available media subtitles. See also <i>--print-format</i>.</p>
<p>-S, --print-streams</p>
<p>Query and print the available media streams. See also <i>--print-format</i>.</p>
<p>-l, --subtitle-language PATTERN[,PATTERN,...]</p>
<p>Match a subtitle language using a regex PATTERN. The value may be a comma-separated list of regex PATTERNs (left-to-right order) that are matched against the available selection.</p><p>The value may also contain the reserved keyword <i>croak</i> which will cause <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) to exit with an error when reached.</p> 
<p><br/>
<b>Note</b></p><p>The first available subtitle language will be chosen if nothing matched the PATTERN</p>
  <pre>config: core.subtitle-language=&lt;PATTERN[,PATTERN,...]&gt;</pre> <p>-s, --stream PATTERN[,PATTERN,...]</p>
<p>Match a stream using a regex PATTERN. The value may be a comma-separated list of regex PATTERNs (left-to-right order) that are matched against the available selection.</p><p>The value may contain the following reserved keywords:</p>

<p>• <i>croak</i> - instructs <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) to exit with an error when reached</p>

<p>• <i>best</i> - instructs <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) to choose the best quality stream</p>
<p>The <i>best</i> quality is determined by the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) by comparing the media quality properties, e.g. the video height property, although the actual method may vary depending on the data provided by the media hosting service.</p> 
<p><br/>
<b>Note</b></p><p>The first available stream is selected if nothing matched</p>
  <pre>config: core.stream=&lt;PATTERN[,PATTERN,...]&gt;</pre> <p>-p, --print-format FORMAT (default: varies)</p>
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
<p>config: core.verbosity=&lt;LEVEL&gt;</p> <h3>Dump</h3>
<p>-q, --query-metainfo</p>
<p>Instruct the command to query the HTTP metainfo properties, namely Content-{Length,Type}. This will cause <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3) to send an HTTP HEAD request for each HTTP media stream URL and parse the returned data. When used, the command will include these properties to the printed media properties.</p><p>config: dump.query-metainfo=&lt;boolean&gt;</p> <h3>Exec</h3>
<p>-A, --exec-dump-argv</p>
<p>Print the argument array used to execute the child program.</p><p>config: exec.dump-argv=&lt;boolean&gt;</p> <p>-E, --exec-enable-stderr</p>
<p>Do not discard child program’s standard error.</p><p>config: exec.enable-stderr=&lt;boolean&gt;</p> <p>-O, --exec-enable-stdout</p>
<p>Do not discard child program’s standard output.</p><p>config: exec.enable-stdout=&lt;boolean&gt;</p> <p>-e, --exec COMMAND</p>
<p>Execute a child program asynchoronously after parsing the media properties. COMMAND may contain any of the following property sequences. Each occurence will be replaced by the command before the COMMAND is executed:</p> <pre>%s  Media property: start time (ms)
%T  Media property: thumbnail URL
%d  Media property: duration (ms)
%u  Media stream property: URL
%I  Media stream property: ID
%t  Media property: title
%i  Media property: ID
%e  File extension[1]
%f  Path to the saved media file[2]</pre>  <pre>[1]: The file extension is parsed from the HTTP content-type header.
     quvi-get(1) replaces this sequence with HTTP media streams only.
     quvi-dump(2) replaces it only when --query-metainfo is used with
     HTTP media streams.</pre>  <pre>[2]: This sequence is unique to quvi-get(1)</pre> <p>This option may be specified multiple times. In the <b>quvirc</b>(5) file, specify the commands in a comma-separated list.</p>
<p>config: exec.external=&lt;COMMAND[,COMMAND,...]&gt;</p> <h3>HTTP</h3>
<p>-c, --enable-cookies</p>
<p>Have libcurl parse the received cookies and use them in the subsequent HTTP requests.</p><p>config: http.enable-cookies=&lt;boolean&gt;</p> <p>-u, --user-agent USERAGENT (default: Mozilla/5.0)</p>
<p>Identify as USERAGENT to the HTTP server.</p>

<p><br/>
<b>Note</b></p><p><b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) may override this value</p>
  <pre>config: http.user-agent=&lt;USERAGENT&gt;</pre> <h2>EXAMPLES</h2>
<p>•Print media properties in XML:</p> <pre>$ quvi dump -p xml MEDIA_URL</pre> 
<p>•Execute a child program:</p> <pre>$ quvi dump -e &quot;totem %u&quot; MEDIA_URL</pre> 
<p>•Print playlist properties in JSON:</p> <pre>$ quvi dump -p json PLAYLIST_URL</pre> 
<p>•Print available subtitles in JSON:</p> <pre>$ quvi dump -p json -B MEDIA_URL</pre> 
<p>•Print available media streams:</p> <pre>$ quvi dump -S MEDIA_URL</pre> 
<p>•Query media properties for each playlist item:</p> <pre>$ quvi dump PLAYLIST_URL | quvi dump</pre> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-quvi/">quvi</a></b>(1)</p> <h2>EXIT STATUS</h2>
<p>Either EXIT_SUCCESS or EXIT_FAILURE. The actual value depends on the platform, on POSIX systems they are 0 (success) and 1 (failure).</p> <h2>SEE ALSO</h2>
<p><b>quvirc</b>(5), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
