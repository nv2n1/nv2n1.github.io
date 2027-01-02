---
title: "libwget-utils(3)"
name: "libwget-utils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-utils/"
description: "libwget-utils – General utility functions"
---

<p>libwget-utils – General utility functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>size_t wget_strlcpy (char *dst, const char *src, size_t size)
ssize_t wget_strscpy (char *dst, const char *src, size_t size)
int wget_strcmp (const char *s1, const char *s2)
int wget_strcasecmp (const char *s1, const char *s2)
int wget_strcasecmp_ascii (const char *s1, const char *s2)
int wget_strncasecmp_ascii (const char *s1, const char *s2, size_t n)
char * wget_strtolower (char *s)
int wget_strncmp (const char *s1, const char *s2, size_t n)
int wget_strncasecmp (const char *s1, const char *s2, size_t n)
void wget_memtohex (const unsigned char *src, size_t src_len, char *dst, size_t dst_size)
void wget_millisleep (int ms)
long long wget_get_timemillis (void)
int wget_percent_unescape (char *src)
int wget_match_tail (const char *s, const char *tail)
int wget_match_tail_nocase (const char *s, const char *tail)
char * wget_strnglob (const char *str, size_t n, int flags)
char * wget_human_readable (char *buf, size_t bufsize, uint64_t n)
int wget_get_screen_size (int *width, int *height)</code></pre><h2>Detailed Description</h2>
<p>This is a collections of short routines that are used with libwget and/or Wget code. They may be useful to other developers that is why they are exported.</p> <h2>Function Documentation</h2> <h3>size_t wget_strlcpy (char * dst, const char * src, size_t size)</h3>
<p><b>Parameters</b></p>
<p><i>dst</i> Output string buffer
<br/>
<i>src</i> Input string
<br/>
<i>size</i> Size of dst</p>
<p><b>Returns</b></p>
<p>Length of src</p>
<p>Copy string src into dst with overflow checking.</p>

<p>This is the same as snprintf(dst,size,&quot;%s&quot;,src) but faster and more elegant.</p>

<p>If src is NULL, the return value is 0 and nothing is written. If \ dst is NULL, the return value is the length of src and nothing is written.</p> <h3>ssize_t wget_strscpy (char * dst, const char * src, size_t size)</h3>
<p><b>Parameters</b></p>
<p><i>dst</i> Output string buffer
<br/>
<i>src</i> Input string
<br/>
<i>size</i> Size of dst</p>
<p><b>Returns</b></p>
<p>Number of copied bytes (excluding trailing 0) or -1 when src doesn't fit into dst</p>
<p>Copy string src into dst with overflow checking.</p>

<p>If either dst is NULL or size is 0, the return value is -1 and nothing is written. If src is NULL and size is 0, the return value is -1. If src is NULL and size is &gt;0, the return value is 0 and dst is an empty string.</p>

