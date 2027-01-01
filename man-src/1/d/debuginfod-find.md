---
title: "debuginfod-find(1)"
name: "debuginfod-find"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debuginfod-find/"
description: "debuginfod-find – request debuginfo-related data"
---

<p>debuginfod-find – request debuginfo-related data</p>
 <h2>SYNOPSIS</h2>
<pre><code>debuginfod-find [OPTION]... debuginfo BUILDID
debuginfod-find [OPTION]... debuginfo PATH
debuginfod-find [OPTION]... executable BUILDID
debuginfod-find [OPTION]... executable PATH
debuginfod-find [OPTION]... source BUILDID /FILENAME
debuginfod-find [OPTION]... source PATH /FILENAME
debuginfod-find [OPTION]... metadata KEY VALUE</code></pre><h2>DESCRIPTION</h2>
<p><b>debuginfod-find</b> queries one or more <b>debuginfod</b> servers for debuginfo-related data. In case of a match, it saves the the requested file into a local cache, prints the file name to standard output, and exits with a success status of 0. In case of any error, it exits with a failure status and an error message to standard error.</p>

<p>The debuginfod system uses buildids to identify debuginfo-related data. These are stored as binary notes in ELF/DWARF files, and are represented as lowercase hexadecimal. For example, for a program /bin/ls, look at the ELF note GNU_BUILD_ID:</p>
 <pre>% readelf -n /bin/ls | grep -A4 build.id
Note section [ 4] '.note.gnu.buildid' of 36 bytes at offset 0x340:
Owner          Data size  Type
GNU                   20  GNU_BUILD_ID
Build ID: 8713b9c3fb8a720137a4a08b325905c7aaf8429d</pre> <p>Then the hexadecimal BUILDID is simply:</p>
 <pre>8713b9c3fb8a720137a4a08b325905c7aaf8429d</pre> <p>In place of the hexadecimal <i>BUILDID</i>, debuginfod-find also accepts a <i>PATH</i> name to to an ELF binary, from which it extracts the buildid. This alternative is triggered if the file name has some character other than <b>[0-9a-f]</b>. Files ambiguously named files like &quot;<b>deadbeef</b>&quot; can be passed with a <b>./deadbeef</b> extra path component.</p>

 <h3>debuginfo <i>BUILDID</i></h3>
<p>If the given buildid is known to a server, this request will result in a binary object that contains the customary <b>.*debug_*</b> sections. This may be a split debuginfo file as created by <b>strip</b>, or it may be an original unstripped executable.</p>
 <h3>executable <i>BUILDID</i></h3>
<p>If the given buildid is known to the server, this request will result in a binary object that contains the normal executable segments. This may be a executable stripped by <b>strip</b>, or it may be an original unstripped executable. <b>ET_DYN</b> shared libraries are considered to be a type of executable.</p>
 <h3>source <i>BUILDID</i> <i>/SOURCE/FILE</i></h3>
<p>If the given buildid is known to the server, this request will result in a binary object that contains the source file mentioned. The path should be absolute. Relative path names commonly appear in the DWARF file's source directory, but these paths are relative to individual compilation unit AT_comp_dir paths, and yet an executable is made up of multiple CUs. Therefore, to disambiguate, debuginfod expects source queries to prefix relative path names with the CU compilation-directory, followed by a mandatory &quot;/&quot;.</p>
<p>Note: for software packaged by distributions, the CU compilation-directory may not be obvious. It can be found by inspecting AT_comp_dir values in downloaded debuginfo. For example, the comp_dir of the Fedora 37 version of /bin/ls can be found as follows:</p>
 <pre>% debuginfod-find debuginfo /bin/ls
~/.cache/debuginfod_client/03529d48345409576cd5c82a56ad08555088d353/
% eu-readelf -w ~/.cache/debuginfod_client/03529d48345409576cd5c82a56ad08555088d353/debuginfo | grep comp_dir
           comp_dir             (line_strp) &quot;/usr/src/debug/coreutils-9.1-6.fc37.x86_64/separate&quot;</pre> <p>Note: the caller may or may not elide <b>../</b> or <b>/./</b> or extraneous <b>///</b> sorts of path components in the directory names. debuginfod accepts both forms. Specifically, debuginfod canonicalizes path names according to RFC3986 section 5.2.4 (Remove Dot Segments), plus reducing any <b>//</b> to <b>/</b> in the path.</p>
