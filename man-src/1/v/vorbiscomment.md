---

title: "vorbiscomment(1)"
name: "vorbiscomment"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vorbiscomment/"
description: "vorbiscomment – List or edit comments in Ogg Vorbis files"
---

<p>vorbiscomment – List or edit comments in Ogg Vorbis files</p>
 <h2>SYNOPSIS</h2>
<pre><code>vorbiscomment [-l] [-R] [-e]
    file.ogg
  
  vorbiscomment -a [ -c commentfile | -t
    “name=value” | -d “name=value” ] [-q]
    [-R] [-e] in.ogg [out.ogg]
  
  vorbiscomment -w [ -c commentfile | -t
    “name=value” ] [-q] [-R] [-e]
    in.ogg [out.ogg]</code></pre><h2>DESCRIPTION</h2>
<p><b>vorbiscomment</b> Reads, modifies, and appends Ogg Vorbis audio file metadata tags.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-a, --append</dt> 
<dd>Updates comments.</dd> 
<dt>-c file, --commentfile file</dt> 
<dd>Take comments from a file. The file is the same format as is output by the the -l option or given to the -t option: one element per line in 'tag=value' format. If the file is /dev/null and -w was passed, the existing comments will be removed.</dd> 
<dt>-h, --help</dt> 
<dd>Show command help.</dd> 
<dt>-l, --list</dt> 
<dd>List the comments in the Ogg Vorbis file.</dd> 
<dt>-q, --quiet</dt> 
<dd>Quiet mode. No messages are displayed.</dd> 
<dt>-t 'name=value', --tag 'name=value'</dt> 
<dd>Specify a new tag on the command line. Each tag is given as a single string. The part before the '=' is treated as the tag name and the part after as the value.</dd> 
<dt>-d 'name[=value]', --rm 'name[=value]'</dt> 
<dd>Specify a tag on the command line for removal. Each tag is given as a single string. The part before the '=' is treated as the tag name and the part after as the value. If no value is given all tags are deleted with the given name. Otherwise only those with matching values are deleted.</dd> 
<dt>-w, --write</dt> 
<dd>Replace comments with the new set given either on the command line with -t or from a file with -c. If neither -c nor -t is given, the new set will be read from the standard input.</dd> 
<dt>-R, --raw</dt> 
<dd>Read and write comments in UTF-8, rather than converting to the user's character set.</dd> 
<dt>-e, --escapes</dt> 
<dd>Quote/unquote newlines and backslashes in the comments. This ensures every comment is exactly one line in the output (or input), allowing to filter and round-trip them. Without it, you can only write multi-line comments by using -t and you can't reliably distinguish them from multiple one-line comments. <p>Supported escapes are c-style &quot;\n&quot;, &quot;\r&quot;, &quot;\\&quot; and &quot;\0&quot;. A backslash followed by anything else is an error.</p> <p>Note: currently, anything after the first &quot;\0&quot; is thrown away while writing. This is a bug -- the Vorbis format can safely store null characters, but most other tools wouldn't handle them anyway.</p> </dd> 
<dt>-V, --version</dt> 
<dd>Display the version of vorbiscomment.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To just see what comment tags are in a file:</p>
<p> <br/> vorbiscomment -l file.ogg</p>
<p>To edit those comments:</p>
<p> <br/> vorbiscomment -l file.ogg &gt; file.txt <br/> [edit the comments in file.txt to your satisfaction] <br/> vorbiscomment -w -c file.txt file.ogg newfile.ogg</p>
<p>To simply add a comment:</p>
<p> <br/> vorbiscomment -a -t 'ARTIST=No One You Know' file.ogg newfile.ogg</p>
<p>To add a set of comments from the standard input:</p>
<p> <br/> vorbiscomment -a file.ogg <br/> ARTIST=No One You Know <br/> ALBUM=The Famous Album <br/> &lt;ctrl-d&gt;</p>
 <h2>TAG FORMAT</h2>
<p>See https://xiph.org/vorbis/doc/v-comment.html for documentation on the Ogg Vorbis tag format, including a suggested list of canonical tag names.</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Program Authors:</dt> 
<dd>Michael Smith &lt;msmith@xiph.org&gt; <br/> Ralph Giles &lt;giles@xiph.org&gt;  </dd> 
<dt>Manpage Author:</dt> 
<dd>Christopher L Cheney &lt;ccheney@debian.org&gt;  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1), <b><a href="/docs/linux/man/1-oggdec/">oggdec</a></b>(1), <b><a href="/docs/linux/man/1-ogg123/">ogg123</a></b>(1), <b><a href="/docs/linux/man/1-ogginfo/">ogginfo</a></b>(1)</p>
