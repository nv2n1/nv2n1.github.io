---
title: "gost12-512-hash(1)"
name: "gost12-512-hash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gost12-512-hash/"
description: "rhash – calculate/check CRC32, MD5, SHA1, GOST, TTH, BTIH or other message digests."
---

<p>rhash – calculate/check CRC32, MD5, SHA1, GOST, TTH, BTIH or other message digests.</p> <h2>SYNOPSIS</h2>
<pre><code>rhash [ option ]... [ file ]...</code></pre><h2>DESCRIPTION</h2>
<p><b>RHash</b> (Recursive Hasher) computes and verifies various message digests and checksums of files. Supported hash algorithms include CRC32, CRC32C, MD4, MD5, SHA1, SHA256, SHA512, SHA3, Tiger, DC++ TTH, BTIH, AICH, ED2K, GOST R 34.11-*, RIPEMD-160, HAS-160, BLAKE2s/BLAKE2b, BLAKE3, EDON-R 256/512, Whirlpool, Snefru-128/256.</p>
<p>The program can create and verify Magnet links and eDonkey ed2k:// links, see --magnet and --ed2k-link options.</p>
<p>A dash string parameter `-' is interpreted as the standard input stream (stdin).</p>
<p>By default <b>rhash</b> prints sums in SFV format with CRC32 checksum only. The format can be changed by options --bsd, --magnet, --simple, --printf, --template. To output all sums use the `-a' option.</p>
 <h2>PROGRAM MODE OPTIONS</h2>