<p>Else the return value is the number of bytes copied to dst excluding the terminating 0.</p> <h3>int wget_strcmp (const char * s1, const char * s2)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are NULL
<br/> -1 if s1 is NULL and s2 is not NULL
<br/> 1 if s1 is not NULL and s2 is NULL else it returns strcmp(s1, s2)</p>
<p>This functions compares s1 and s2 in the same way as strcmp() does, except that it also handles NULL values.</p> <h3>int wget_strcasecmp (const char * s1, const char * s2)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are NULL
<br/> -1 if s1 is NULL and s2 is not NULL
<br/> 1 if s1 is not NULL and s2 is NULL else it returns strcasecmp(s1, s2)</p>
<p>This functions compares s1 and s2 in the same way as strcasecmp() does, except that it also handles NULL values.</p> <h3>int wget_strcasecmp_ascii (const char * s1, const char * s2)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are the same disregarding case for ASCII letters a-z
<br/> 0 if both s1 and s2 are NULL
<br/> &lt;0 if s1 is NULL and s2 is not NULL or s1 is smaller than s2
<br/> &gt;0 if s2 is NULL and s1 is not NULL or s1 is greater than s2.</p>
<p>This functions compares s1 and s2 as ASCII strings, case insensitive. It also accepts NULL values.</p> <h3>int wget_strncasecmp_ascii (const char * s1, const char * s2, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String
<br/>
<i>n</i> Max. number of chars to compare</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are the same disregarding case for ASCII letters a-z
<br/> 0 if both s1 and s2 are NULL
<br/> &lt;0 if s1 is NULL and s2 is not NULL or s1 is smaller than s2
<br/> &gt;0 if s2 is NULL and s1 is not NULL or s1 is greater than s2.</p>
<p>This functions compares s1 and s2 as ASCII strings, case insensitive, up to a max number of n chars. It also accepts NULL values.</p> <h3>char * wget_strtolower (char * s)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> String to convert</p>
<p><b>Returns</b></p>
<p>Value of s</p>
<p>Converts ASCII string s to lowercase in place.</p> <h3>int wget_strncmp (const char * s1, const char * s2, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String
<br/>
<i>n</i> Max. number of chars to compare</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are the same or if both s1 and s2 are NULL
<br/> &lt;0 if s1 is NULL and s2 is not NULL or s1 is smaller than s2
<br/> &gt;0 if s2 is NULL and s1 is not NULL or s1 is greater than s2.</p>
<p>This functions compares s1 and s2 in the same way as strncmp() does, except that it also handles NULL values.</p> <h3>int wget_strncasecmp (const char * s1, const char * s2, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>s1</i> String
<br/>
<i>s2</i> String
<br/>
<i>n</i> Max. number of chars to compare</p>
<p><b>Returns</b></p>
<p>0 if both s1 and s2 are the same disregarding case or if both s1 and s2 are NULL
<br/> &lt;0 if s1 is NULL and s2 is not NULL or s1 is smaller than s2
<br/> &gt;0 if s2 is NULL and s1 is not NULL or s1 is greater than s2.</p>
<p>This functions compares s1 and s2 in the same way as strncasecmp() does, except that it also handles NULL values.</p> <h3>void wget_memtohex (const unsigned char * src, size_t src_len, char * dst, size_t dst_size)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> Pointer to input buffer
<br/>
<i>src_len</i> Number of bytes to encode
<br/>
<i>dst</i> Buffer to hold the encoded string
<br/>
<i>dst_size</i> Size of dst in bytes</p>
<p>Encodes a number of bytes into a lowercase hexadecimal C string.</p> <h3>void wget_millisleep (int ms)</h3>
<p><b>Parameters</b></p>
<p><i>ms</i> Number of milliseconds to sleep</p>
<p>Pause for ms milliseconds.</p> <h3>long long wget_get_timemillis (void )</h3>
<p>Return the current milliseconds since the epoch.</p> <h3>int wget_percent_unescape (char * src)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> String to unescape</p>
<p><b>Returns</b></p>
<p>0 if the string did not change
<br/> 1 if unescaping took place</p>
<p>Does an inline percent unescape. Each occurrence of xx (x = hex digit) will converted into it's byte representation.</p> <h3>int wget_match_tail (const char * s, const char * tail)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> String
<br/>
<i>tail</i> String</p>
<p><b>Returns</b></p>
<p>1 if tail matches the end of s, 0 if not</p>
<p>Checks if tail matches the end of the string s.</p> <h3>int wget_match_tail_nocase (const char * s, const char * tail)</h3>
<p><b>Parameters</b></p>
<p><i>s</i> String
<br/>
<i>tail</i> String</p>
<p><b>Returns</b></p>
<p>1 if tail matches the end of s, 0 if not</p>
<p>Checks if tail matches the end of the string s, disregarding the case, ASCII only.</p> <h3>char * wget_strnglob (const char * str, size_t n, int flags)</h3>
<p><b>Parameters</b></p>
<p><i>str</i> String to run glob() against
<br/>
<i>n</i> Length of string
<br/>
<i>flags</i> Flags to pass to glob()</p>
<p><b>Returns</b></p>
<p>Expanded string after running glob</p>
<p>Finds a pathname by running <a href="/docs/linux/man/3-glob/">glob</a>(3) on the pattern in the first n bytes of globstr. Returns a newly allocated string with the first n bytes replaced with the matching pattern obtained via <a href="/docs/linux/man/3-glob/">glob</a>(3) if one was found. Otherwise it returns NULL.</p> <h3>char * wget_human_readable (char * buf, size_t bufsize, uint64_t n)</h3>
<p><b>Parameters</b></p>
<p><i>buf</i> Result buffer
<br/>
<i>bufsize</i> Size of /p buf
<br/>
<i>n</i> Number to convert</p>
<p><b>Returns</b></p>
<p>Pointer to printable representation of n</p>
<p>Returns a human readable representation of n. n, a byte quantity, is converted to a human-readable abbreviated form a la sizes printed by `ls -lh'. The result is written into the provided buffer.</p>

<p>Unlike `with_thousand_seps', this approximates to the nearest unit. Quoting GNU libit: &quot;Most people visually process strings of 3-4digits effectively, but longer strings of digits are more prone tomisinterpretation. Hence, converting to an abbreviated formusually improves readability.&quot;</p>

<p>This intentionally uses kilobyte (KB), megabyte (MB), etc. in their original computer-related meaning of &quot;powers of 1024&quot;. We don't use the &quot;*bibyte&quot; names invented in 1998, and seldom used in practice. Wikipedia's entry on &quot;binary prefix&quot; discusses this in some detail.</p> <h3>int wget_get_screen_size (int * width, int * height)</h3>
<p><b>Parameters</b></p>
<p><i>width</i> Number of columns in terminal
<br/>
<i>height</i> Number of rows in terminal</p>
<p><b>Returns</b></p>
<p>Upon successful completion, wget_get_screen_size will return 0, and the values of width and height will be set accordingly. If an error was encountered, the function will return -1 without touching the values of width and height.</p>
<p>Get the size of the terminal to which the output is currently printed (stderr). This function accepts two int pointers and will set their values to the width and height of the active terminal in number of columns. If either of the parameter is NULL, its value will not be set by the function.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
