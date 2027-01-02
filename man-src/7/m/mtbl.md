---
title: "mtbl(7)"
name: "mtbl"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mtbl/"
description: "mtbl – immutable sorted string library"
---

<p>mtbl – immutable sorted string library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>gcc [flags] files -lmtbl [libraries]</p><h2>DESCRIPTION</h2>
<p>The mtbl library provides interfaces for creating, searching, and merging Sorted String Table (SSTable) files in the <i>MTBL</i> format, which provide an immutable mapping of keys to values. Sorted String Tables are compact and provide fast random access to keys and key ranges. Keys and values are arbitrary byte arrays, and MTBL SSTables may not contain duplicate keys.</p>
<p>The six main interfaces provided by the mtbl library are:</p>
<p><b>mtbl_iter</b>(3)</p>
<p>Iterator objects provide a consistent interface for iterating over the key-value entries returned by other interfaces.</p>
<p><b>mtbl_source</b>(3)</p>
<p>Source objects provide functions for obtaining iterators from an underlying data source. The <b>mtbl_reader</b> and <b>mtbl_merger</b> interfaces provide functions for obtaining references to a source object. The source methods return an <b>mtbl_iter</b> object.</p>
<p><b>mtbl_reader</b>(3)</p>
<p>Reader objects provide read-only access to <i>MTBL</i> files.</p>
<p><b>mtbl_writer</b>(3)</p>
<p>Writer objects initialize a new <i>MTBL</i> file from a sequence of key-value entries provided by the caller. Keys must be in sorted order based on lexicographical byte value, and keys may not be duplicated.</p>
<p><b>mtbl_merger</b>(3)</p>
<p>Merger objects receive multiple sequences of key-value entries from one or more <b>mtbl_source</b> objects and combine them into a single, sorted sequence. The combined, merged output sequence is provided via the <b>mtbl_source</b> interface.</p>
<p><b>mtbl_sorter</b>(3)</p>
<p>Sorter objects receive a sequence of key-value entries provided by the caller and return them in sorted order. The caller must provide a callback function to merge values in the case of entries with duplicate keys. The sorted output sequence may be retrieved via the <b>mtbl_iter</b> interface or be dumped to an <b>mtbl_writer</b> object.</p>
<p><b>mtbl_fileset</b>(3)</p>
<p>Fileset objects automatically maintain an <b>mtbl_source</b> built on top of the <b>mtbl_merger</b> and <b>mtbl_reader</b> interfaces. The set of underlying <b>mtbl_reader</b> objects is kept synchronized with a &quot;setfile&quot; on disk listing <i>MTBL</i> files.</p>
<p>Additionally, several utility interfaces are provided:</p>
<p><b>mtbl_crc32c</b>(3)</p>
<p>Calculates the CRC32C checksum of a byte array.</p>
<p><b>mtbl_fixed</b>(3)</p>
<p>Functions for fixed-width encoding and decoding of 32 and 64 bit integers.</p>
<p><b>mtbl_varint</b>(3)</p>
<p>Functions for varint encoding and decoding of 32 and 64 bit integers.</p>
