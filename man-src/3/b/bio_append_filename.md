---
title: "BIO_append_filename(3)"
name: "bio_append_filename"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_append_filename/"
description: "BIO_s_file, BIO_new_file, BIO_new_fp, BIO_set_fp, BIO_get_fp, BIO_read_filename, BIO_write_filename, BIO_append_filename, BIO_rw_filename – FILE bio"
---

<p>BIO_s_file, BIO_new_file, BIO_new_fp, BIO_set_fp, BIO_get_fp, BIO_read_filename, BIO_write_filename, BIO_append_filename, BIO_rw_filename – FILE bio</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_file(void);
 BIO *BIO_new_file(const char *filename, const char *mode);
 BIO *BIO_new_fp(FILE *stream, int flags);
 long BIO_set_fp(BIO *b, FILE *fp, int flags);
 long BIO_get_fp(BIO *b, FILE **fpp);
 int BIO_read_filename(BIO *b, char *name);
 int BIO_write_filename(BIO *b, char *name);
 int BIO_append_filename(BIO *b, char *name);
 int BIO_rw_filename(BIO *b, char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_file()</b> returns the BIO file method. As its name implies it is a wrapper round the stdio FILE structure and it is a source/sink BIO.</p>
<p>Calls to <b>BIO_read_ex()</b> and <b>BIO_write_ex()</b> read and write data to the underlying stream. <b>BIO_gets()</b> and <b>BIO_puts()</b> are supported on file BIOs.</p>
<p><b>BIO_flush()</b> on a file BIO calls the <b>fflush()</b> function on the wrapped stream.</p>
<p><b>BIO_reset()</b> attempts to change the file pointer to the start of file using fseek(stream, 0, 0).</p>
<p><b>BIO_seek()</b> sets the file pointer to position <b>ofs</b> from start of file using fseek(stream, ofs, 0).</p>
<p><b>BIO_eof()</b> calls <b>feof()</b>.</p>
<p>Setting the BIO_CLOSE flag calls <b>fclose()</b> on the stream when the BIO is freed.</p>
<p><b>BIO_new_file()</b> creates a new file BIO with mode <b>mode</b> the meaning of <b>mode</b> is the same as the stdio function <b>fopen()</b>. The BIO_CLOSE flag is set on the returned BIO.</p>
<p><b>BIO_new_fp()</b> creates a file BIO wrapping <b>stream</b>. Flags can be: BIO_CLOSE, BIO_NOCLOSE (the close flag) BIO_FP_TEXT (sets the underlying stream to text mode, default is binary: this only has any effect under Win32).</p>
<p><b>BIO_set_fp()</b> sets the fp of a file BIO to <b>fp</b>. <b>flags</b> has the same meaning as in <b>BIO_new_fp()</b>, it is a macro.</p>
<p><b>BIO_get_fp()</b> retrieves the fp of a file BIO, it is a macro.</p>
<p><b>BIO_seek()</b> is a macro that sets the position pointer to <b>offset</b> bytes from the start of file.</p>
<p><b>BIO_tell()</b> returns the value of the position pointer.</p>
<p><b>BIO_read_filename()</b>, <b>BIO_write_filename()</b>, <b>BIO_append_filename()</b> and <b>BIO_rw_filename()</b> set the file BIO <b>b</b> to use file <b>name</b> for reading, writing, append or read write respectively.</p> <h2>NOTES</h2>
<p>When wrapping stdout, stdin or stderr the underlying stream should not normally be closed so the BIO_NOCLOSE flag should be set.</p>
<p>Because the file BIO calls the underlying stdio functions any quirks in stdio behaviour will be mirrored by the corresponding BIO.</p>
<p>On Windows BIO_new_files reserves for the filename argument to be UTF-8 encoded. In other words if you have to make it work in multi- lingual environment, encode filenames in UTF-8.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_file()</b> returns the file BIO method.</p>
<p><b>BIO_new_file()</b> and <b>BIO_new_fp()</b> return a file BIO or NULL if an error occurred.</p>
<p><b>BIO_set_fp()</b> and <b>BIO_get_fp()</b> return 1 for success or &lt;=0 for failure.</p>
<p><b>BIO_seek()</b> returns 0 for success or negative values for failure.</p>
<p><b>BIO_tell()</b> returns the current file position or negative values for failure.</p>
<p><b>BIO_read_filename()</b>, <b>BIO_write_filename()</b>, <b>BIO_append_filename()</b> and <b>BIO_rw_filename()</b> return 1 for success or &lt;=0 for failure. An error is also returned if the file does not exist.</p> <h2>EXAMPLES</h2>
<p>File BIO &quot;hello world&quot;:</p>

<pre> BIO *bio_out;
 bio_out = BIO_new_fp(stdout, BIO_NOCLOSE);
 BIO_printf(bio_out, &quot;Hello World\n&quot;);
</pre>
<p>Alternative technique:</p>

<pre> BIO *bio_out;
 bio_out = BIO_new(BIO_s_file());
 if (bio_out == NULL)
     /* Error */
 if (BIO_set_fp(bio_out, stdout, BIO_NOCLOSE) &lt;= 0)
     /* Error */
 BIO_printf(bio_out, &quot;Hello World\n&quot;);
</pre>
<p>Write to a file:</p>

<pre> BIO *out;
 out = BIO_new_file(&quot;filename.txt&quot;, &quot;w&quot;);
 if (!out)
     /* Error */
 BIO_printf(out, &quot;Hello World\n&quot;);
 BIO_free(out);
</pre>
<p>Alternative technique:</p>

<pre> BIO *out;
 out = BIO_new(BIO_s_file());
 if (out == NULL)
     /* Error */
 if (BIO_write_filename(out, &quot;filename.txt&quot;) &lt;= 0)
     /* Error */
 BIO_printf(out, &quot;Hello World\n&quot;);
 BIO_free(out);
</pre> <h2>BUGS</h2>
<p><b>BIO_reset()</b> and <b>BIO_seek()</b> are implemented using <b>fseek()</b> on the underlying stream. The return value for <b>fseek()</b> is 0 for success or -1 if an error occurred this differs from other types of BIO which will typically return 1 for success and a non positive value if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>BIO_seek</b>(3), <b>BIO_tell</b>(3), <b>BIO_reset</b>(3), <b>BIO_flush</b>(3), <b>BIO_read_ex</b>(3), <b>BIO_write_ex</b>(3), <b>BIO_puts</b>(3), <b>BIO_gets</b>(3), <b>BIO_printf</b>(3), <b>BIO_set_close</b>(3), <b>BIO_get_close</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
