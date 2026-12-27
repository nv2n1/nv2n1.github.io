---
title: "phar8.5.phar(1)"
name: "phar8-5-phar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phar8-5-phar/"
description: "phar, phar.phar – PHAR (PHP archive) command line tool"
---

<p>phar, phar.phar – PHAR (PHP archive) command line tool</p> <h2>SYNOPSIS</h2>
<pre><code>phar &lt;command&gt; [options] ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PHAR</b> file format provides a way to put entire PHP applications into a single file called a &quot;phar&quot; (PHP Archive) for easy distribution and installation.</p>
<p>With the <b>phar</b> command you can create, update or extract PHP archives.</p>
<p>Commands: add compress delete extract help help-list info list meta-del meta-get meta-set pack sign stub-get stub-set tree version</p>
 <h2>add command</h2>
<p>Add entries to a PHAR package.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd> 
<dt><b>...</b></dt> 
<dd>Any number of input files and directories. If -i is in use then ONLY files and matching the given regular expression are being packed. If -x is given then files matching that regular expression are NOT being packed.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-a <i>alias</i></b></dt> 
<dd>Provide an <i>alias</i> name for the phar file.</dd> 
<dt><b>-c <i>algo</i></b></dt> 
<dd>Compression algorithm (see <small><b>COMPRESSION</b></small> )</dd> 
<dt><b>-i <i>regex</i></b></dt> 
<dd>Specifies a regular expression for input files.</dd> 
<dt><b>-l <i>level</i></b></dt> 
<dd>Number of preceding subdirectories to strip from file entries</dd> 
<dt><b>-x <i>regex</i></b></dt> 
<dd>Regular expression for input files to exclude.  </dd>
</dl> <h2>compress command</h2>
<p>Compress or uncompress all files or a selected entry.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-c <i>algo</i></b></dt> 
<dd>Compression algorithm (see <small><b>COMPRESSION</b></small> )</dd> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-e <i>entry</i></b></dt> 
<dd>Name of <i>entry</i> to work on (must include PHAR internal directory name if any).  </dd>
</dl> <h2>delete command</h2>
<p>Delete entry from a PHAR archive</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-e <i>entry</i></b></dt> 
<dd>Name of <i>entry</i> to work on (must include PHAR internal directory name if any).</dd> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.  </dd>
</dl> <h2>extract command</h2>
<p>Extract a PHAR package to a directory.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-i <i>regex</i></b></dt> 
<dd>Specifies a regular expression for input files.</dd> 
<dt><b>-x <i>regex</i></b></dt> 
<dd>Regular expression for input files to exclude.</dd> 
<dt><b>...</b></dt> 
<dd>Directory to extract to (defaults to '.').  </dd>
</dl> <h2>help command</h2>
<p>This help or help for a selected command.</p>
<p>Optional arguments:</p>
<dl> 
<dt><b>...</b></dt> 
<dd>Optional command to retrieve help for.  </dd>
</dl> <h2>help-list command</h2>
<p>Lists available commands.</p>
 <h2>info command</h2>
