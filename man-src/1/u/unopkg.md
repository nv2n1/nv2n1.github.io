---

title: "unopkg(1)"
name: "unopkg"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unopkg/"
description: "unopkg – LibreOffice Extension Manager"
---

<p>unopkg - LibreOffice Extension Manager</p> <h2>SYNOPSIS</h2>
<pre><code>unopkg [add] &lt;options&gt; extension-path...
unopkg [remove] &lt;options&gt; extension-identifier...
unopkg [list] &lt;options&gt; extension-identifier...
unopkg [reinstall] &lt;options&gt;
unopkg [gui]
unopkg [--help|-h]</code></pre><h2>DESCRIPTION</h2>
<p>LibreOffice is a fully featured office suite for the daily use with all features you would normally expect in an office suite.</p>
<p>There exists many LibreOffice extensions all over the world. For example, see <b>https://extensions.libreoffice.org/</b></p>
<p>This tool allows managing the extensions from the command line.</p>
 <h2>SUB-COMMANDS</h2>
<dl> 
<dt><b>add</b></dt> 
<dd>add the given extensions</dd> 
<dt><b>remove</b></dt> 
<dd>remove extensions by the given identifiers</dd> 
<dt><b>reinstall</b></dt> 
<dd>reinstall all deployed extensions (only for experts)</dd> 
<dt><b>list</b></dt> 
<dd>list information about the deployed extensions</dd> 
<dt><b>gui</b></dt> 
<dd>raise Extensions dialog  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>|<b>-h</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--version</b>|<b>-V</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--verbose</b>|<b>-v</b></dt> 
<dd>verbose output</dd> 
<dt><b>--force</b>|<b>-f</b></dt> 
<dd>force overwriting existing extensions</dd> 
<dt><b>--log-file</b> &lt;<i>file</i>&gt;</dt> 
<dd>custom log file; the default one is &lt;cache-dir&gt;/log.txt</dd> 
<dt><b>--shared</b>|<b>-f</b></dt> 
<dd>operate on the system installation deployment context; use only when no concurrent Office process(es) are running! (only for experts)</dd> 
<dt><b>--deployment-context</b> &lt;<i>context</i>&gt;</dt> 
<dd>operate on explicit deployment context (only for experts)   </dd>
</dl> <h2>TROUBLESHOOTING PROBLEMS</h2>
<p>See <b>http://wiki.documentfoundation.org/BugReport</b> for more details about how to report bugs in LibreOffice.</p> <h2>SEE ALSO</h2>
<p><b>http://www.documentfoundation.org/</b></p> <h2>AUTHOR</h2>
<p>This manual page was created by Petr Mladek &lt;pmladek@suse.cz&gt;.</p>
