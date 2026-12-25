---
title: "curlopt_quote(3)"
name: "curlopt_quote"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_quote/"
description: "curlopt_quote – (S)FTP commands to run before transfer"
---

<p>CURLOPT_QUOTE – (S)FTP commands to run before transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_QUOTE,
                          struct curl_slist *cmds);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of FTP or SFTP commands to pass to the server prior to your request. This is done before any other commands are issued (even before the CWD command for FTP). The linked list should be a fully valid list of 'struct curl_slist' structs properly filled in with text strings. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to append strings (commands) to the list, and clear the entire list afterwards with <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i>.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again. libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p>
<p>When speaking to an FTP server, prefix the command with an asterisk (*) to make libcurl continue even if the command fails as by default libcurl stops at first failure.</p>
<p>The set of valid FTP commands depends on the server (see RFC 959 for a list of mandatory commands).</p>
<p>libcurl does not inspect, parse or &quot;understand&quot; the commands passed to the server using this option. If you change connection state, working directory or similar using quote commands, libcurl does not know about it.</p>
<p>The path arguments for FTP or SFTP should use double quotes to distinguish a space from being the parameter separator or being a part of the path. For example, rename with sftp using a quote command like this:</p>

<pre>rename &quot;test/_upload.txt&quot; &quot;test/Hello World.txt&quot;</pre>
<p>For SFTP, filenames must be provided within double quotes to embed spaces, backslashes, quotes or double quotes. Within double quotes the following escape sequences are available for that purpose: \,</p> <h2>SFTP commands</h2>
<dl> 
<dt>atime date file</dt> 
<dd>The atime command sets the last access time of the file named by the file operand. The date expression can be all sorts of date strings, see the <i><a href="/docs/linux/man/3-curl_getdate/">curl_getdate</a>(3)</i> man page for date expression details. (Added in 7.73.0)</dd> 
<dt>chgrp group file</dt> 
<dd>The chgrp command sets the group ID of the file named by the file operand to the group ID specified by the group operand. The group operand is a decimal integer group ID.</dd> 
<dt>chmod mode file</dt> 
<dd>The chmod command modifies the file mode bits of the specified file. The mode operand is an octal integer mode number.</dd> 
<dt>chown user file</dt> 
<dd>The chown command sets the owner of the file named by the file operand to the user ID specified by the user operand. The user operand is a decimal integer user ID.</dd> 
<dt>ln source_file target_file</dt> 
<dd>The <b>ln</b> and <b>symlink</b> commands create a symbolic link at the target_file location pointing to the source_file location.</dd> 
<dt>mkdir directory_name</dt> 
<dd>The mkdir command creates the directory named by the directory_name operand.</dd> 
<dt>mtime date file</dt> 
<dd>The mtime command sets the last modification time of the file named by the file operand. The date expression can be all sorts of date strings, see the <i><a href="/docs/linux/man/3-curl_getdate/">curl_getdate</a>(3)</i> man page for date expression details. (Added in 7.73.0)</dd> 
<dt>pwd</dt> 
<dd>The <b>pwd</b> command returns the absolute path of the current working directory.</dd> 
<dt>rename source target</dt> 
<dd>The rename command renames the file or directory named by the source operand to the destination path named by the target operand.</dd> 
<dt>rm file</dt> 
<dd>The rm command removes the file specified by the file operand.</dd> 
<dt>rmdir directory</dt> 
<dd>The rmdir command removes the directory entry specified by the directory operand, provided it is empty.</dd> 
<dt>statvfs file</dt> 
<dd>The statvfs command returns statistics on the file system in which specified file resides.</dd> 
<dt>symlink source_file target_file</dt> 
<dd>See ln.</dd>
</dl> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_slist *cmdlist = NULL;
  cmdlist = curl_slist_append(cmdlist, &quot;RNFR source-name&quot;);
  cmdlist = curl_slist_append(cmdlist, &quot;RNTO new-name&quot;);
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    /* pass in the FTP commands to run before the transfer */
    curl_easy_setopt(curl, CURLOPT_QUOTE, cmdlist);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  curl_slist_free_all(cmdlist);
}</pre> <h2>HISTORY</h2>
<p>SFTP support added in 7.16.3. *-prefix for SFTP added in 7.24.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_dirlistonly/">CURLOPT_DIRLISTONLY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postquote/">CURLOPT_POSTQUOTE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_prequote/">CURLOPT_PREQUOTE</a></b>(3)</p>
