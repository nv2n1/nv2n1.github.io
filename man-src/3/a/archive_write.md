---
title: "archive_write(3)"
name: "archive_write"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write/"
description: "archive_write – functions for creating archives"
---

<p><code>archive_write</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a complete API for creating streaming archive files. The general process is to first create the struct archive object, set any desired options, initialize the archive, append entries, then close the archive and release all resources.</p> <h3>Create archive object</h3>
<p>See archive_write_new(3).</p>
<p>To write an archive, you must first obtain an initialized struct archive object from <code>archive_write_new</code>().</p> <h3>Enable filters and formats, configure block size and padding</h3>
<p>See archive_write_filter(3), archive_write_format(3) and archive_write_blocksize(3).</p>
<p>You can then modify this object for the desired operations with the various <code>archive_write_set_XXX</code>() functions. In particular, you will need to invoke appropriate <code>archive_write_add_XXX</code>() and <code>archive_write_set_XXX</code>() functions to enable the corresponding compression and format support.</p> <h3>Set options</h3>
<p>See archive_write_set_options(3).</p> <h3>Open archive</h3>
<p>See archive_write_open(3).</p>
<p>Once you have prepared the struct archive object, you call <code>archive_write_open</code>() to actually open the archive and prepare it for writing. There are several variants of this function; the most basic expects you to provide pointers to several functions that can provide blocks of bytes from the archive. There are convenience forms that allow you to specify a filename, file descriptor, <var>FILE *</var> object, or a block of memory from which to write the archive data.</p> <h3>Produce archive</h3>
<p>See archive_write_header(3) and archive_write_data(3).</p>
<p>Individual archive entries are written in a three-step process: You first initialize a struct archive_entry structure with information about the new entry. At a minimum, you should set the pathname of the entry and provide a <var>struct stat</var> with a valid <var>st_mode</var> field, which specifies the type of object and <var>st_size</var> field, which specifies the size of the data portion of the object.</p> <h3>Release resources</h3>
<p>See archive_write_free(3).</p>
<p>After all entries have been written, use the <code>archive_write_free</code>() function to release all resources.</p> <h2>EXAMPLES</h2>
<p>The following sketch illustrates basic usage of the library. In this example, the callback functions are simply wrappers around the standard <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), and <a href="/docs/linux/man/2-close/">close</a>(2) system calls.</p> <pre>#ifdef __linux__
#define	_FILE_OFFSET_BITS 64
#endif
#include &lt;sys/stat.h&gt;
#include &lt;archive.h&gt;
#include &lt;archive_entry.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;

struct mydata {
  const char *name;
  int fd;
};

int
myopen(struct archive *a, void *client_data)
{
  struct mydata *mydata = client_data;

  mydata-&gt;fd = open(mydata-&gt;name, O_WRONLY | O_CREAT, 0644);
  if (mydata-&gt;fd &gt;= 0)
    return (ARCHIVE_OK);
  else
    return (ARCHIVE_FATAL);
}

la_ssize_t
mywrite(struct archive *a, void *client_data, const void *buff, size_t n)
{
  struct mydata *mydata = client_data;

  return (write(mydata-&gt;fd, buff, n));
}

int
myclose(struct archive *a, void *client_data)
{
  struct mydata *mydata = client_data;

  if (mydata-&gt;fd &gt; 0)
    close(mydata-&gt;fd);
  return (0);
}

void
write_archive(const char *outname, const char **filename)
{
  struct mydata *mydata = malloc(sizeof(struct mydata));
  struct archive *a;
  struct archive_entry *entry;
  struct stat st;
  char buff[8192];
  int len;
  int fd;

  a = archive_write_new();
  mydata-&gt;name = outname;
  /* Set archive format and filter according to output file extension.
   * If it fails, set default format. Platform depended function.
   * See supported formats in archive_write_set_format_filter_by_ext.c */
  if (archive_write_set_format_filter_by_ext(a, outname) != ARCHIVE_OK)  {
    archive_write_add_filter_gzip(a);
    archive_write_set_format_ustar(a);
  }
  archive_write_open(a, mydata, myopen, mywrite, myclose);
  while (*filename) {
    stat(*filename, &amp;st);
    entry = archive_entry_new();
    archive_entry_copy_stat(entry, &amp;st);
    archive_entry_set_pathname(entry, *filename);
    archive_write_header(a, entry);
    if ((fd = open(*filename, O_RDONLY)) != -1) {
      len = read(fd, buff, sizeof(buff));
      while (len &gt; 0) {
        archive_write_data(a, buff, len);
        len = read(fd, buff, sizeof(buff));
      }
      close(fd);
    }
    archive_entry_free(entry);
    filename++;
  }
  archive_write_free(a);
}

int main(int argc, const char **argv)
{
  const char *outname;
  argv++;
  outname = *argv++;
  write_archive(outname, argv);
  return 0;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p> <h2>BUGS</h2>
<p>There are many peculiar bugs in historic tar implementations that may cause certain programs to reject archives written by this library. For example, several historic implementations calculated header checksums incorrectly and will thus reject valid archives; GNU tar does not fully support pax interchange format; some old tar implementations required specific field terminations.</p>
<p>The default pax interchange format eliminates most of the historic tar limitations and provides a generic key/value attribute facility for vendor-defined extensions. One oversight in POSIX is the failure to provide a standard attribute for large device numbers. This library uses “SCHILY.devminor” and “SCHILY.devmajor” for device numbers that exceed the range supported by the backwards-compatible ustar header. These keys are compatible with Joerg Schilling's <code>star</code> archiver. Other implementations may not recognize these keys and will thus be unable to correctly restore device nodes with large device numbers from archives created by this library.</p>
