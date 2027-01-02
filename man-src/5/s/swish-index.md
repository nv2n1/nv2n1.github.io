---
title: "swish++.index(5)"
name: "swish-index"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swish-index/"
description: "swish++.index – SWISH++ index file format"
---

<p>swish++.index – SWISH++ index file format</p> <h2>SYNOPSIS</h2>
<pre><code>long	num_words;
off_t	word_offset[ num_words ];
long	num_stop_words;
off_t	stop_word_offset[ num_stop_words ];
long	num_directories;
off_t	directory_offset[ num_directories ];
long	num_files;
off_t	file_offset[ num_files ];
long	num_meta_names;
off_t	meta_name_offset[ num_meta_names ];
	word index
	stop-word index
	directory index++
	file index
	meta-name index</code></pre><h2>DESCRIPTION</h2>
<p>The index file format used by SWISH++ is as shown above. Every word_offset is an offset into the <i>word index</i> pointing at the first character of a word entry; similarly, every stop_word_offset is an offset into the <i>stop-word index</i> pointing at the first character of a stop-word entry; similarly, every directory_offset is an offset into the <i>directory index++</i> pointing at the first character of a directory entry; similarly, every file_offset is an offset into the <i>file index</i> pointing at the first byte of a file entry; finally, every meta_name_offset is an offset into the <i>meta-name index</i> pointing at the first character of a meta-name entry.</p>
<p>The index file is written as it is so that it can be mapped into memory via the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) Unix system call enabling ``instantaneous'' access.</p> <h3>Encoded Integers</h3>
<p>All integers in an index file are stored in an encoded format for compactness. An integer is encoded to use a varying number of bytes. For a given byte, only the lower 7 bits are used for data; the high bit, if set, is used to indicate whether the integer continues into the next byte. The encoded integer is in big-endian byte order. For example, the integers 0-127 are encoded as single bytes of \x00-\x7F, respectively; the integer 128 is encoded as the two bytes of \x8100.</p>
<p>Note that the byte \x80 will never be the first byte of an encoded integer (although it can be any other byte); therefore, it can be used as a <i>marker</i> to embed extra information into an encoded integer byte sequence.</p> <h3>Encoded Integer Lists</h3>
<p>Because the high bit of the last byte of an encoded integer is always clear, lists of encoded integers can be stored one right after the other with no separators. For example, the byte sequence \x010203 encodes the three separate integers 1, 2, and 3; the byte sequence \x81002A8101 encodes the three integers 128, 42, and 129.</p> <h3>Word Entries</h3>
<p>Every word entry in the <i>word index</i> is of the form:</p>
 <pre><i>word</i>0<b>{</b><i>data</i><b>}...</b>
</pre> 
<p>that is: a null-terminated word followed by one or more <i>data</i> entries where a <i>data</i> entry is:</p>
 <pre><b>{</b><i>F</i><b>}{</b><i>O</i><b>}{</b><i>R</i><b>}[{</b><i>list</i><b>}...]{</b><i>marker</i><b>}</b>
</pre> 
<p>that is: a file-index (<i>F</i>) followed by the number of occurrences in the file (<i>O</i>) followed by a rank (<i>R</i>) followed by zero or more <i>lists</i> of integers followed by a <i>marker</i> byte. The <i>file-index</i> is an index into the file_offset table; the <i>marker</i> byte is one of:</p>
 <dl> 
<dt>00</dt> 
<dd>Another <i>data</i> entry follows.</dd> 
<dt>80</dt> 
<dd>No more <i>data</i> entries follow.</dd>
</dl> <p>A <i>list</i> is:</p>
 <pre><b>{</b><i>type</i><b>}{</b><i>I</i><b>}...</b>x80
</pre> 
<p>that is: a <i>type</i> followed by one or more integers (<i>I</i>) followed by an \x80 byte where <i>type</i> defines the type of list, i.e., what the integers mean. Currently, there is only one type of list:</p>
<dl> 
<dt>01</dt> 
<dd>Meta-ID list. Meta-IDs are unique integers identifying which meta name(s) a word is associated with in the meta-name index.</dd> 
<dt>02</dt> 
<dd>Word-position list. Every word in a file has a position: the first word is 1, the second word is 2, etc. Each word position is stored as a delta from the previous position for compactness.</dd>
</dl> <h3>Stop-Word Entries</h3>
<p>Every stop-word entry in the <i>stop-word index</i> is of the form:</p>
 <pre><i>stop-word</i>0
</pre> 
<p>that is: every word is null-terminated.</p> <h3>Directory Entries</h3>
<p>Every directory entry in the <i>directory index++</i> is of the form:</p>
 <pre><i>directory-path</i>0
</pre> 
<p>that is: a null-terminated full pathname of a directory (not including the trailing slash). The pathnames are relative to where the indexing was performed (unless absolute paths were used).</p> <h3>File Entries</h3>
<p>Every file entry in the <i>file index</i> is of the form:</p>
 <pre><b>{</b><i>D</i><b>}</b><i>file-name</i>0<b>{</b><i>S</i><b>}{</b><i>W</i><b>}</b><i>file-title</i>0
</pre> 
<p>that is: the file's directory index++ (<i>D</i>) followed by a null-terminated file name followed by the file's size in bytes (<i>S</i>) followed by the number of words in the file (<i>W</i>) followed by the file's null-terminated title.</p>
<p>For an HTML or XHTML file, the title is what is between &lt;TITLE&gt; ... &lt;/TITLE&gt; pairs; for an MP3 file, the title is the value of title field; for a mail or news file, the title is the value of the Subject header; for a LaTeX file, the title is the argument of the \title command; for a Unix manual page file, the title is the contents of the first line within the NAME section. If a file is not one of those types of files, or is but does not have a title, the title is simply the file (not path) name.</p> <h3>Meta-Name Entries</h3>
<p>Every meta-name entry in the <i>meta-name index</i> is of the form:</p>
 <pre><i>meta-name</i>0<b>{</b><i>I</i><b>}</b>
</pre> 
<p>that is: a null-terminated meta-name followed by the ID (<i>I</i>).</p> <h2>CAVEATS</h2>
<p>Generated index files are machine-dependent (size of data types and byte-order).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b>search++</b>(1)</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>
