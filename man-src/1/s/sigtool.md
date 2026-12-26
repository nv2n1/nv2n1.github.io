---

title: "sigtool(1)"
name: "sigtool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sigtool/"
description: "sigtool – signature and database management tool"
---

<p>sigtool – signature and database management tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>sigtool [options]</code></pre><h2>DESCRIPTION</h2>
<p>sigtool can be used to generate MD5 checksums, convert data into hexadecimal format, list virus signatures and build/unpack/test/verify CVD databases and update scripts.</p>
 <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be quiet, output only error messages.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write all messages to stdout.</dd> 
<dt><b>--tempdir=DIRECTORY</b></dt> 
<dd>Create temporary files in DIRECTORY. Directory must be writable for the user running sigtool.</dd> 
<dt><b>--leave-temps</b></dt> 
<dd>Do not remove temporary files.</dd> 
<dt><b>--datadir=DIR</b></dt> 
<dd>Use DIR as the default database directory for all operations.  </dd>
</dl> <h2>COMMANDS FOR WORKING WITH SIGNATURES</h2>
<dl> 
<dt><b>-l[FILE], --list-sigs[=FILE]</b></dt> 
<dd>List all signature names from the local database directory (default) or from FILE.</dd> 
<dt><b>-fREGEX, --find-sigs=REGEX</b></dt> 
<dd>Find and display signatures from the local database directory which match the given REGEX. The whole signature body (name, hex string, etc.) is checked.</dd> 
<dt><b>--decode-sigs=REGEX</b></dt> 
<dd>Decode signatures read from the standard input (eg. piped from --find-sigs)</dd> 
<dt><b>--test-sigs=DATABASE TARGET_FILE</b></dt> 
<dd>Test all signatures from DATABASE against TARGET_FILE. This option will only give valid results if the target file is the final one (after unpacking, normalization, etc.) for which the signatures were created.  </dd>
</dl> <h2>COMMANDS TO GENERATE SIGNATURES</h2>
<dl> 
<dt><b>--md5 [FILES]</b></dt> 
<dd>Generate MD5 checksum from stdin or MD5 sigs for FILES.</dd> 
<dt><b>--sha1 [FILES]</b></dt> 
<dd>Generate SHA1 checksum from stdin or SHA1 sigs for FILES.</dd> 
<dt><b>--sha2-256 [FILES]</b></dt> 
<dd>Generate SHA2-256 checksum from stdin or SHA2-256 sigs for FILES. The previous option --sha256 is deprecated and may be removed in a future version.</dd> 
<dt><b>--mdb [FILES]</b></dt> 
<dd>Generate .mdb (PE section hash) signatures for FILES.</dd> 
<dt><b>--imp [FILES]</b></dt> 
<dd>Generate .imp (PE import address table hash) signatures for FILES.</dd> 
<dt><b>--fuzzy-img [FILES]</b></dt> 
<dd>Generate image fuzzy hash for each file.  </dd>
</dl> <h2>COMMANDS TO NORMALIZE FILES</h2>
<dl> 
<dt><b>--html-normalise=FILE</b></dt> 
<dd>Create normalised HTML files comment.html, nocomment.html, and script.html in current working directory.</dd> 
<dt><b>--ascii-normalise=FILE</b></dt> 
<dd>Create normalised text file from ascii source.</dd> 
<dt><b>--utf16-decode=FILE</b></dt> 
<dd>Decode UTF16 encoded data.  </dd>
</dl> <h2>COMMANDS FOR FILE ANALYSIS</h2>
<dl> 
<dt><b>--vba=FILE</b></dt> 
<dd>Extract VBA/Word6 macros from given MS Office document.</dd> 
<dt><b>--vba-hex=FILE</b></dt> 
<dd>Extract Word6 macros from given MS Office document and display the corresponding hex values.</dd> 
<dt><b>--print-certs=FILE</b></dt> 
<dd>Print Authenticode details from a PE file.</dd> 
<dt><b>--hex-dump</b></dt> 
<dd>Read data from stdin and write hex string to stdout.  </dd>
</dl> <h2>COMMANDS FOR WORKING WITH CVDS</h2>
<dl> 
<dt><b>-i, --info</b></dt> 
<dd>Print a CVD information and verify MD5 and a digital signature.</dd> 
<dt><b>--build=FILE, -b FILE</b></dt> 
<dd>Build a CVD file. -s, --server is required for signed virus databases(.cvd), or, --unsigned for unsigned(.cud).</dd> 
<dt><b>--max-bad-sigs=NUMBER</b></dt> 
<dd>Maximum number of mismatched signatures when building a CVD. Default: 3000</dd> 
<dt><b>--flevel</b></dt> 
<dd>Specify a custom flevel. Default: 77</dd> 
<dt><b>--cvd-version</b></dt> 
<dd>Specify the version number to use for the build. Default is to use the value+1 from the current CVD in --datadir. If no datafile is found the default behaviour is to prompt for a version number, this switch will prevent the prompt. NOTE: If a CVD is found in the --datadir its version+1 is used and this value is ignored.</dd> 
<dt><b>--no-cdiff</b></dt> 
<dd>Don't create a .cdiff file when building a new database file.</dd> 
<dt><b>--hybrid</b></dt> 
<dd>Create a hybrid (standard and bytecode) database file.</dd> 
<dt><b>--unsigned</b></dt> 
<dd>Create a database file without digital signatures (.cud).</dd> 
<dt><b>--server=ADDR</b></dt> 
<dd>ClamAV Signing Service address (for virus database maintainers only).</dd> 
<dt><b>--unpack=FILE, -u FILE</b></dt> 
<dd>Unpack FILE (CVD) to a current directory.</dd> 
<dt><b>--unpack-current</b></dt> 
<dd>Unpack a local CVD file (main or daily) to current directory.</dd> 
<dt><b>--fips-limits</b></dt> 
<dd>Enforce FIPS-like limits on using hash algorithms for cryptographic purposes. Will disable MD5 &amp; SHA1 FP sigs and will require '.sign' files to verify CVD authenticity.  </dd>
</dl> <h2>COMMANDS FOR WORKING WITH CDIFF PATCH FILES</h2>
<dl> 
<dt><b>--diff=OLD NEW, -d OLD NEW</b></dt> 
<dd>Create a diff file for OLD and NEW CVDs/INCDIRs.</dd> 
<dt><b>--compare=OLD NEW, -c OLD NEW</b></dt> 
<dd>This command will compare two text files and print differences in a cdiff format.</dd> 
<dt><b>--run-cdiff=FILE, -r FILE</b></dt> 
<dd>Execute update script FILE in current directory.</dd> 
<dt><b>--verify-cdiff=FILE, -r FILE</b></dt> 
<dd>Verify DIFF against CVD/INCDIR.  </dd>
</dl> <h2>COMMANDS FOR CREATING AND VERIFYING DETACHED DIGITAL SIGNATURES</h2>
<dl> 
<dt><b>--sign</b></dt> 
<dd>Sign a file. The resulting .sign file name will be in the form: dbname-version.cvd.sign or FILE.sign for non-CVD targets. It will be created next to the target file. If a .sign file already exists, then the new signature will be appended to file.</dd> 
<dt><b>--key=FILE</b></dt> 
<dd>Specify a signing key.</dd> 
<dt><b>--cert=FILE</b></dt> 
<dd>Specify a signing cert. May be used more than once to add intermediate and root certificates.</dd> 
<dt><b>--append</b></dt> 
<dd>Use to add a signature line to an existing .sign file. Otherwise an existing .sign file will be overwritten.</dd> 
<dt><b>--verify</b></dt> 
<dd>Find and verify a detached digital signature for the given file. The digital signature file name must be in the form: dbname-version.cvd.sign or FILE.sign for non-CVD targets. It must be found next to the target file.</dd> 
<dt><b>--cvdcertsdir=DIR</b></dt> 
<dd>Specify a directory containing the root CA cert needed to verify the signature. If not provided, then sigtool will look in the default certs directory.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Sigtool uses the following environment variables:</p>
<dl> 
<dt><b>SIGNDUSER</b></dt> 
<dd>The username to authenticate with the signing server when building a signed CVD database.</dd> 
<dt><b>SIGNDPASS</b></dt> 
<dd>The password to authenticate with the signing server when building a signed CVD database.</dd> 
<dt><b>CVD_CERTS_DIR</b></dt> 
<dd>Specify a directory containing the root CA cert needed to verify detached CVD digital signatures. If not provided, then sigtool will look in the default directory.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Generate hex string from testfile and save it to testfile.hex:</dt> 
<dd> <p><b>cat testfile | sigtool --hex-dump &gt; testfile.hex</b></p>  </dd>
</dl> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-freshclam/">freshclam</a>(1), <a href="/docs/linux/man/5-freshclam-conf/">freshclam.conf</a>(5)</p>
