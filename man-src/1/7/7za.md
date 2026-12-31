---

title: "7za(1)"
name: "7za"
section: "1"
letter: "7"
url: "/docs/linux/man/1-7za/"
description: "7z – 7-Zip file archiver with a high compression ratio"
---

<p>7z – 7-Zip file archiver with a high compression ratio</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>7z</code></td> <td><i>command</i> [<i>switches</i>...] <i>archive_name</i> [<i>file_names</i>] [@<i>listfile</i>]</td> </tr>
</table><table> <tr> <td><code>7zz</code></td> <td><i>command</i> [<i>switches</i>...] <i>archive_name</i> [<i>file_names</i>] [@<i>listfile</i>]</td> </tr>
</table><table> <tr> <td><code>7za</code></td> <td><i>command</i> [<i>switches</i>...] <i>archive_name</i> [<i>file_names</i>] [@<i>listfile</i>]</td> </tr>
</table><table> <tr> <td><code>7zr</code></td> <td><i>command</i> [<i>switches</i>...] <i>archive_name</i> [<i>file_names</i>] [@<i>listfile</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>7-Zip file archiver with a high compression ratio <br/> There are some variants for 7z executable.</p>
<dl> 
<dt>7z</dt> 
<dd>Full featured with plugin support</dd> 
<dt>7zz</dt> 
<dd>Full featured single binary executable with no plugins support</dd> 
<dt>7za</dt> 
<dd>Supports major formats only, no plugins, but smaller executable size</dd> 
<dt>7zr</dt> 
<dd>Only supports LZMA codec and related formats (7z, lzma, xz), no plugins, but smallest executable size</dd>
</dl> <h2>Important Note of 7zip behavior</h2>
<p>When used without any <i>file_names</i> argument, 7z implicitly uses &quot;.&quot; for <i>file_names</i>. This behavior leads some unexpected result.</p>
<dl> 
<dt>&quot;a&quot; (add) command</dt> 
<dd>Recursively add files from current directory into <i>archive_name</i> file.</dd> 
<dt>&quot;d&quot; (delete) command</dt> 
<dd>Recursively delete files from <i>archive_name</i> file. This means <b>delete all files</b> from <i>archive_name</i> file.</dd>
</dl> <h2>OPTIONS</h2> <h3>Commands</h3>
<dl> 
<dt>a</dt> 
<dd>Add files to archive</dd> 
<dt>b</dt> 
<dd>Benchmark</dd> 
<dt>d</dt> 
<dd>Delete files from archive</dd> 
<dt>e</dt> 
<dd>Extract files from archive (without using directory names)</dd> 
<dt>h</dt> 
<dd>Calculate hash values for files</dd> 
<dt>i</dt> 
<dd>Show information about supported formats</dd> 
<dt>l</dt> 
<dd>List contents of archive</dd> 
<dt>rn</dt> 
<dd>Rename files in archive</dd> 
<dt>t</dt> 
<dd>Test integrity of archive</dd> 
<dt>u</dt> 
<dd>Update files to archive</dd> 
<dt>x</dt> 
<dd>eXtract files with full paths</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt>--</dt> 
<dd>Stop switches and @<i>listfile</i> parsing</dd> 
<dt>-ai[r[-|0]]{@<i>listfile</i>|!<i>wildcard</i>}</dt> 
<dd>Include archives</dd> 
<dt>-ax[r[-|0]]{@<i>listfile</i>|!<i>wildcard</i>}</dt> 
<dd>eXclude archives</dd> 
<dt>-ao{a|s|t|u}</dt> 
<dd>set Overwrite mode</dd> 
<dt>-an</dt> 
<dd>disable archive_name field</dd> 
<dt>-bb[0-3]</dt> 
<dd>set output log level</dd> 
<dt>-bd</dt> 
<dd>disable progress indicator</dd> 
<dt>-bs{o|e|p}{0|1|2}</dt> 
<dd>set output stream for output/error/progress line</dd> 
<dt>-bt</dt> 
<dd>show execution time statistics</dd> 
<dt>-i[r[-|0]]{@<i>listfile</i>|!<i>wildcard</i>}</dt> 
<dd>Include filenames</dd> 
<dt>-m{<i>Parameters</i>}</dt> 
<dd>set compression Method</dd>
</dl> <dl> 
<dt>-mmt[<i>N</i>]</dt> 
<dd>set number of CPU threads</dd> 
<dt>-mx[<i>N</i>]</dt> 
<dd>set compression level: -mx1 (fastest) ... -mx9 (ultra)  </dd> 
<dt>-mcp=[<i>codepage number</i>]</dt> 
<dd>[Extra options for Zip format]: <br/> Use <i>codepage number</i> for internal file name encoding in the archive file. When 7-Zip detects legacy (MS-DOS etc.) Zip format, 7-Zip automatically choose suitable legacy encoding codepage number for internal file name encoding by your current locale, and converts to UTF-8 for external file name encoding. If automatic codepage chooser fails, use this option to manually set codepage number. <br/> (example): Use &quot;-mcp=437&quot; for CP437</dd>
</dl> <dl> 
<dt>-o{<i>Directory</i>}</dt> 
<dd>set Output directory</dd> 
<dt>-p{<i>Password</i>}</dt> 
<dd>set Password</dd> 
<dt>-r[-|0]</dt> 
<dd>Recurse subdirectories for name search</dd> 
<dt>-sa{a|e|s}</dt> 
<dd>set Archive name mode</dd> 
<dt>-scc{UTF-8|WIN|DOS}</dt> 
<dd>set charset for for console input/output</dd> 
<dt>-scs{UTF-8|UTF-16LE|UTF-16BE|WIN|DOS|{<i>id</i>}}</dt> 
<dd>set charset for list files</dd> 
<dt>-scrc[CRC32|CRC64|SHA1|SHA256|*]</dt> 
<dd>set hash function for <b>x</b>, <b>e</b>, <b>h</b> commands</dd> 
<dt>-sdel</dt> 
<dd>delete files after compression</dd> 
<dt>-seml[.]</dt> 
<dd>send archive by email</dd> 
<dt>-sfx[{<i>name</i>}]</dt> 
<dd>Create SFX archive</dd> 
<dt>-si[{<i>name</i>}]</dt> 
<dd>read data from stdin</dd> 
<dt>-slp</dt> 
<dd>set Large Pages mode</dd> 
<dt>-slt</dt> 
<dd>show technical information for <b>l</b> (List) command</dd> 
<dt>-snh</dt> 
<dd>store hard links as links</dd> 
<dt>-snl</dt> 
<dd>store symbolic links as links</dd> 
<dt>-sni</dt> 
<dd>store NT security information</dd> 
<dt>-sns[-]</dt> 
<dd>store NTFS alternate streams</dd> 
<dt>-so</dt> 
<dd>write data to stdout</dd> 
<dt>-spd</dt> 
<dd>disable wildcard matching for file names</dd> 
<dt>-spe</dt> 
<dd>eliminate duplication of root folder for extract command</dd> 
<dt>-spf</dt> 
<dd>use fully qualified file paths</dd> 
<dt>-spo{d|c|r}</dt> 
<dd>specifies the path generation mode for the output directory for archive extraction. The output directory path is generated from the path specified in the -o{<i>dir_path</i>} switch and the name of the archive being unpacked.</dd>
</dl> <dl> 
<dt>-spod</dt> 
<dd>for Linux/Posix/macOS: -o{<i>dir_path</i>} specifies the direct path to the output directory. The asterisk (*) character in {<i>dir_path</i>} will not be replaced by the archive name.</dd> 
<dt>-spoc</dt> 
<dd>7-Zip will concatenate the path specified in -o{<i>dir_path</i>} with the archive name to form the final path to the output directory.</dd> 
<dt>-spor</dt> 
<dd>7-Zip will replace asterisk (*) character in the path specified in the -o{<i>dir_path</i>} with the archive name. This is the default option.</dd>
</dl> <dl> 
<dt>-ssc[-]</dt> 
<dd>set sensitive case mode</dd> 
<dt>-sse</dt> 
<dd>stop archive creating, if it can't open some input file</dd> 
<dt>-ssp</dt> 
<dd>do not change Last Access Time of source files while archiving</dd> 
<dt>-ssw</dt> 
<dd>compress shared files</dd> 
<dt>-stl</dt> 
<dd>set archive timestamp from the most recently modified file</dd> 
<dt>-stm{<i>HexMask</i>}</dt> 
<dd>set CPU thread affinity mask (hexadecimal number)</dd> 
<dt>-stx{<i>Type</i>}</dt> 
<dd>exclude archive type</dd> 
<dt>-t{<i>Type</i>}</dt> 
<dd>Set type of archive</dd> 
<dt>-u[-][p<i>#</i>][q<i>#</i>][r<i>#</i>][x<i>#</i>][y<i>#</i>][z<i>#</i>][!<i>newArchiveName</i>]</dt> 
<dd>Update options</dd> 
<dt>-v{<i>Size</i>}[b|k|m|g]</dt> 
<dd>Create volumes</dd> 
<dt>-w[{<i>path</i>}]</dt> 
<dd>assign Work directory. Empty path means a temporary directory</dd> 
<dt>-x[r[-|0]]{@<i>listfile</i>|!<i>wildcard</i>}</dt> 
<dd>eXclude filenames</dd> 
<dt>-y</dt> 
<dd>assume Yes on all queries</dd>
</dl> <h2>SEE ALSO</h2>
<p>7-Zip <a href="https://www.7-zip.org/">https://www.7-zip.org/</a></p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2026 Igor Pavlov. <br/> Distributed under the LGPL-2.1+ license.</p>
