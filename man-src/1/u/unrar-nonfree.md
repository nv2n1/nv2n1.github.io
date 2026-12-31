---

title: "unrar-nonfree(1)"
name: "unrar-nonfree"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unrar-nonfree/"
description: "unrar – extract files from rar archives"
---

<p>unrar – extract files from rar archives</p> <h2>SYNOPSIS</h2>
<pre><code>unrar command [-switch ...] archive [file ...] [@listfiles ...] [path ...] [path_to_extract/]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>unrar</b> command. <br/> This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. <br/> Commands and options described here are as of <b>unrar</b> 7.11.</p>
<p><b>unrar</b> is a program for extracting .rar archives.</p> <h2>USAGE</h2>
<dl> 
<dt><b>archive</b></dt> 
<dd>Archive file name in RAR or other supported format. If archive file uses RAR multiple volume format, specify only first volume file name as <b>archive</b> file name.</dd> 
<dt><b>file ...</b></dt> 
<dd>File path name to extract. You can specify more path names at one time.</dd> 
<dt><b>@listfiles ...</b></dt> 
<dd>If argument starts with &quot;@&quot;, unrar uses <b>listfile</b> as file path list file. This list file includes file path list to extract from archive file. You can use 2 or more list files at one time. <br/> File list uses one line for one file path. And blank line is ignored. <br/> This file is used to extract many file path names in one time that your shell can't accept.</dd> 
<dt><b>path_to_extract</b></dt> 
<dd>If last argument is ended with &quot;/&quot;, unrar uses <b>path_to_extract</b> as file extraction target path.</dd>
</dl> <h2>COMMANDS</h2>
<p>After the program name comes a command and then optional switches with dashes before them. A summary of commands is included below. For a complete description, run <b>unrar</b> without options.</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Extract files to current directory.</dd> 
<dt><b>l[t[a],b]</b></dt> 
<dd>List archive content [technical[all], bare].</dd> 
<dt><b>p</b></dt> 
<dd>Print file to stdout.</dd> 
<dt><b>t</b></dt> 
<dd>Test archive files.</dd> 
<dt><b>v[t[a],b]</b></dt> 
<dd>Verbosely list archive [technical[all], bare].</dd> 
<dt><b>x</b></dt> 
<dd>Extract files with full path.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>NOTE:</b> Every switch must be separated by a whitespace. You cannot put them together.</p>
<dl> 
<dt><b>--</b></dt> 
<dd>Stop switches scanning.</dd> 
<dt><b>-@[+]</b></dt> 
<dd>Disable [enable] file lists.</dd> 
<dt><b>-ad[1,2]</b></dt> 
<dd>Alternate destination path.</dd> 
<dt><b>-ag[format]</b></dt> 
<dd>Generate archive name using the current date.</dd> 
<dt><b>-ai</b></dt> 
<dd>Ignore file attributes.</dd> 
<dt><b>-ap&lt;path&gt;</b></dt> 
<dd>Set path inside archive.</dd> 
<dt><b>-c-</b></dt> 
<dd>Disable comments show.</dd> 
<dt><b>-cfg-</b></dt> 
<dd>Disable read configuration.</dd> 
<dt><b>-cl</b></dt> 
<dd>Convert names to lower case.</dd> 
<dt><b>-cu</b></dt> 
<dd>Convert names to upper case.</dd> 
<dt><b>-dh</b></dt> 
<dd>Open shared files.</dd> 
<dt><b>-ep</b></dt> 
<dd>Exclude paths from names.</dd> 
<dt><b>-ep3</b></dt> 
<dd>Expand paths to full name.</dd> 
<dt><b>-ep4&lt;path&gt;</b></dt> 
<dd>Exclude the path prefix from names.</dd> 
<dt><b>-f</b></dt> 
<dd>Freshen files.</dd> 
<dt><b>-id[c,d,n,p,q]</b></dt> 
<dd>Display or disable messages.</dd> 
<dt><b>-ierr</b></dt> 
<dd>Send all messages to stderr.</dd> 
<dt><b>-inul</b></dt> 
<dd>Disable all messages.</dd> 
<dt><b>-kb</b></dt> 
<dd>Keep broken extracted files.</dd> 
<dt><b>-me[par]</b></dt> 
<dd>Set encryption parameters.</dd> 
<dt><b>-n&lt;file&gt;</b></dt> 
<dd>Additionally filter included files.</dd> 
<dt><b>-n@</b></dt> 
<dd>Read additional filter masks from stdin.</dd> 
<dt><b>-n@&lt;list&gt;</b></dt> 
<dd>Read additional filter masks from list file.</dd> 
<dt><b>-o+</b></dt> 
<dd>Overwrite existing files.</dd> 
<dt><b>-o-</b></dt> 
<dd>Do not overwrite existing files.</dd> 
<dt><b>-ol[a,-]</b></dt> 
<dd>Process symbolic links as the link [absolute paths, skip].</dd> 
<dt><b>-om[-|1][=lst]</b></dt> 
<dd>Propagate Mark of the Web.</dd> 
<dt><b>-op&lt;path&gt;</b></dt> 
<dd>Set the output path for extracted files.</dd> 
<dt><b>-or</b></dt> 
<dd>Rename files automatically.</dd> 
<dt><b>-ow</b></dt> 
<dd>Save or restore file owner and group.</dd> 
<dt><b>-p[password]</b></dt> 
<dd>Set password.</dd> 
<dt><b>-p-</b></dt> 
<dd>Do not query password.</dd> 
<dt><b>-r</b></dt> 
<dd>Recurse subdirectories.</dd> 
<dt><b>-sc&lt;chr&gt;[obj]</b></dt> 
<dd>Specify the character set.</dd> 
<dt><b>-si[name]</b></dt> 
<dd>Read data from standard input (stdin).</dd> 
<dt><b>-sl&lt;size&gt;</b></dt> 
<dd>Process files with size less than specified.</dd> 
<dt><b>-sm&lt;size&gt;</b></dt> 
<dd>Process files with size more than specified.</dd> 
<dt><b>-ta[mcao]&lt;d&gt;</b></dt> 
<dd>Process files modified after &lt;d&gt; YYYYMMDDHHMMSS date.</dd> 
<dt><b>-tb[mcao]&lt;d&gt;</b></dt> 
<dd>Process files modified before &lt;d&gt; YYYYMMDDHHMMSS date.</dd> 
<dt><b>-tn[mcao]&lt;t&gt;</b></dt> 
<dd>Process files newer than &lt;t&gt; time.</dd> 
<dt><b>-to[mcao]&lt;t&gt;</b></dt> 
<dd>Process files older than &lt;t&gt; time.</dd> 
<dt><b>-ts[m,c,a,p]</b></dt> 
<dd>Save or restore time (modification, creation, access, preserve).</dd> 
<dt><b>-u</b></dt> 
<dd>Update files.</dd> 
<dt><b>-v</b></dt> 
<dd>List all volumes.</dd> 
<dt><b>-ver[n]</b></dt> 
<dd>File version control.</dd> 
<dt><b>-vp</b></dt> 
<dd>Pause before each volume.</dd> 
<dt><b>-x&lt;file&gt;</b></dt> 
<dd>Exclude specified file.</dd> 
<dt><b>-x@&lt;list&gt;</b></dt> 
<dd>Exclude files in specified list file.</dd> 
<dt><b>-x@</b></dt> 
<dd>Read file names to exclude from stdin.</dd> 
<dt><b>-y</b></dt> 
<dd>Assume Yes on all queries.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.rarrc</dt> 
 
<dt>/etc/.rarrc</dt> 
 
<dt>/etc/rar/.rarrc</dt> 
 
<dt>/usr/lib/.rarrc</dt> 
 
<dt>/usr/local/lib/.rarrc</dt> 
 
<dt>/usr/local/etc/.rarrc</dt> 
<dd>UnRAR (and RAR) configuration file.</dd> 
<dt>Syntax: (switches for all commands)</dt> 
<dd>switches=&lt;any RAR switches separated by spaces&gt;</dd> 
<dt>Syntax: (switches for specific command)</dt> 
<dd>switches_&lt;command&gt;=&lt;any RAR switches separated by spaces&gt;</dd> 
<dt>Example:</dt> 
<dd>switches=-m5 -s <br/> switches_a=-m5 -s <br/> switches_x=-o+</dd>
</dl> <h2>SEE ALSO</h2>
<p>rar(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Petr Cech &lt;cech@debian.org&gt; according to &quot;unrar&quot; for the Debian GNU/Linux system (but may be used by others).</p>
