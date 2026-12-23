---

title: "gpgtar(1)"
name: "gpgtar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgtar/"
description: "gpgtar – Encrypt or sign files into an archive"
---

<p><b>gpgtar</b> - Encrypt or sign files into an archive</p> <h2>SYNOPSIS</h2>
<pre><code>gpgtar [options] filename1 [ filename2,
    ... ] directory1 [ directory2, ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgtar</b> encrypts or signs files into an archive. It is an gpg-ized tar using the same format as used by PGP's PGP Zip.</p>
 <h2>OPTIONS</h2>
<p><b>gpgtar</b> understands these options:</p>

<dl> 
<dt><b>--create</b></dt> 
<dd>Put given files and directories into a vanilla ``ustar'' archive.  </dd> 
<dt><b>--extract</b></dt> 
<dd>Extract all files from a vanilla ``ustar'' archive. If no file name is given (or it is &quot;-&quot;) the archive is taken from stdin.  </dd> 
<dt><b>--encrypt</b></dt> 
 
<dt><b>-e</b></dt> 
<dd>Encrypt given files and directories into an archive. This option may be combined with option <b>--symmetric</b> for an archive that may be decrypted via a secret key or a passphrase.  </dd> 
<dt><b>--decrypt</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Extract all files from an encrypted archive. If no file name is given (or it is &quot;-&quot;) the archive is taken from stdin.  </dd> 
<dt><b>--sign</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>Make a signed archive from the given files and directories. This can be combined with option <b>--encrypt</b> to create a signed and then encrypted archive.  </dd> 
<dt><b>--list-archive</b></dt> 
 
<dt><b>-t</b></dt> 
<dd>List the contents of the specified archive. If no file name is given (or it is &quot;-&quot;) the archive is taken from stdin.  </dd> 
<dt><b>--symmetric</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Encrypt with a symmetric cipher using a passphrase. The default symmetric cipher used is AES-128, but may be chosen with the <b>--cipher-algo</b> option to <b>gpg</b>.  </dd> 
<dt><b>--recipient <i>user</i></b></dt> 
 
<dt><b>-r <i>user</i></b></dt> 
<dd>Encrypt for user id <i>user</i>. For details see <b>gpg</b>.  </dd> 
<dt><b>--local-user <i>user</i></b></dt> 
 
<dt><b>-u <i>user</i></b></dt> 
<dd>Use <i>user</i> as the key to sign with. For details see <b>gpg</b>.  </dd> 
<dt><b>--output <i>file</i></b></dt> 
 
<dt><b>-o <i>file</i></b></dt> 
<dd>Write the archive to the specified file <i>file</i>.  </dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--quiet</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--skip-crypto</b></dt> 
<dd>Skip all crypto operations and create or extract vanilla ``ustar'' archives.  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not actually output the extracted files.  </dd> 
<dt><b>--directory <i>dir</i></b></dt> 
 
<dt><b>-C <i>dir</i></b></dt> 
<dd>Extract the files into the directory <i>dir</i>. The default is to take the directory name from the input filename. If no input filename is known a directory named ‘<i>GPGARCH</i>’ is used. For tarball creation, switch to directory <i>dir</i> before performing any operations.  </dd> 
<dt><b>--files-from <i>file</i></b></dt> 
 
<dt><b>-T <i>file</i></b></dt> 
<dd>Take the file names to work from the file <i>file</i>; one file per line.  </dd> 
<dt><b>--null</b></dt> 
<dd>Modify option <b>--files-from</b> to use a binary nul instead of a linefeed to separate file names.  </dd> 
<dt><b>--utf8-strings</b></dt> 
<dd>Assume that the file names read by <b>--files-from</b> are UTF-8 encoded. This option has an effect only on Windows where the active code page is otherwise assumed.  </dd> 
<dt><b>--openpgp</b></dt> 
<dd>This option has no effect because OpenPGP encryption and signing is the default.  </dd> 
<dt><b>--cms</b></dt> 
<dd>This option is reserved and shall not be used. It will eventually be used to encrypt or sign using the CMS protocol; but that is not yet implemented.  </dd> 
<dt><b>--batch</b></dt> 
<dd>Use batch mode. Never ask but use the default action. This option is passed directly to <b>gpg</b>.  </dd> 
<dt><b>--yes</b></dt> 
<dd>Assume &quot;yes&quot; on most questions. Often used together with <b>--batch</b> to overwrite existing files. This option is passed directly to <b>gpg</b>.  </dd> 
<dt><b>--no</b></dt> 
<dd>Assume &quot;no&quot; on most questions. This option is passed directly to <b>gpg</b>.  </dd> 
<dt><b>--require-compliance</b></dt> 
<dd>This option is passed directly to <b>gpg</b>.  </dd> 
<dt><b>--status-fd <i>n</i></b></dt> 
<dd>Write special status strings to the file descriptor <i>n</i>. See the file DETAILS in the documentation for a listing of them.  </dd> 
<dt><b>--with-log</b></dt> 
<dd>When extracting an encrypted tarball also write a log file with the gpg output to a file named after the extraction directory with the suffix &quot;.log&quot;.  </dd> 
<dt><b>--set-filename <i>file</i></b></dt> 
<dd>Use the last component of <i>file</i> as the output directory. The default is to take the directory name from the input filename. If no input filename is known a directory named ‘<i>GPGARCH</i>’ is used. This option is deprecated in favor of option <b>--directory</b>.  </dd> 
<dt><b>--no-compress</b></dt> 
<dd>This option tells gpg to disable compression (i.e. using option -z0). It is useful for archiving only large files which are already compressed (e.g. a set of videos).  </dd> 
<dt><b>--gpg <i>gpgcmd</i></b></dt> 
<dd>Use the specified command <i>gpgcmd</i> instead of <b>gpg</b>.  </dd> 
<dt><b>--gpg-args <i>args</i></b></dt> 
<dd>Pass the specified extra options to <b>gpg</b>.  </dd> 
<dt><b>--tar-args <i>args</i></b></dt> 
<dd>Assume <i>args</i> are standard options of the command <b>tar</b> and parse them. The only supported tar options are &quot;--directory&quot;, &quot;--files-from&quot;, and &quot;--null&quot; This is an obsolete options because those supported tar options can also be given directly.  </dd> 
<dt><b>--tar <i>command</i></b></dt> 
<dd>This is a dummy option for backward compatibility.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help page and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Encrypt the contents of directory ‘<i>mydocs</i>’ for user Bob to file ‘<i>test1</i>’:</p>
 <pre>gpgtar --encrypt --output test1 -r Bob mydocs</pre> 
<p>List the contents of archive ‘<i>test1</i>’:</p>
 <pre>gpgtar --list-archive test1</pre> 
 <h2>DIAGNOSTICS</h2>
<p>The program returns 0 if everything was fine, 1 otherwise.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1),</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
