---
title: "modifyrepo_c(8)"
name: "modifyrepo_c"
section: "8"
letter: "m"
url: "/docs/linux/man/8-modifyrepo_c/"
description: "modifyrepo_c – Modify a repomd.xml of rpm-md format repository"
---

<p>modifyrepo_c – Modify a repomd.xml of rpm-md format repository</p> <h2>SYNOPSIS</h2>
<p>modifyrepo_c [options] &lt;input metadata&gt; &lt;output repodata&gt;</p><p>modifyrepo_c --remove &lt;metadata type&gt; &lt;output repodata&gt;</p><p>modifyrepo_c [options] --batchfile &lt;batch file&gt; &lt;output repodata&gt;</p><h2>OPTIONS</h2> <h3>--version</h3>
<p>Show program's version number and exit.</p> <h3>--mdtype MDTYPE</h3>
<p>Specific datatype of the metadata, will be derived from the filename if not specified.</p> <h3>--remove</h3>
<p>Remove specified file from repodata.</p> <h3>--compress</h3>
<p>Compress the new repodata before adding it to the repo. (default)</p> <h3>--no-compress</h3>
<p>Do not compress the new repodata before adding it to the repo.</p> <h3>--compress-type COMPRESS_TYPE</h3>
<p>Compression format to use.</p> <h3>-s --checksum SUMTYPE</h3>
<p>Specify the checksum type to use. (default: sha256)</p> <h3>--unique-md-filenames</h3>
<p>Include the file's checksum in the filename, helps with proxies. (default)</p> <h3>--simple-md-filenames</h3>
<p>Do not include the file's checksum in the filename.</p> <h3>--verbose</h3>
<p>Verbose output.</p> <h3>-f --batchfile BATCHFILE</h3>
<p>Batch file.</p> <h3>--new-name NEWFILENAME</h3>
<p>New filename for the file</p> <h3>--zck</h3>
<p>Generate zchunk files as well as the standard repodata.</p> <h3>--zck-dict-dir ZCK_DICT_DIR</h3>
<p>Directory containing compression dictionaries for use by zchunk</p>
