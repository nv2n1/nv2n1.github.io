---
title: "quvi-info(1)"
name: "quvi-info"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quvi-info/"
description: "quvi-info – The daft information tool"
---

<p>quvi-info – The daft information tool</p> <h2>SYNOPSIS</h2>
<pre><code>quvi info [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command shows information about the quvi suite.</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>The command will print information about the installed libquvi media scripts.</p> <h2>OPTIONS</h2>
<p>-E, --print-subtitle-export-formats</p>
<p>Print the available export formats for the media subtitles. The current selection is provided by <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p>
<p>-D, --print-media-domains</p>
<p>Print the supported media domains. The current selection is provided by <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p>
<p>-V, --print-config-values</p>
<p>Print the value of all configuration options.</p>
<p>-P, --print-config-paths</p>
<p>Print the <b>quvirc</b>(5) search paths. See also <b>quvirc</b>(5) for notes.</p>
<p>-p, --script-property PROPERTY</p>
<p>Print the specified script property. PROPERTY may be one of the following values:</p>
<p>• <i>export.format</i> - subtitle export scripts only</p>

<p>• <i>filepath</i> - all scripts</p>

<p>• <i>filename</i> - all scripts</p>

<p>• <i>domains</i> - {playlist,subtitle,media} scripts</p>

<p>• <i>sha1</i> - all scripts</p> 
<p><br/>
<b>Note</b></p><p>This option may be specified multiple times</p>
 <p>-t, --script-type TYPE</p>
<p>Select the script type. TYPE may be one of the following values:</p>
<p>• <i>subtitle.export</i> - media subtitle export scripts</p>

<p>• <i>subtitle</i> - media subtitle extraction scripts</p>

<p>• <i>playlist</i> - media playlist scripts</p>

<p>• <i>media</i> - media scripts</p>

<p>• <i>scan</i> - embedded media URL scan scripts</p> <h2>SUPPORT</h2>
<p>The support for the media hosts is determined by the current selection of <b><a href="/docs/linux/man/7-libquvi-scripts/">libquvi-scripts</a></b>(7).</p> <h2>CONFIGURATION</h2>
<p>See <b>quvirc</b>(5) for more information about the groups and the variables that quvi parses.</p> <h2>EXAMPLES</h2>
<p>•Print the supported media domains:</p> <pre>$ quvi info -D</pre> 
<p>•Print information about playlist scripts:</p> <pre>$ quvi info -t playlist -p domains -p sha1</pre> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-quvi/">quvi</a></b>(1)</p> <h2>EXIT STATUS</h2>
<p>Either EXIT_SUCCESS or EXIT_FAILURE. The actual value depends on the platform, on POSIX systems they are 0 (success) and 1 (failure).</p> <h2>SEE ALSO</h2>
<p><b>quvirc</b>(5), <b><a href="/docs/linux/man/3-libquvi/">libquvi</a></b>(3)</p> <h2>FURTHER RESOURCES</h2>
<p>Home</p> <p>http://quvi.sourceforge.net/</p> <p>Development code</p> <p>git://repo.or.cz/quvi-tool.git</p> <p>gitweb</p> <p>http://repo.or.cz/w/quvi-tool.git</p> <h2>AUTHORS</h2>
<p>Toni Gundogdu &lt;legatvs@gmail.com&gt;</p>
<p>Author.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the quvi-devel mailing list &lt;quvi-devel@lists.sourceforge.net&gt; where the development and the maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p> <h2>LICENSE</h2>
<p>quvi is Free Software licensed under the GNU Affero GPLv3+</p> <h2>QUVI</h2>
<p>Part of the <i><a href="/docs/linux/man/1-quvi/">quvi</a>(1)</i> suite</p>
