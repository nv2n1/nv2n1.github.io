---
title: "gitformat-loose(5)"
name: "gitformat-loose"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitformat-loose/"
description: "gitformat-loose – Git loose object format"
---

<p>gitformat-loose – Git loose object format</p> <h2>SYNOPSIS</h2>
<pre><code>$GIT_DIR/objects/[0-9a-f][0-9a-f]/*
$GIT_DIR/objects/object-map/map-*.map</code></pre><h2>DESCRIPTION</h2>
<p>Loose objects are how Git stores individual objects, where every object is written as a separate file.</p>
<p>Over the lifetime of a repository, objects are usually written as loose objects initially. Eventually, these loose objects will be compacted into packfiles via repository maintenance to improve disk space usage and speed up the lookup of these objects.</p> <h2>LOOSE OBJECTS</h2>
<p>Each loose object contains a prefix, followed immediately by the data of the object. The prefix contains <i>&lt;type&gt;</i> <i>&lt;size&gt;</i><b>\0</b>. <i>&lt;type&gt;</i> is one of <b>blob</b>, <b>tree</b>, <b>commit</b>, or <b>tag</b> and <b>size</b> is the size of the data (without the prefix) as a decimal integer expressed in ASCII.</p>
<p>The entire contents, prefix and data concatenated, is then compressed with zlib and the compressed data is stored in the file. The object ID of the object is the SHA-1 or SHA-256 (as appropriate) hash of the uncompressed data.</p>
<p>The file for the loose object is stored under the <b>objects</b> directory, with the first two hex characters of the object ID being the directory and the remaining characters being the file name. This is done to shard the data and avoid too many files being in one directory, since some file systems perform poorly with many items in a directory.</p>
<p>As an example, the empty tree contains the data (when uncompressed) <b>tree</b> <b>0\0</b> and, in a SHA-256 repository, would have the object ID <b>6ef19b41225c5369f1c104d45d8d85efa9b057b53b14b4b9b939dd74decc5321</b> and would be stored under <b>$GIT_DIR/objects/6e/f19b41225c5369f1c104d45d8d85efa9b057b53b14b4b9b939dd74decc5321</b>.</p>
<p>Similarly, a blob containing the contents <b>abc</b> would have the uncompressed data of <b>blob</b> <b>3\0abc</b>.</p> <h2>LOOSE OBJECT MAPPING</h2>
<p>When the <b>compatObjectFormat</b> option is used, Git needs to store a mapping between the repository’s main algorithm and the compatibility algorithm for loose objects as well as some auxiliary information.</p>
<p>The mapping consists of a set of files under <b>$GIT_DIR/objects/object-map</b> ending in <b>.map</b>. The portion of the filename before the extension is that of the main hash checksum (that is, the one specified in <b>extensions.objectformat</b>) in hex format.</p>
<p><b>git</b> <b>gc</b> will repack existing entries into one file, removing any unnecessary objects, such as obsolete shallow entries or loose objects that have been packed.</p>
<p>The file format is as follows. All values are in network byte order and all 4-byte and 8-byte values must be 4-byte aligned in the file, so the NUL padding may be required in some cases. Git always uses the smallest number of NUL bytes (including zero) that is required for the padding in order to make writing files deterministic.</p>

<p>•A header appears at the beginning and consists of the following:</p>
<p>•A 4-byte mapping signature: <b>LMAP</b></p>

<p>•4-byte version number: 1</p>

<p>•4-byte length of the header section (including reserved entries but excluding any NUL padding).</p>

<p>•4-byte number of objects declared in this map file.</p>

<p>•4-byte number of object formats declared in this map file.</p>

<p>•For each object format:</p>
<p>•4-byte format identifier (e.g., <b>sha1</b> for SHA-1)</p>

<p>•4-byte length in bytes of shortened object names (that is, prefixes of the full object names). This is the shortest possible length needed to make names in the shortened object name table unambiguous.</p>

<p>•8-byte integer, recording where tables relating to this format are stored in this index file, as an offset from the beginning.</p> 
<p>•8-byte offset to the trailer from the beginning of this file.</p>

<p>•The remainder of the header section is reserved for future use. Readers must ignore unrecognized data here.</p> 
<p>•Zero or more NUL bytes. These are used to improve the alignment of the 4-byte quantities below.</p>

<p>•Tables for the first object format:</p>
<p>•A sorted table of shortened object names. These are prefixes of the names of all objects in this file, packed together to reduce the cache footprint of the binary search for a specific object name.</p>

<p>•A sorted table of full object names.</p>

<p>•A table of 4-byte metadata values.</p> 
<p>•Zero or more NUL bytes.</p>

<p>•Tables for subsequent object formats:</p>
<p>•A sorted table of shortened object names. These are prefixes of the names of all objects in this file, packed together without offset values to reduce the cache footprint of the binary search for a specific object name.</p>

<p>•A table of full object names in the order specified by the first object format.</p>

<p>•A table of 4-byte values mapping object name order to the order of the first object format. For an object in the table of sorted shortened object names, the value at the corresponding index in this table is the index in the previous table for that same object.</p>

<p>•Zero or more NUL bytes.</p> 
<p>•The trailer consists of the following:</p>
<p>•Hash checksum of all of the above using the main hash.</p> <p>The lower six bits of each metadata table contain a type field indicating the reason that this object is stored:</p>
<p>0</p>
<p>Reserved.</p>
<p>1</p>
<p>This object is stored as a loose object in the repository.</p>
<p>2</p>
<p>This object is a shallow entry. The mapping refers to a shallow value returned by a remote server.</p>
<p>3</p>
<p>This object is a submodule entry. The mapping refers to the commit stored representing a submodule.</p>
<p>Other data may be stored in this field in the future. Bits that are not used must be zero.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