<p>Get information about a PHAR package.</p>
<p>By using -k it is possible to return a single value.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-k <i>index</i></b></dt> 
<dd>Subscription <i>index</i> to work on.  </dd>
</dl> <h2>list command</h2>
<p>List contents of a PHAR archive.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-i <i>regex</i></b></dt> 
<dd>Specifies a regular expression for input files.</dd> 
<dt><b>-x <i>regex</i></b></dt> 
<dd>Regular expression for input files to exclude.  </dd>
</dl> <h2>meta-del command</h2>
<p>Delete meta information of a PHAR entry or a PHAR package.</p>
<p>If -k is given then the metadata is expected to be an array and the given index is being deleted.</p>
<p>If something was deleted the return value is 0 otherwise it is 1.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-e <i>entry</i></b></dt> 
<dd>Name of <i>entry</i> to work on (must include PHAR internal directory name if any).</dd> 
<dt><b>-k <i>index</i></b></dt> 
<dd>Subscription <i>index</i> to work on.  </dd>
</dl> <h2>meta-get command</h2>
<p>Get meta information of a PHAR entry or a PHAR package in serialized from. If no output file is specified for meta data then stdout is being used. You can also specify a particular index using -k. In that case the metadata is expected to be an array and the value of the given index is returned using echo rather than using serialize. If that index does not exist or no meta data is present then the return value is 1.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-e <i>entry</i></b></dt> 
<dd>Name of <i>entry</i> to work on (must include PHAR internal directory name if any).</dd> 
<dt><b>-k <i>index</i></b></dt> 
<dd>Subscription <i>index</i> to work on.  </dd>
</dl> <h2>meta-set command</h2>
<p>Set meta data of a PHAR entry or a PHAR package using serialized input. If no input file is specified for meta data then stdin is being used. You can also specify a particular index using -k. In that case the metadata is expected to be an array and the value of the given index is being set. If the metadata is not present or empty a new array will be created. If the metadata is present and a flat value then the return value is 1. Also using -k the input is been taken directly rather then being serialized.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd> 
<dt><b>-m <i>meta</i></b></dt> 
<dd>Meta data to store with entry (serialized php data).</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-e <i>entry</i></b></dt> 
<dd>Name of <i>entry</i> to work on (must include PHAR internal directory name if any).</dd> 
<dt><b>-k <i>index</i></b></dt> 
<dd>Subscription <i>index</i> to work on.  </dd>
</dl> <h2>pack command</h2>
<p>Pack files into a PHAR archive.</p>
<p>When using -s &lt;stub&gt;, then the stub file is being excluded from the list of input files/dirs.To create an archive that contains PEAR class PHP_Archive then point -p argument to PHP/Archive.php.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd> 
<dt><b>...</b></dt> 
<dd>Any number of input files and directories. If -i is in use then ONLY files and matching the given regular expression are being packed. If -x is given then files matching that regular expression are NOT being packed.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-a <i>alias</i></b></dt> 
<dd>Provide an <i>alias</i> name for the phar file.</dd> 
<dt><b>-b <i>bang</i></b></dt> 
<dd>Hash-bang line to start the archive (e.g. #!/usr/bin/php). The hash mark itself '#!' and the newline character are optional.</dd> 
<dt><b>-c <i>algo</i></b></dt> 
<dd>Compression algorithm (see <small><b>COMPRESSION</b></small> )</dd> 
<dt><b>-h <i>hash</i></b></dt> 
<dd>Selects the <i>hash</i> algorithm (see <small><b>HASH</b></small> )</dd> 
<dt><b>-i <i>regex</i></b></dt> 
<dd>Specifies a regular expression for input files.</dd> 
<dt><b>-l <i>level</i></b></dt> 
<dd>Number of preceding subdirectories to strip from file entries</dd> 
<dt><b>-p <i>loader</i></b></dt> 
<dd>Location of PHP_Archive class file (pear list-files PHP_Archive).You can use '0' or '1' to locate it automatically using the mentioned pear command. When using '0' the command does not error out when the class file cannot be located. This switch also adds some code around the stub so that class PHP_Archive gets registered as phar:// stream wrapper if necessary. And finally this switch will add the file phar.inc from this package and load it to ensure class Phar is present.</dd> 
<dt><b>-s <i>stub</i></b></dt> 
<dd>Select the <i>stub</i> file.</dd> 
<dt><b>-x <i>regex</i></b></dt> 
<dd>Regular expression for input files to exclude.</dd> 
<dt><b>-y <i>key</i></b></dt> 
<dd>Private <i>key</i> for OpenSSL signing.  </dd>
</dl> <h2>sign command</h2>
<p>Set signature hash algorithm.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd> 
<dt><b>-h <i>hash</i></b></dt> 
<dd>Selects the <i>hash</i> algorithm (see <small><b>HASH</b></small> )</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-y <i>key</i></b></dt> 
<dd>Private <i>key</i> for OpenSSL signing.  </dd>
</dl> <h2>stub-get command</h2>
<p>Get the stub of a PHAR file. If no output file is specified as stub then stdout is being used.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-s <i>stub</i></b></dt> 
<dd>Select the <i>stub</i> file.  </dd>
</dl> <h2>stub-set command</h2>
<p>Set the stub of a PHAR file. If no input file is specified as stub then stdin is being used.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-b <i>bang</i></b></dt> 
<dd>Hash-bang line to start the archive (e.g. #!/usr/bin/php). The hash mark itself '#!' and the newline character are optional.</dd> 
<dt><b>-p <i>loader</i></b></dt> 
<dd>Location of PHP_Archive class file (pear list-files PHP_Archive).You can use '0' or '1' to locate it automatically using the mentioned pear command. When using '0' the command does not error out when the class file cannot be located. This switch also adds some code around the stub so that class PHP_Archive gets registered as phar:// stream wrapper if necessary. And finally this switch will add the file phar.inc from this package and load it to ensure class Phar is present.</dd> 
<dt><b>-s <i>stub</i></b></dt> 
<dd>Select the <i>stub</i> file.  </dd>
</dl> <h2>tree command</h2>
<p>Get a directory tree for a PHAR archive.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f <i>file</i></b></dt> 
<dd>Specifies the phar <i>file</i> to work on.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-i <i>regex</i></b></dt> 
<dd>Specifies a regular expression for input files.</dd> 
<dt><b>-x <i>regex</i></b></dt> 
<dd>Regular expression for input files to exclude.  </dd>
</dl> <h2>version command</h2>
<p>Get information about the PHAR environment and the tool version.</p>
 <h2>COMPRESSION</h2>
<p>Algorithms:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>No compression</dd> 
<dt><b>none</b></dt> 
<dd>No compression</dd> 
<dt><b>auto</b></dt> 
<dd>Automatically select compression algorithm</dd> 
<dt><b>gz</b></dt> 
<dd>GZip compression</dd> 
<dt><b>gzip</b></dt> 
<dd>GZip compression</dd> 
<dt><b>bz2</b></dt> 
<dd>BZip2 compression</dd> 
<dt><b>bzip2</b></dt> 
<dd>BZip2 compression  </dd>
</dl> <h2>HASH</h2>
<p>Algorithms:</p>
<dl> 
<dt><b>md5</b></dt> 
<dd>MD5</dd> 
<dt><b>sha1</b></dt> 
<dd>SHA1</dd> 
<dt><b>sha256</b></dt> 
<dd>SHA256</dd> 
<dt><b>sha512</b></dt> 
<dd>SHA512</dd> 
<dt><b>openssl</b></dt> 
<dd>OpenSSL using SHA-1</dd> 
<dt><b>openssl_sha256</b></dt> 
<dd>OpenSSL using SHA-256</dd> 
<dt><b>openssl_sha512</b></dt> 
<dd>OpenSSL using SHA-512  </dd>
</dl> <h2>SEE ALSO</h2>
<p>For a more or less complete description of PHAR look here:</p>
<p><b>https://www.php.net/phar</b></p> <h2>BUGS</h2>
<p>You can view the list of known bugs or report any new bug you found at:</p>
<p><b>https://github.com/php/php-src/issues</b></p> <h2>AUTHORS</h2>
<p>The PHP Group: Thies C. Arntzen, Stig Bakken, Andi Gutmans, Rasmus Lerdorf, Sam Ruby, Sascha Schumann, Zeev Suraski, Jim Winstead, Andrei Zmievski.</p>
<p>Work for the PHP archive was done by Gregory Beaver, Marcus Boerger.</p>
<p>A List of active developers can be found here:</p>
<p><b>https://www.php.net/credits.php</b></p>
<p>And last but not least PHP was developed with the help of a huge amount of contributors all around the world.</p> <h2>VERSION INFORMATION</h2>
<p>This manpage describes <b>phar</b>, version 8.5.9.</p> <h2>COPYRIGHT</h2>
<p>Copyright © The PHP Group</p>
<p>This source file is subject to version 3.01 of the PHP license, that is bundled with this package in the file LICENSE, and is available through the world-wide-web at the following url:</p>
<p><b>https://www.php.net/license/3_01.txt</b></p>
<p>If you did not receive a copy of the PHP license and are unable to obtain it through the world-wide-web, please send a note to <b>license@php.net</b> so we can mail you a copy immediately.</p>
