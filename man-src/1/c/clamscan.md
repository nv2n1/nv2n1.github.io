---

title: "clamscan(1)"
name: "clamscan"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamscan/"
description: "clamscan – scan files and directories for viruses"
---

<p>clamscan – scan files and directories for viruses</p> <h2>SYNOPSIS</h2>
<pre><code>clamscan [options] [file/directory/-]</code></pre><h2>DESCRIPTION</h2>
<p>clamscan is a command line anti-virus scanner.</p> <h2>OPTIONS</h2>
<p>Most of the options are simple switches which enable or disable some features. Options marked with [=yes/no(*)] can be optionally followed by =yes/=no; if they get called without the boolean argument the scanner will assume 'yes'. The asterisk marks the default internal setting for a given option.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-a, --archive-verbose</b></dt> 
<dd>Show filenames inside scanned archives</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debug messages from libclamav.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be quiet (only print error messages).</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write all messages (except for libclamav output) to the standard output (stdout).</dd> 
<dt><b>--no-summary</b></dt> 
<dd>Do not display summary at the end of scanning.</dd> 
<dt><b>-i, --infected</b></dt> 
<dd>Only print infected files.</dd> 
<dt><b>-o, --suppress-ok-results</b></dt> 
<dd>Skip printing OK files</dd> 
<dt><b>--bell</b></dt> 
<dd>Sound bell on virus detection.</dd> 
<dt><b>--tempdir=DIRECTORY</b></dt> 
<dd>Create temporary files in DIRECTORY. Directory must be writable for the 'clamav' user or unprivileged user running clamscan.</dd> 
<dt><b>--leave-temps</b></dt> 
<dd>Do not remove temporary files.</dd> 
<dt><b>--force-to-disk</b></dt> 
<dd>This option causes memory or nested map scans to dump the content to disk. If you turn on this option, more data is written to disk and is available when the LeaveTemporaryFiles option is enabled.</dd> 
<dt><b>--gen-json</b></dt> 
<dd>Generate JSON description of scanned file(s). JSON will be printed and also dropped to the temp directory if --leave-temps is enabled.</dd> 
<dt><b>--json-store-html-uris</b></dt> 
<dd>Store html URIs in metadata. URIs will be written to the metadata.json file in an array called 'URIs'.</dd> 
<dt><b>--json-store-pdf-uris</b></dt> 
<dd>Store pdf URIs in metadata. URIs will be written to the metadata.json file in an array called 'URIs'.</dd> 
<dt><b>--json-store-extra-hashes</b></dt> 
<dd>Store md5 and sha1 in addition to sha2-256 in metadata.</dd> 
<dt><b>-d FILE/DIR, --database=FILE/DIR</b></dt> 
<dd>Load virus database from FILE or load all virus database files from DIR.</dd> 
<dt><b>--official-db-only=[yes/no(*)]</b></dt> 
<dd>Only load the official signatures published by the ClamAV project.</dd> 
<dt><b>--fail-if-cvd-older-than=days</b></dt> 
<dd>Return with a nonzero error code if the virus database is older than the specified number of days.</dd> 
<dt><b>-l FILE, --log=FILE</b></dt> 
<dd>Save scan report to FILE.</dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>Scan directories recursively. All the subdirectories in the given directory will be scanned.</dd> 
<dt><b>-z, --allmatch</b></dt> 
<dd>After a match, continue scanning within the file for additional matches.</dd> 
<dt><b>--cross-fs=[yes(*)/no]</b></dt> 
<dd>Scan files and directories on other filesystems.</dd> 
<dt><b>--follow-dir-symlinks=[0/1(*)/2]</b></dt> 
<dd>Follow directory symlinks. There are 3 options: 0 - never follow directory symlinks, 1 (default) - only follow directory symlinks, which are passed as direct arguments to clamscan. 2 - always follow directory symlinks.</dd> 
<dt><b>--follow-file-symlinks=[0/1(*)/2]</b></dt> 
<dd>Follow file symlinks. There are 3 options: 0 - never follow file symlinks, 1 (default) - only follow file symlinks, which are passed as direct arguments to clamscan. 2 - always follow file symlinks.</dd> 
<dt><b>-f FILE, --file-list=FILE</b></dt> 
<dd>Scan files listed line by line in FILE.</dd> 
<dt><b>--remove[=yes/no(*)]</b></dt> 
<dd>Remove infected files. <b>Be careful!</b></dd> 
<dt><b>--move=DIRECTORY</b></dt> 
<dd>Move infected files into DIRECTORY. Directory must be writable for the 'clamav' user or unprivileged user running clamscan.</dd> 
<dt><b>--copy=DIRECTORY</b></dt> 
<dd>Copy infected files into DIRECTORY. Directory must be writable for the 'clamav' user or unprivileged user running clamscan.</dd> 
<dt><b>--exclude=REGEX, --exclude-dir=REGEX</b></dt> 
<dd>Don't scan file/directory names matching regular expression. These options can be used multiple times.</dd> 
<dt><b>--include=REGEX, --include-dir=REGEX</b></dt> 
<dd>Only scan file/directory matching regular expression. These options can be used multiple times.</dd> 
<dt><b>--bytecode[=yes(*)/no]</b></dt> 
<dd>With this option enabled ClamAV will load bytecode from the database. It is highly recommended you keep this option turned on, otherwise you may miss detections for many new viruses.</dd> 
<dt><b>--bytecode-unsigned[=yes/no(*)]</b></dt> 
<dd>Allow loading bytecode from outside digitally signed .c[lv]d files. **Caution**: You should NEVER run bytecode signatures from untrusted sources. Doing so may result in arbitrary code execution.</dd> 
<dt><b>--bytecode-timeout=N</b></dt> 
<dd>Set bytecode timeout in milliseconds (default: 10000 = 10s)</dd> 
<dt><b>--statistics[=none(*)/bytecode/pcre]</b></dt> 
<dd>Collect and print execution statistics.</dd> 
<dt><b>--detect-pua[=yes/no(*)]</b></dt> 
<dd>Detect Possibly Unwanted Applications.</dd> 
<dt><b>--exclude-pua=CATEGORY</b></dt> 
<dd>Exclude a specific PUA category. This option can be used multiple times. See https://docs.clamav.net/faq/faq-pua.html for the complete list of PUA</dd> 
<dt><b>--include-pua=CATEGORY</b></dt> 
<dd>Only include a specific PUA category. This option can be used multiple times. See https://docs.clamav.net/faq/faq-pua.html for the complete list of PUA</dd> 
<dt><b>--detect-structured[=yes/no(*)]</b></dt> 
<dd>Use the DLP (Data Loss Prevention) module to detect SSN and Credit Card numbers inside documents/text files.</dd> 
<dt><b>--structured-ssn-format=X</b></dt> 
<dd>X=0: search for valid SSNs formatted as xxx-yy-zzzz (normal); X=1: search for valid SSNs formatted as xxxyyzzzz (stripped); X=2: search for both formats. Default is 0.</dd> 
<dt><b>--structured-ssn-count=#n</b></dt> 
<dd>This option sets the lowest number of Social Security Numbers found in a file to generate a detect (default: 3).</dd> 
<dt><b>--structured-cc-count=#n</b></dt> 
<dd>This option sets the lowest number of Credit Card numbers found in a file to generate a detect (default: 3).</dd> 
<dt><b>--scan-mail[=yes(*)/no]</b></dt> 
<dd>Scan mail files. If you turn off this option, the original files will still be scanned, but without parsing individual messages/attachments.</dd> 
<dt><b>--phishing-sigs[=yes(*)/no]</b></dt> 
<dd>Enable email signature-based phishing detection.</dd> 
<dt><b>--phishing-scan-urls[=yes(*)/no]</b></dt> 
<dd>Enable URL signature-based phishing detection (Heuristics.Phishing.Email.*)</dd> 
<dt><b>--heuristic-alerts[=yes(*)/no]</b></dt> 
<dd>In some cases (eg. complex malware, exploits in graphic files, and others), ClamAV uses special algorithms to provide accurate detection. This option can be used to control the algorithmic detection.</dd> 
<dt><b>--heuristic-scan-precedence[=yes/no(*)]</b></dt> 
<dd>Allow heuristic match to take precedence. When enabled, if a heuristic scan (such as phishingScan) detects a possible virus/phish it will stop scan immediately. Recommended, saves CPU scan-time. When disabled, virus/phish detected by heuristic scans will be reported only at the end of a scan. If an archive contains both a heuristically detected virus/phish, and a real malware, the real malware will be reported Keep this disabled if you intend to handle &quot;Heuristics.*&quot; viruses differently from &quot;real&quot; malware. If a non-heuristically-detected virus (signature-based) is found first, the scan is interrupted immediately, regardless of this config option.</dd> 
<dt><b>--normalize[=yes(*)/no]</b></dt> 
<dd>Normalize (compress whitespace, downcase, etc.) html, script, and text files. Use normalize=no for yara compatibility.</dd> 
<dt><b>--scan-pe[=yes(*)/no]</b></dt> 
<dd>PE stands for Portable Executable - it's an executable file format used in all 32-bit versions of Windows operating systems. By default ClamAV performs deeper analysis of executable files and attempts to decompress popular executable packers such as UPX, Petite, and FSG. If you turn off this option, the original files will still be scanned but without additional processing.</dd> 
<dt><b>--scan-elf[=yes(*)/no]</b></dt> 
<dd>Executable and Linking Format is a standard format for UN*X executables. This option controls the ELF support. If you turn it off, the original files will still be scanned but without additional processing.</dd> 
<dt><b>--scan-ole2[=yes(*)/no]</b></dt> 
<dd>Scan Microsoft Office documents and .msi files. If you turn off this option, the original files will still be scanned but without additional processing.</dd> 
<dt><b>--scan-pdf[=yes(*)/no]</b></dt> 
<dd>Scan within PDF files. If you turn off this option, the original files will still be scanned, but without decoding and additional processing.</dd> 
<dt><b>--scan-swf[=yes(*)/no]</b></dt> 
<dd>Scan SWF files. If you turn off this option, the original files will still be scanned but without additional processing.</dd> 
<dt><b>--scan-html[=yes(*)/no]</b></dt> 
<dd>Detect, normalize/decrypt and scan HTML files and embedded scripts. If you turn off this option, the original files will still be scanned, but without additional processing.</dd> 
<dt><b>--scan-xmldocs[=yes(*)/no]</b></dt> 
<dd>Scan xml-based document files supported by libclamav. If you turn off this option, the original files will still be scanned, but without additional processing.</dd> 
<dt><b>--scan-hwp3[=yes(*)/no]</b></dt> 
<dd>Scan HWP3 files. If you turn off this option, the original files will still be scanned, but without additional processing.</dd> 
<dt><b>--scan-archive[=yes(*)/no]</b></dt> 
<dd>Scan archives supported by libclamav. If you turn off this option, the original files will still be scanned, but without unpacking and additional processing.</dd> 
<dt><b>--scan-image[=yes(*)/no]</b></dt> 
<dd>This option enables scanning of image (graphics). If you turn off this option, the original files will still be scanned, but without additional processing.</dd> 
<dt><b>--scan-image-fuzzy-hash[=yes(*)/no]</b></dt> 
<dd>This option enables detection by calculating a fuzzy hash of image (graphics) files. Signatures using image fuzzy hashes typically match files and documents by identifying images embedded or attached to those files. If you turn off this option, then some files may no longer be detected.</dd> 
<dt><b>--alert-broken[=yes/no(*)]</b></dt> 
<dd>Alert on broken executable files (PE &amp; ELF).</dd> 
<dt><b>--alert-encrypted[=yes/no(*)]</b></dt> 
<dd>Alert on encrypted archives and documents (encrypted .zip, .7zip, .rar, .pdf).</dd> 
<dt><b>--alert-encrypted-archive[=yes/no(*)]</b></dt> 
<dd>Alert on encrypted archives (encrypted .zip, .7zip, .rar, .pdf).</dd> 
<dt><b>--alert-encrypted-doc[=yes/no(*)]</b></dt> 
<dd>Alert on encrypted documents (encrypted .zip, .7zip, .rar, .pdf).</dd> 
<dt><b>--alert-macros[=yes/no(*)]</b></dt> 
<dd>Alert on OLE2 files containing VBA macros (Heuristics.OLE2.ContainsMacros).</dd> 
<dt><b>--alert-exceeds-max[=yes/no(*)]</b></dt> 
<dd>Alert on files that exceed max file size, max scan size, or max recursion limit (Heuristics.Limits.Exceeded).</dd> 
<dt><b>--alert-phishing-ssl[=yes/no(*)]</b></dt> 
<dd>Alert on emails containing SSL mismatches in URLs (might lead to false positives!).</dd> 
<dt><b>--alert-phishing-cloak[=yes/no(*)]</b></dt> 
<dd>Alert on emails containing cloaked URLs (might lead to some false positives).</dd> 
<dt><b>--alert-partition-intersection[=yes/no(*)]</b></dt> 
<dd>Detect partition intersections in raw disk images using heuristics.</dd> 
<dt><b>--nocerts</b></dt> 
<dd>Disable authenticode certificate chain verification in PE files.</dd> 
<dt><b>--dumpcerts</b></dt> 
<dd>Dump authenticode certificate chain in PE files.</dd> 
<dt><b>--max-scantime=#n</b></dt> 
<dd>The maximum time to scan before giving up. The value is in milliseconds. The value of 0 disables the limit. This option protects your system against DoS attacks (default: 120000 = 120s or 2min)</dd> 
<dt><b>--max-filesize=#n</b></dt> 
<dd>Extract and scan at most #n bytes from each archive. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number. This option protects your system against DoS attacks (default: 100 MB, max: 2 GB)</dd> 
<dt><b>--max-scansize=#n</b></dt> 
<dd>Extract and scan at most #n bytes from each archive. The size the archive plus the sum of the sizes of all files within archive count toward the scan size. For example, a 1M uncompressed archive containing a single 1M inner file counts as 2M toward max-scansize. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number. This option protects your system against DoS attacks (default: 400 MB)</dd> 
<dt><b>--max-files=#n</b></dt> 
<dd>Extract at most #n files from each scanned file (when this is an archive, a document or another kind of container). This option protects your system against DoS attacks (default: 10000)</dd> 
<dt><b>--max-recursion=#n</b></dt> 
<dd>Set archive recursion level limit. This option protects your system against DoS attacks (default: 17) (maximum: 100).</dd> 
<dt><b>--max-dir-recursion=#n</b></dt> 
<dd>Maximum depth directories are scanned at (default: 15).  </dd> 
<dt><b>--max-embeddedpe=#n</b></dt> 
<dd>Maximum size file to check for embedded PE. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number (default: 40 MB).</dd> 
<dt><b>--max-htmlnormalize=#n</b></dt> 
<dd>Maximum size of HTML file to normalize. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number (default: 40 MB).</dd> 
<dt><b>--max-htmlnotags=#n</b></dt> 
<dd>Maximum size of normalized HTML file to scan. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number (default: 8 MB).</dd> 
<dt><b>--max-scriptnormalize=#n</b></dt> 
<dd>Maximum size of script file to normalize. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number (default: 20 MB).</dd> 
<dt><b>--max-ziptypercg=#n</b></dt> 
<dd>Maximum size zip to type reanalyze. You may pass the value in kilobytes in format xK or xk, or megabytes in format xM or xm, where x is a number (default: 1 MB).</dd> 
<dt><b>--max-partitions=#n</b></dt> 
<dd>This option sets the maximum number of partitions of a raw disk image to be scanned. This must be a positive integer (default: 50).</dd> 
<dt><b>--max-iconspe=#n</b></dt> 
<dd>This option sets the maximum number of icons within a PE to be scanned. This must be a positive integer (default: 100).</dd> 
<dt><b>--max-rechwp3=#n</b></dt> 
<dd>This option sets the maximum recursive calls to HWP3 parsing function (default: 16).</dd> 
<dt><b>--pcre-match-limit=#n</b></dt> 
<dd>Maximum calls to the PCRE match function (default: 100000).</dd> 
<dt><b>--pcre-recmatch-limit=#n</b></dt> 
<dd>Maximum recursive calls to the PCRE match function (default: 2000).</dd> 
<dt><b>--pcre-max-filesize=#n</b></dt> 
<dd>Maximum size file to perform PCRE subsig matching (default: 100 MB).</dd> 
<dt><b>--disable-cache</b></dt> 
<dd>Disable caching and cache checks for hash sums of scanned files.</dd> 
<dt><b>--hash-hint</b></dt> 
<dd>The file hash so that libclamav does not need to calculate it. The type of hash must match the '--hash-alg'.</dd> 
<dt><b>--log-hash</b></dt> 
<dd>Print the file hash after each file scanned. The type of hash printed will match the '--hash-alg'.</dd> 
<dt><b>--hash-alg</b></dt> 
<dd>The hashing algorithm used for either '--hash-hint' or '--log-hash'. Supported algorithms are &quot;md5&quot;, &quot;sha1&quot;, &quot;sha2-256&quot;. If not specified, the default is &quot;sha2-256&quot;.</dd> 
<dt><b>--file-type-hint</b></dt> 
<dd>The file type hint so that libclamav can optimize scanning. E.g. &quot;pe&quot;, &quot;elf&quot;, &quot;zip&quot;, etc. You may also use ClamAV type names such as &quot;CL_TYPE_PE&quot;. ClamAV will ignore the hint if it is not familiar with the specified type. See also: https://docs.clamav.net/appendix/FileTypes.html#file-types</dd> 
<dt><b>--log-file-type</b></dt> 
<dd>Print the file type after each file scanned.</dd> 
<dt><b>--cvdcertsdir=DIR</b></dt> 
<dd>Specify a directory containing the root CA cert needed to verify detached CVD digital signatures. If not provided, then clamscan will look in the default directory.</dd> 
<dt><b>--fips-limits</b></dt> 
<dd>Enforce FIPS-like limits on using hash algorithms for cryptographic purposes. Will disable MD5 &amp; SHA1 FP sigs and will require '.sign' files to verify CVD authenticity.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>clamscan uses the following environment variables:</p>
<dl> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>May be used on startup to find the libclamunrar_iface shared library module to enable RAR archive support.</dd> 
<dt><b>CVD_CERTS_DIR</b></dt> 
<dd>Specify a directory containing the root CA cert needed to verify detached CVD digital signatures. If not provided, then clamscan will look in the default directory.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>(0) Scan a single file:</dt> 
<dd> <p><b>clamscan file</b></p> </dd> 
<dt>(1) Scan a current working directory:</dt> 
<dd> <p><b>clamscan</b></p> </dd> 
<dt>(2) Scan all files (and subdirectories) in /home:</dt> 
<dd> <p><b>clamscan -r /home</b></p> </dd> 
<dt>(3) Load database from a file:</dt> 
<dd> <p><b>clamscan -d /tmp/newclamdb -r /tmp</b></p> </dd> 
<dt>(4) Scan a data stream:</dt> 
<dd> <p><b>cat testfile | clamscan -</b></p> </dd> 
<dt>(5) Scan a mail spool directory:</dt> 
<dd> <p><b>clamscan -r /var/spool/mail</b></p> </dd>
</dl> <h2>RETURN CODES</h2>
<p>0 : No virus found.</p>
<dl> 
<dt>1 : Virus(es) found.</dt> 
 
<dt>2 : Some error(s) occurred.</dt> 

</dl> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;, Kevin Lin &lt;klin@sourcefire.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-clamdscan/">clamdscan</a>(1), <a href="/docs/linux/man/1-freshclam/">freshclam</a>(1), <a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5)</p>