<p>The default mode is to print checksums for all files and directory trees specified by command line. The mode can be changed by the following options.</p>
<dl> 
<dt>-c, --check</dt> 
<dd>Check hash files specified by command line. RHash can verify hash files in SFV and BSD formats, MD5 and SHA1 files format and text files containing magnet or ed2k links (one link per line). Empty lines and lines starting with `;' or `#' are ignored. <p>RHash can verify hash files generated without --printf and --template formatting options.</p> <p>If the hash algorithm is not specified by command line options then RHash tries to detect algorithm from the extension of the hash file. If detection fails, then all hash function of the same hash length are calculated, and that significally slows down files verification. To speed up verification, in such case, explicitly specify the hash algorithm in the command line.</p> </dd> 
<dt>-u, --update=&lt;hash-file&gt;</dt> 
<dd>Update the specified hash file by computing message digests for files listed in command arguments that aren't present in it. New digests are appended in the format specified by formatting options. <p>With --recursive, updates the hash file using files from entire directory trees. With --check, verifies existing digests before updating.</p> </dd> 
<dt>--missing=&lt;hash-file&gt;</dt> 
<dd>List files from the hash file that are missing or inaccessible in the filesystem.</dd> 
<dt>--unverified=&lt;hash-file&gt;</dt> 
<dd>List command-line files missing from the given hash file (unverified files). With --recursive, checks entire directory trees for unverified files.</dd> 
<dt>-k, --check-embedded</dt> 
<dd>Verify files by crc32 sum embedded in their names.</dd> 
<dt>--torrent</dt> 
<dd>Create a torrent file for each processed file.</dd> 
<dt>-h, --help</dt> 
<dd>Help: print help screen and exit.</dd> 
<dt>-V, --version</dt> 
<dd>Version: print version and exit.</dd> 
<dt>-B, --benchmark</dt> 
<dd>Run benchmark for the selected hash algorithm(s).  </dd>
</dl> <h2>HASH ALGORITHMS OPTIONS</h2>
<dl> 
<dt>-C, --crc32</dt> 
<dd>CRC32: Select CRC32 checksum algorithm.</dd> 
<dt>--crc32c</dt> 
<dd>CRC32C: Select CRC32C checksum algorithm.</dd> 
<dt>--md4</dt> 
<dd>MD4: Select MD4 hash function.</dd> 
<dt>-M, --md5</dt> 
<dd>MD5: Select MD5 hash function.</dd> 
<dt>-H, --sha1</dt> 
<dd>SHA1: Select SHA1 hash function.</dd> 
<dt>--sha224, --sha256, --sha384, --sha512</dt> 
<dd>Select specified SHA2 hash function.</dd> 
<dt>--sha3-224, --sha3-256, --sha3-384, --sha3-512</dt> 
<dd>Select specified SHA3 hash function.</dd> 
<dt>--tiger</dt> 
<dd>Tiger: Select Tiger hash function.</dd> 
<dt>-T, --tth</dt> 
<dd>TTH: Select DC++ TTH hash function.</dd> 
<dt>--btih</dt> 
<dd>BTIH: Select BitTorrent Info Hash.</dd> 
<dt>-A, --aich</dt> 
<dd>AICH: Select AICH hash function.</dd> 
<dt>-E, --ed2k</dt> 
<dd>ED2K: Select eDonkey 2000 hash function.</dd> 
<dt>-W, --whirlpool</dt> 
<dd>Whirlpool: Select Whirlpool hash function.</dd> 
<dt>-G, --gost12-256</dt> 
<dd>GOST-2012: Select 256-bit GOST R 34.11-2012, the Russian GOST standard hash function.</dd> 
<dt>--gost12-512</dt> 
<dd>GOST-2012: Select 512-bit GOST R 34.11-2012, the Russian GOST standard hash function.</dd> 
<dt>--gost94</dt> 
<dd>GOST-94: Select GOST R 34.11-94, the deprecated Russian hash function.</dd> 
<dt>--gost94-cryptopro</dt> 
<dd>GOST-94-CRYPTOPRO: Select the CryptoPro version of the deprecated Russian GOST R 34.11-94 hash function.</dd> 
<dt>--ripemd160</dt> 
<dd>RIPEMD-160: Select RIPEMD-160 hash function.</dd> 
<dt>--has160</dt> 
<dd>HAS-160: Select HAS-160 hash function.</dd> 
<dt>--snefru128, --snefru256</dt> 
<dd>SNEFRU: Select SNEFRU-128/256 hash function.</dd> 
<dt>--edonr256, --edonr512</dt> 
<dd>EDON-R: Select EDON-R 256/512 hash function.</dd> 
<dt>--blake2b, --blake2s</dt> 
<dd>BLAKE2: Select BLAKE2b/BLAKE2s hash function.</dd> 
<dt>--blake3</dt> 
<dd>BLAKE3: Select BLAKE3 hash function.  </dd> 
<dt>-a, --all</dt> 
<dd>Calculate all supported hash functions.</dd> 
<dt>--list-hashes</dt> 
<dd>List names of all supported hash functions, one per line.  </dd>
</dl> <h2>MISCELLANEOUS OPTIONS</h2>
<dl> 
<dt>-r, --recursive</dt> 
<dd>Recursively process directories, specified by command line.</dd> 
<dt>--follow</dt> 
<dd>Follow symbolic links when processing files or directories recursively.</dd> 
<dt>-m, --message=&lt;text&gt;</dt> 
<dd>Calculate message digests of the given text message.</dd> 
<dt>--file-list=&lt;file&gt;</dt> 
<dd>Process given file as a file-list. Lines of this file are interpreted as paths to files to be processed. Multiple file lists can be specified at command line.</dd> 
<dt>-v, --verbose</dt> 
<dd>Be verbose.</dd> 
<dt>--brief</dt> 
<dd>Print brief form of verification report (without a header and footer), when verifying a hash file.</dd> 
<dt>-P, --percents</dt> 
<dd>Show percents, while calculating or checking sums</dd> 
<dt>--skip-ok</dt> 
<dd>Don't print OK messages for successfully verified files.</dd> 
<dt>--ignore-missing</dt> 
<dd>Ignore missing files, while verifying a hash file.</dd> 
<dt>-i, --ignore-case</dt> 
<dd>Ignore case of filenames when updating crc files.</dd> 
<dt>--speed</dt> 
<dd>Print per-file and the total processing speed.</dd> 
<dt>-e, --embed-crc</dt> 
<dd>Rename files by inserting crc32 sum into name.</dd> 
<dt>--embed-crc-delimiter=&lt;delimiter&gt;</dt> 
<dd>Insert specified &lt;delimiter&gt; before a crc sum in the --embed-crc mode, default is white space. The &lt;delimiter&gt; can be a character or empty string.</dd> 
<dt>--path-separator=&lt;separator&gt;</dt> 
<dd>Use specified path separator to display paths. Only slash (`/') and backslash (`\') values are accepted.</dd> 
<dt>-q, --accept=&lt;list&gt;</dt> 
<dd>Set a comma‐delimited list of extensions of the files to process.</dd> 
<dt>--exclude=&lt;list&gt;</dt> 
<dd>Set a comma‐delimited list of extensions of the files to exclude from processing.</dd> 
<dt>-t, --crc-accept=&lt;list&gt;</dt> 
<dd>Set a comma‐delimited list of extensions of the hash files to verify.</dd> 
<dt>--max-depth=&lt;levels&gt;</dt> 
<dd>Descend at most &lt;levels&gt; (a non‐negative integer) levels of directories below the command line arguments. `--max-depth 0' means only apply the tests and actions to the command line arguments.</dd> 
<dt>-o, --output=&lt;file-path&gt;</dt> 
<dd>Set the file to output calculated message digests or verification results to.</dd> 
<dt>-l, --log=&lt;file-path&gt;</dt> 
<dd>Set the file to log errors and verbose information to.</dd> 
<dt>--openssl=&lt;list&gt;</dt> 
<dd>Specify which hash functions should be calculated using the OpenSSL library. The &lt;list&gt; is a comma delimited list of hash function names, but only those supported by openssl are allowed: md4, md5, sha1, sha2*, ripemd160 and whirlpool.</dd> 
<dt>--gost-reverse</dt> 
<dd>Reverse bytes in hexadecimal output of a GOST hash functions. The most significant byte of the message digest will be printed first. Default order is the least significant byte first.</dd> 
<dt>--bt-batch=&lt;file-path&gt;</dt> 
<dd>Turn on torrent batch mode (implies torrent mode). Calculates batch-torrent for the files specified at command line and saves the torrent file to the file-path. The option -r &lt;directory&gt; can be useful in this mode.</dd> 
<dt>--bt-private</dt> 
<dd>Generate torrent file or BTIH for a private BitTorrent tracker.</dd> 
<dt>--bt-transmission</dt> 
<dd>Generate torrent file or BTIH compatible with Transmission torrent client.</dd> 
<dt>--bt-piece-length</dt> 
<dd>Set the <i>piece length</i> value for torrent file.</dd> 
<dt>--bt-announce=&lt;announce-url&gt;</dt> 
<dd>Add a tracker announce URL to the created torrent file(s). Several URLs can be passed by specifying the option mutltiple times. This option doesn't change the BTIH message digest.</dd> 
<dt>--benchmark-raw</dt> 
<dd>Switch benchmark output format to be a machine‐readable tab‐delimited text with hash function name, speed, cpu clocks per byte. This option works only if the --benchmark option was specified.</dd> 
<dt>--no-detect-by-ext</dt> 
<dd>Do not detect hash function by an extension of hash file, in the --check mode.</dd> 
<dt>--no-path-escaping</dt> 
<dd>Turn off escape characters in file paths. The option can be specified in the default, check or update modes.</dd> 
<dt>-- (double dash)</dt> 
<dd>Mark the end of command line options. All parameters following the double dash are interpreted as files or directories. It is typically used to process filenames starting with a dash `-'. Alternatively you can specify './' or full path before such files, so they will not look like options anymore.  </dd>
</dl> <h2>OUTPUT FORMAT OPTIONS</h2>
<dl> 
<dt>--sfv</dt> 
<dd>Print message digests in the SFV (Simple File Verification) output format (default). But unlike common SFV file, not only CRC32, but any message digests specified by options can be printed.</dd> 
<dt>-g, --magnet</dt> 
<dd>Print message digests formatted as magnet links.</dd> 
<dt>--bsd</dt> 
<dd>Use BSD output format. Each message digest is printed on a separate line after hash function name and file's path, enclosed in parentheses.</dd> 
<dt>--simple</dt> 
<dd>Use simple output format. Each line will consist of filename and message digests specified by options.</dd> 
<dt>--one-hash</dt> 
<dd>Print one message digest per line without additional file information.</dd> 
<dt>-L, --ed2k-link</dt> 
<dd>Print eDonkey link containing file name, file size, ED2K and AICH message digests.</dd> 
<dt>--hex</dt> 
<dd>Print message digests in hexadecimal format.</dd> 
<dt>--base32</dt> 
<dd>Print message digests in Base32 format.</dd> 
<dt>-b, --base64</dt> 
<dd>Print message digests in Base64 format.</dd> 
<dt>--uppercase</dt> 
<dd>Print message digests in upper case.</dd> 
<dt>--lowercase</dt> 
<dd>Print message digests in lower case.</dd> 
<dt>--template=&lt;file&gt;</dt> 
<dd>Read printf‐like template from given &lt;file&gt;. See the --printf option.</dd> 
<dt>-p, --printf=&lt;format&gt;</dt> 
<dd>Format: print <i>format</i> string the standard output, interpreting `\' escapes and `%' directives. The escapes and directives are:</dd>
</dl> <dl> 
<dt>\n</dt> 
<dd>Newline.</dd> 
<dt>\r</dt> 
<dd>Carriage return.</dd> 
<dt>\t</dt> 
<dd>Horizontal tab.</dd> 
<dt>\\</dt> 
<dd>A literal backslash (`\').</dd> 
<dt>\0</dt> 
<dd>ASCII NUL.</dd> 
<dt>\NNN</dt> 
<dd>The character which octal ASCII code is NNN.</dd> 
<dt>\xNN</dt> 
<dd>The character which hexadecimal ASCII code is NN.</dd>
</dl>
<p>A `\' character followed by any other character is treated as an ordinary character, so they both are printed.</p>
<dl> 
<dt>%%</dt> 
<dd>A literal percent sign.</dd> 
<dt>%p</dt> 
<dd>File's path.</dd> 
<dt>%f</dt> 
<dd>File's name.</dd> 
<dt>%d</dt> 
<dd>File's directory.</dd> 
<dt>%u or %U</dt> 
<dd>Prefix used to print a filename, file path or base64/raw message digest as an URL‐encoded string. For example: `%up', `%ud', `%uf', `%uBm', `%u@h'. Use %u for lowercase and %U for uppercase hexadecimal characters.</dd> 
<dt>%s</dt> 
<dd>File's size in bytes.</dd> 
<dt>%{mtime}</dt> 
<dd>File's last modification time.</dd> 
<dt>%a or %A</dt> 
<dd>AICH message digest.</dd> 
<dt>%c or %C</dt> 
<dd>CRC32 checksum. Use %c for lowercase and %C for uppercase characters.</dd> 
<dt>%g or %G</dt> 
<dd>GOST R 34.11-2012 256-bit message digest.</dd> 
<dt>%h or %H</dt> 
<dd>SHA1 message digest.</dd> 
<dt>%e or %E</dt> 
<dd>ED2K message digest.</dd> 
<dt>%l or %L</dt> 
<dd>EDonkey ed2k://... link.</dd> 
<dt>%m or %M</dt> 
<dd>MD5 message digest.</dd> 
<dt>%r or %R</dt> 
<dd>RIPEMD-160 message digest.</dd> 
<dt>%t or %T</dt> 
<dd>TTH message digest.</dd> 
<dt>%w or %W</dt> 
<dd>Whirlpool message digest.</dd> 
<dt>%{crc32}, %{crc32c}, %{md4}, %{md5}, %{sha1}, %{tiger}, %{tth}, %{btih}, %{ed2k}, %{aich}, %{whirlpool}, %{ripemd160}, %{has160}, %{gost94}, %{gost94-cryptopro}, %{gost12-256}, %{gost12-512}, %{sha-224}, %{sha-256}, %{sha-384}, %{sha-512}, %{sha3-224}, %{sha3-256}, %{sha3-384}, %{sha3-512}, %{edon-r256}, %{edon-r512}, %{blake2s}, %{blake2b}, %{blake3}, %{snefru128}, %{snefru256}</dt> 
<dd>Print the specified message digest. It is printed in uppercase, if the hash function name starts with a capital letter, e.g. %{TTH}, %{Sha-512}.</dd> 
<dt>%x&lt;hash&gt;, %b&lt;hash&gt;, %B&lt;hash&gt;, %@&lt;hash&gt;</dt> 
<dd>Use one of these prefixes to output a message digest in hexadecimal, base32, base64 or raw (binary) format respectively, e.g. %b{md4}, %BH or %xT.</dd>
</dl> <p>The default output format can also be changed by renaming the program or placing a hardlink/symlink to it with a filename containing strings `crc32', `crc32c', `md4', `md5', `sha1', `sha224' `sha256', `sha384' `sha512', `sha3-256', `sha3-512', `sha3-224', `sha3-384', `tiger', `tth', `btih', `aich', `ed2k', `ed2k-link', `gost12-256', `gost12-512', `gost94', `gost94-cryptopro', `rmd160', `has160', `whirlpool', `edonr256', `edonr512', `blake2s', `blake2b', `blake3', `snefru128', `snefru256', `sfv' , `bsd' or `magnet'.</p>
 <h2>CONFIG FILE</h2>
<p>RHash looks for a config file at $XDG_CONFIG_HOME/rhash/rhashrc, $HOME/.config/rhash/rhashrc, $XDG_CONFIG_DIRS/rhash/rhashrc, $HOME/.rhashrc and /etc.</p>
<p>The config file consists of lines formatted as</p>
<p>variable = value</p>
<p>where the <i>variable</i> can be a name of any command line option, like <i>magnet,</i> <i>printf,</i> <i>percents, etc.</i> A boolean variable can be set to true by a value `on', `yes' or `true', any other value sets the variable to false.</p>
<p>Empty lines and lines starting with `#' or `;' are ignored.</p>
<p>Example config file:</p>
<pre># This is a comment line
percents = on
crc-accept = .sfv,.md5,.sha1,.sha256,.sha512,.tth,.magnet</pre>
 <h2>AUTHOR</h2>
<p>Aleksey Kravchenko &lt;rhash.admin@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1) <b>cksfv</b>(1) <b>ed2k_hash</b>(1)</p> <h2>BUGS</h2>
<p>Bug reports are welcome! Post them to the GitHub issues page <i>https://github.com/rhash/RHash/issues</i></p>
