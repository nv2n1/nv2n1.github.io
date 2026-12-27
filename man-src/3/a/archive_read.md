---
title: "archive_read(3)"
name: "archive_read"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read/"
description: "archive_read – functions for reading streaming archives"
---

<p><code>archive_read</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a complete API for reading streaming archives. The general process is to first create the struct archive object, set options, initialize the reader, iterate over the archive headers and associated data, then close the archive and release all resources.</p> <h3>Create archive object</h3>
<p>See archive_read_new(3).</p>
<p>To read an archive, you must first obtain an initialized struct archive object from <code>archive_read_new</code>().</p> <h3>Enable filters and formats</h3>
<p>See archive_read_filter(3) and archive_read_format(3).</p>
<p>You can then modify this object for the desired operations with the various <code>archive_read_set_XXX</code>() and <code>archive_read_support_XXX</code>() functions. In particular, you will need to invoke appropriate <code>archive_read_support_XXX</code>() functions to enable the corresponding compression and format support. Note that these latter functions perform two distinct operations: they cause the corresponding support code to be linked into your program, and they enable the corresponding auto-detect code. Unless you have specific constraints, you will generally want to invoke <code>archive_read_support_filter_all</code>() and <code>archive_read_support_format_all</code>() to enable auto-detect for all formats and compression types currently supported by the library.</p> <h3>Set options</h3>
<p>See archive_read_set_options(3).</p> <h3>Open archive</h3>
<p>See archive_read_open(3).</p>
<p>Once you have prepared the struct archive object, you call <code>archive_read_open</code>() to actually open the archive and prepare it for reading. There are several variants of this function; the most basic expects you to provide pointers to several functions that can provide blocks of bytes from the archive. There are convenience forms that allow you to specify a filename, file descriptor, <var>FILE *</var> object, or a block of memory from which to read the archive data. Note that the core library makes no assumptions about the size of the blocks read; callback functions are free to read whatever block size is most appropriate for the medium.</p> <h3>Consume archive</h3>
<p>See archive_read_header(3), archive_read_data(3) and archive_read_extract(3).</p>
<p>Each archive entry consists of a header followed by a certain amount of data. You can obtain the next header with <code>archive_read_next_header</code>(), which returns a pointer to an struct archive_entry structure with information about the current archive element. If the entry is a regular file, then the header will be followed by the file data. You can use <code>archive_read_data</code>() (which works much like the <a href="/docs/linux/man/2-read/">read</a>(2) system call) to read this data from the archive, or <code>archive_read_data_block</code>() which provides a slightly more efficient interface. You may prefer to use the higher-level <code>archive_read_data_skip</code>(), which reads and discards the data for this entry, <code>archive_read_data_into_fd</code>(), which copies the data to the provided file descriptor, or <code>archive_read_extract</code>(), which recreates the specified entry on disk and copies data from the archive. In particular, note that <code>archive_read_extract</code>() uses the struct archive_entry structure that you provide it, which may differ from the entry just read from the archive. In particular, many applications will want to override the pathname, file permissions, or ownership.</p> <h3>Release resources</h3>
<p>See archive_read_free(3).</p>
<p>Once you have finished reading data from the archive, you should call <code>archive_read_close</code>() to close the archive, then call <code>archive_read_free</code>() to release all resources, including all memory allocated by the library.</p> <h2>EXAMPLES</h2>
<p>The following illustrates basic usage of the library. In this example, the callback functions are simply wrappers around the standard <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), and <a href="/docs/linux/man/2-close/">close</a>(2) system calls.</p> <pre>void
list_archive(const char *name)
{
  struct mydata *mydata;
  struct archive *a;
  struct archive_entry *entry;

  mydata = malloc(sizeof(struct mydata));
  a = archive_read_new();
  mydata-&gt;name = name;
  archive_read_support_filter_all(a);
  archive_read_support_format_all(a);
  archive_read_open(a, mydata, myopen, myread, myclose);
  while (archive_read_next_header(a, &amp;entry) == ARCHIVE_OK) {
    printf(&quot;%s\n&quot;,archive_entry_pathname(entry));
    archive_read_data_skip(a);
  }
  archive_read_free(a);
  free(mydata);
}

la_ssize_t
myread(struct archive *a, void *client_data, const void **buff)
{
  struct mydata *mydata = client_data;

  *buff = mydata-&gt;buff;
  return (read(mydata-&gt;fd, mydata-&gt;buff, 10240));
}

int
myopen(struct archive *a, void *client_data)
{
  struct mydata *mydata = client_data;

  mydata-&gt;fd = open(mydata-&gt;name, O_RDONLY);
  return (mydata-&gt;fd &gt;= 0 ? ARCHIVE_OK : ARCHIVE_FATAL);
}

int
myclose(struct archive *a, void *client_data)
{
  struct mydata *mydata = client_data;

  if (mydata-&gt;fd &gt; 0)
    close(mydata-&gt;fd);
  return (ARCHIVE_OK);
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read_data(3), archive_read_extract(3), archive_read_filter(3), archive_read_format(3), archive_read_header(3), archive_read_new(3), archive_read_open(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p> <h2>BUGS</h2>
<p>Many traditional archiver programs treat empty files as valid empty archives. For example, many implementations of <a href="/docs/linux/man/1-tar/">tar</a>(1) allow you to append entries to an empty file. Of course, it is impossible to determine the format of an empty file by inspecting the contents, so this library treats empty files as having a special “empty” format.</p>
