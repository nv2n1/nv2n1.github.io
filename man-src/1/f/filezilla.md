---

title: "filezilla(1)"
name: "filezilla"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filezilla/"
description: "FileZilla – FTP client"
---

<p>FileZilla – FTP client</p> <h2>SYNOPSIS</h2>
<pre><code>filezilla
filezilla [-l &lt;logontype&gt;] &lt;FTP URL&gt;
filezilla -h|-s|-v
filezilla -c &lt;site&gt;
filezilla -a &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>FileZilla is a powerful client for plain FTP, FTP over SSL/TLS (FTPS) and the SSH File Transfer Protocol (SFTP).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;site&gt;, --site &lt;site&gt;</b></dt> 
<dd>Connect to the given site from the Site Manager. Site has to be given as complete path, with a slash as separation character. Any slash or backslash that is part of a segment has to be escaped with a backslash. Path has to be prefixed with 0 for user defined entries or 1 for default entries. Site path may not contain double quotation marks.</dd>
<dd>Example: filezilla -c 0/foo/bar/sl\/ash connects to the user site sl/ash in the site directory foo/bar</dd> 
 
<dd>May not be used together with <b>-s</b> nor with URL parameter.  </dd></dl>
<dl> 
<dt><b>-a &lt;path&gt;, --local &lt;path&gt;</b></dt> 
<dd>Sets the local site to the given path.</dd>
<dd>Example: filezilla -a &quot;/foo bar/&quot;  </dd></dl>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays a help dialog listing these commandline options.  </dd> 
<dt><b>-l &lt;logontype&gt;, --logontype &lt;logontype&gt;</b></dt> 
<dd>Set a special logontype, can only be used in combination with a FTP URL as argument. <p>Logontype has to be either <b>ask</b> or <b>interactive</b>. If <b>-l</b> isn't given, the normal logontype is used.</p>  </dd> 
<dt><b>-s, --sitemanager</b></dt> 
<dd>Start with Site Manager opened. May not be used together with <b>-c</b> nor with URL parameter.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version number of FileZilla.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>FZ_DATADIR</b> environment variable can be used to specify the directory containing FileZilla's data files.</p> <h2>SUPPORT</h2>
<p>Please visit https://filezilla-project.org/ for further information. Report bugs only if you are using the latest version available from the FileZilla website.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2026 Tim Kosse</p>
<p>FileZilla is distributed under the terms of the GNU General Public License version 2 or later.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-fzdefaults-xml/">fzdefaults.xml</a>(5)</p>
