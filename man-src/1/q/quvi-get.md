---
title: "quvi-get(1)"
name: "quvi-get"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quvi-get/"
description: "quvi-get – The vilified media stream extraction tool"
---

<p>quvi-get – The vilified media stream extraction tool</p> <h2>SYNOPSIS</h2>
<pre><code>quvi get [OPTIONS] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>This command saves the media stream to a file.</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>The command will attempt to determine if any of the <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) accept the input URL before exiting with an error. The script type {playlist,media,...} determines how the command will handle the input URL.</p>
<p>Playlist URLs</p>
<p>The entire playlist of media URLs will be extracted.</p>
<p>Media URLs</p>
<p>The media will be extracted.</p> <h2>SUPPORT</h2>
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
  <pre>config: core.stream=&lt;PATTERN[,PATTERN,...]&gt;</pre> <p>-L, --subtitle-export-format FORMAT (default: srt)</p>
<p>Export the subtitle language to the specified FORMAT. The available FORMATs are determined by the current selection of the subtitle export <i><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a>(7)</i>.</p><p>config: core.subtitle-export-format=&lt;FORMAT&gt;</p> <p>-b, --verbosity LEVEL (default: verbose)</p>
<p>Specify the verbosity level of the command. LEVEL may be:</p>
<p>• <i>debug</i> - verbose + enable verbose output for libcurl (CURLOPT_VERBOSE)</p>

<p>• <i>verbose</i> - default</p>

<p>• <i>quiet</i> - errors only</p>

<p>• <i>mute</i> - nothing at all</p>
<p>config: core.verbosity=&lt;LEVEL&gt;</p> <h3>Exec</h3>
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
<p>config: exec.external=&lt;COMMAND[,COMMAND,...]&gt;</p> <h3>Get</h3>
<p>-w, --overwrite</p>
<p>Overwrite the existing file.</p>
<p>-g, --output-regex PATTERN (default: multiple)</p>
<p>Apply a regex PATTERN against a media property.</p><p>The PATTERN will be used to match/replace <b>all</b> occurences — this is similar to the <i>g</i> modifier of Perl. The option supports the <i>m//</i> (match, <i>m</i> is optional) operation and the <i>s///</i> substitution operation.</p>
<p>The syntax is similar to Perl-syntax except that this option expects a leading &quot;property sequence&quot; that specifies the media property to apply the regex PATTERN against. See the section called “Exec” for a complete list of the supported &quot;property sequences&quot;.</p>
<p>This option may be specified multiple times. Inside the <b>quvirc</b>(5) file, specify the PATTERNs in a comma-separated list. Double any backslashes inside the <b>quvirc</b>(5) in the PATTERN.</p>
<p>The command applies the following PATTERNs by default:</p>
 <pre>%t:/\w|\s/
%t:s/\s\s+/ /
%t:s/^\s+//
%t:s/\s+$//</pre> <p>config: get.output-regex=&lt;PATTERN[,PATTERN,...]&gt;</p> <p>-f, --output-file FILE</p>
<p>Write the media to the specified FILE.</p>
<p>-n, --output-name FORMAT (default: &quot;%t.%e&quot;)</p>
<p>Specify the file name FORMAT. This value determines how the saved media files will be named. All occurences of the supported media property sequences will be replaced. See the section called “Exec” for a complete list of the supported &quot;property sequences&quot;.</p><p>config: get.output-name=&lt;FORMAT&gt;</p> <p>-i, --output-dir DIR (default: cwd)</p>
<p>Write the saved media to the DIR.</p><p>config: get.output-dir=&lt;DIR&gt;</p> <p>-r, --resume-from OFFSET (default: 0)</p>
<p>Specify the offset from which the transfer should continue. If this value is 0 (default), the command will attempt to resume the transfers automatically. If the value is &gt;0, the command will attempt to resume the transfer from the specified offset.</p><p>If the value is &gt;=0, the command will send an HEAD request to the HTTP server to query the content-{type,length} values. These are used to build the output filename and to determine whether the transfer should be resumed; the content-length value is compared to the local file length to determine whether transfer should resume.</p>
<p>Use of a negative value (&lt;0) will cause the command to disable resuming completely causing the command to <i>skip</i> the step that sends the HEAD request to the HTTP server, and start the transfer from the 0 offset, and effectively, <i>overwriting</i> the existing file. The content-{type,length} values are parsed from the returned HTTP GET response, instead.</p>
<p>Technical: libcurl requires setting CURLOPT_RESUME_FROM_LARGE before ‘curl_easy_perform’ is called. The the command has no way of knowing whether the transfer should be resumed if ‘content-length’ is not queried by sending a HTTP HEAD request before the transfer begins. A possible workaround is to specify from which offset the transfer should continue, but this requires that the user determines the value by hand.</p>
<p>config: get.resume-from=&lt;OFFSET&gt;</p> <p>-k, --skip-transfer</p>
<p>Do not save the media.</p><p>config: get.skip-transfer=&lt;boolean&gt;</p> <p>-t, --throttle RATE (default: 0)</p>
<p>Do not exceed the transfer RATE (Ki/s). Setting this value to 0 disables the throttle. This setting affects only the saving process of the media stream.</p><p>config: get.throttle=&lt;RATE&gt;</p> <h3>HTTP</h3>
<p>-c, --enable-cookies</p>
<p>Have libcurl parse the received cookies and use them in the subsequent HTTP requests.</p><p>config: http.enable-cookies=&lt;boolean&gt;</p> <p>-u, --user-agent USERAGENT (default: Mozilla/5.0)</p>
<p>Identify as USERAGENT to the HTTP server.</p>

<p><br/>
<b>Note</b></p><p><b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7) may override this value</p>
  <pre>config: http.user-agent=&lt;USERAGENT&gt;</pre> <h2>EXAMPLES</h2>
<p>•Save the stream:</p> <pre>$ quvi get MEDIA_URL</pre> 
<p>•Dump the available streams:</p> <pre>$ quvi get -S MEDIA_URL</pre> 
<p>•Save the selected stream:</p> <pre>$ quvi get -s foo MEDIA_URL</pre> 
<p>•Similar to the above but choose the stream &quot;baz&quot; if &quot;foo&quot; is not available:</p> <pre>$ quvi get -s foo,baz,best MEDIA_URL
$ quvi get -s foo,baz,croak MEDIA_URL</pre> <p>The first will grab whatever is the best quality if neither (&quot;foo&quot; or &quot;baz&quot;) stream is available. The use of &quot;croak&quot; keyword will cause the command to exit with an error if neither stream is available.</p> 
<p>•Dump the available subtitles:</p> <pre>$ quvi get -B MEDIA_URL</pre> 
<p>•Do not save the media stream, grab &quot;cc_en&quot; subtitles only:</p> <pre>$ quvi get -k -l cc_en,croak MEDIA_URL</pre> <p>Use of &quot;croak&quot; keyword will cause the command to exit with an error if &quot;cc_en&quot; subtitle was not available.</p> 
<p>•Watch the entire playlist using <i><a href="/docs/linux/man/1-mplayer/">mplayer</a>(1)</i>:</p> <pre>$ quvi get -e &quot;mplayer %f&quot; PLAYLIST_URL</pre> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-quvi/">quvi</a></b>(1)</p> <h2>EXIT STATUS</h2>
<p>Either EXIT_SUCCESS or EXIT_FAILURE. The actual value depends on the platform, on POSIX systems they are 0 (success) and 1 (failure).</p> <h2>SEE ALSO</h2>
<p><b>quvirc</b>(5), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