<p>For example:</p>
<table> <tr> <td>#include &lt;stdio.h&gt;</td> <td>source BUILDID /usr/include/stdio.h</td> </tr> <tr> <td>/path/to/foo.c</td> <td>source BUILDID /path/to/foo.c</td> </tr> <tr> <td>AT_comp_dir=/zoo/</td> <td>source BUILDID /zoo//../bar/foo.c</td> </tr>
</table>
 <h3>section <i>BUILDID</i> <i>SECTION-NAME</i></h3>
<p>If the given buildid is known to the server, this request will result in a binary file that contains the raw section contents, whether it is found in an executable or a separated debuginfo file.</p>

 <h3>metadata <i>KEY</i> <i>VALUE</i></h3>
<p>All designated debuginfod servers are queried for metadata about all files that match a given key/value query in their index. The results include names and buildids, which may be used in future queries to fetch actual files.</p>

<table> <tr> <td>KEY</td> <td>VALUE</td> <td>DESCRIPTION</td> </tr> <tr> </tr> <tr> <td><b>file</b></td> <td><i>path</i></td> <td>exact match <i>path</i>, including in archives</td> </tr> <tr> <td><b>glob</b></td> <td><i>pattern</i></td> <td>shell-style glob match <i>pattern</i>, including in archives, as in fnmatch(FNM_PATHNAME)</td> </tr> <tr> <td><b>buildid</b></td> <td><i>hex</i></td> <td>all executables and debuginfo files matching the given buildid</td> </tr>
</table>
<p>The resulting output will look something like the following { <br/> &quot;results&quot;:[ <br/> { <br/> &quot;type&quot;:&quot;executable&quot;, <br/> &quot;buildid&quot;:&quot;f0aa15b8aba4f3c28cac3c2a73801fefa644a9f2&quot;, <br/> &quot;file&quot;:&quot;/usr/local/bin/hello&quot;, <br/> &quot;archive&quot;:&quot;/opt/elfutils/tests/test-2290642/R/rhel7/hello2-1.0-2.x86_64.rpm&quot; <br/> }, <br/> { <br/> &quot;type&quot;:&quot;executable&quot;, <br/> &quot;buildid&quot;:&quot;bc1febfd03ca05e030f0d205f7659db29f8a4b30&quot;, <br/> &quot;file&quot;:&quot;hello2&quot; <br/> } <br/> ], <br/> &quot;complete&quot;:true }'</p>
<p>The results of the search are output to <b>stdout</b> as a JSON object containing an array of objects, supplying metadata about each match, as well as a boolean value corresponding to the completeness of the result. The result is considered complete if all of the queries to upstream servers returned complete results and the local query succeeded. This metadata report may be cached. It may be incomplete and may contain duplicates. Additional JSON object fields may be present.</p>

<table> <tr> <td>NAME</td> <td>TYPE</td> <td>DESCRIPTION</td> </tr> <tr> </tr> <tr> <td><b>buildid</b></td> <td>string</td> <td>hexadecimal buildid associated with the file</td> </tr> <tr> <td><b>type</b></td> <td>string</td> <td>one of <b>debuginfo</b> or <b>executable</b></td> </tr> <tr> <td><b>file</b></td> <td>string</td> <td>matched file name, outside or inside the archive</td> </tr> <tr> <td><b>archive</b></td> <td>string</td> <td>archive containing matched file name, if any</td> </tr>
</table>
<p>It's worth noting that <b>type</b> cannot be <b>source</b> since in order to perform such a search fast enough additional indexing would need to be added to the database which would nearly double its size.</p>
<p>The search also always combines both files and archives in the results and at this time further granularity is not availible.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v --verbose</b></dt> 
<dd>Increase verbosity, including printing frequent download-progress messages and printing the http response headers from the server.  </dd> 
<dt><b>--help --usage</b></dt> 
<dd>Print some help and exit.  </dd>
</dl> <h2>SECURITY</h2>
<p>If IMA signature(s) are available from the RPMs that contain requested files, then <b>debuginfod</b> will extract those signatures into response headers, and <b>debuginfod-find</b> will perform verification upon the files. Validation policy is controlled via tags inserted into $DEBUGINFOD_URLS. By default, <b>debuginfod-find</b> acts in ignore mode.</p>
<p>If accessed across HTTP rather than HTTPS, the network should be trustworthy. Authentication information through the internal <i>libcurl</i> library is not currently enabled, except for the basic plaintext <i>http[s]://userid:password@hostname/</i> style. (The debuginfod server does not perform authentication, but a front-end proxy server could.)</p>

<h2>SEE ALSO</h2>
<p><i>debuginfod(8)</i> <i>debuginfod_find_debuginfod(3)</i></p>
