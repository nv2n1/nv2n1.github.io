---

title: "zipcloak(1)"
name: "zipcloak"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipcloak/"
description: "zipcloak – encrypt entries in a zipfile"
---

<p>zipcloak – encrypt entries in a zipfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>zipcloak [-d] [-b path] [-h]
    [-v] [-L] zipfile</code></pre><h2>ARGUMENTS</h2><p>zipfile Zipfile to encrypt entries in</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b path</b></dt> 
 
<dt><b>--temp-path path</b></dt> 
<dd>Use the directory given by path for the temporary zip file.  </dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--decrypt</b></dt> 
<dd>Decrypt encrypted entries (copy if given wrong password).  </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help </b></dt> 
<dd>Show a short help.  </dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--license</b></dt> 
<dd>Show software license.  </dd> 
<dt><b>-O path</b></dt> 
 
<dt><b>--output-file zipfile</b></dt> 
<dd>Write output to new archive zipfile, leaving original archive as is.  </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Quiet operation. Suppresses some informational messages.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show version information.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>zipcloak</i> encrypts all unencrypted entries in the zipfile. This is the default action.</p>

<dl> 
<dt>The -d option is used to decrypt encrypted entries in the zipfile.</dt> 
 
<dt><i>zipcloak </i><b>uses original zip encryption which is considered weak.</b></dt> 
 
<dt>Note:</dt> 
<dd>The encryption code of this program is not copyrighted and is put in the public domain. It was originally written in Europe and can be freely distributed from any country including the U.S.A. (Previously if this program was imported into the U.S.A, it could not be re-exported from the U.S.A to another country.) See the file README.CR included in the source distribution for more on this. Otherwise, the Info-ZIP license applies.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To be added.</p>
 <h2>BUGS</h2>
<p>Large files (&gt; 2 GB) and large archives not yet supported.</p>
<p>Split archives not yet supported. A work around is to convert the split archive to a single-file archive using <i>zip</i> and then use <i>zipcloak</i> on the single-file archive. If needed, the resulting archive can then be split again using <i>zip</i>.</p>

 <h2>SEE ALSO</h2>
<p>zip(1), <a href="/docs/linux/man/1-unzip/">unzip</a>(1)</p> <h2>AUTHOR</h2>
<p>Info-ZIP</p>
