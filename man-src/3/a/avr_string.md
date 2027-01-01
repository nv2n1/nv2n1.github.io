---
title: "avr_string(3)"
name: "avr_string"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avr_string/"
description: "avr_string – <string.h>: Strings"
---

<p>avr_string – &lt;string.h&gt;: Strings</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define _FFS(x)</code></pre><h3>Functions</h3><pre><code>int ffs (int __val)
int ffsl (long __val)
int ffsll (long long __val)
void * memccpy (void *, const void *, int, size_t)
void * memchr (const void *, int, size_t)
int memcmp (const void *, const void *, size_t)
void * memcpy (void *, const void *, size_t)
void * memmem (const void *, size_t, const void *, size_t)
void * memmove (void *, const void *, size_t)
void * memrchr (const void *, int, size_t)
void * memset (void *, int, size_t)
char * strcat (char *, const char *)
char * strchr (const char *, int)
char * strchrnul (const char *, int)
int strcmp (const char *, const char *)
char * strcpy (char *, const char *)
int strcasecmp (const char *, const char *)
char * strcasestr (const char *, const char *)
size_t strcspn (const char *__s, const char *__reject)
char * strdup (const char *s1)
char * strndup (const char *s, size_t n)
size_t strlcat (char *, const char *, size_t)
size_t strlcpy (char *, const char *, size_t)
size_t strlen (const char *)
char * strlwr (char *)
char * strncat (char *, const char *, size_t)
int strncmp (const char *, const char *, size_t)
char * strncpy (char *, const char *, size_t)
int strncasecmp (const char *, const char *, size_t)
size_t strnlen (const char *, size_t)
char * strpbrk (const char *__s, const char *__accept)
char * strrchr (const char *, int)
char * strrev (char *)
char * strstr (const char *, const char *)
char * strtok (char *, const char *)
char * strtok_r (char *, const char *, char **)
char * strupr (char *)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;string.h&gt; 
</pre>
<p>The string functions perform string operations on NULL terminated strings.</p>

<p><b>Note</b></p>
<p>If the strings you are working on resident in program space (flash), you will need to use the string functions described in <b>&lt;avr/pgmspace.h&gt;: Program Space Utilities</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define _FFS( x)</h3>
<p>This macro finds the first (least significant) bit set in the input value.</p>

<p>This macro is very similar to the function <b>ffs()</b> except that it evaluates its argument at compile-time, so it should only be applied to compile-time constant expressions where it will reduce to a constant itself. Application of this macro to expressions that are not constant at compile-time is not recommended, and might result in a huge amount of code generated.</p>

<p><b>Returns</b></p>
<p>The <b>_FFS()</b> macro returns the position of the first (least significant) bit set in the word val, or 0 if no bits are set. The least significant bit is position 1. Only 16 bits of argument are evaluted.</p> <h2>Function Documentation</h2> <h3>int ffs (int val) [extern]</h3>
<p>This function finds the first (least significant) bit set in the input value.</p>
<p><b>Returns</b></p>
<p>The <b>ffs()</b> function returns the position of the first (least significant) bit set in the word val, or 0 if no bits are set. The least significant bit is position 1.</p>
<p><b>Note</b></p>
<p>For expressions that are constant at compile time, consider using the <b>_FFS</b> macro instead.</p> <h3>int ffsl (long __val) [extern]</h3>
<p>Same as <b>ffs()</b>, for an argument of type long.</p> <h3>int ffsll (long long __val) [extern]</h3>
<p>Same as <b>ffs()</b>, for an argument of type long long.</p> <h3>void * memccpy (void * dest, const void * src, int val, size_t len) [extern]</h3>
<p>Copy memory area. The <b>memccpy()</b> function copies no more than len bytes from memory area src to memory area dest, stopping when the character val is found.</p>

<p><b>Returns</b></p>
<p>The <b>memccpy()</b> function returns a pointer to the next character in dest after val, or NULL if val was not found in the first len characters of src.</p> <h3>void * memchr (const void * src, int val, size_t len) [extern]</h3>
<p>Scan memory for a character. The <b>memchr()</b> function scans the first len bytes of the memory area pointed to by src for the character val. The first byte to match val (interpreted as an unsigned character) stops the operation.</p>

<p><b>Returns</b></p>
<p>The <b>memchr()</b> function returns a pointer to the matching byte or NULL if the character does not occur in the given memory area.</p> <h3>int memcmp (const void * s1, const void * s2, size_t len) [extern]</h3>
<p>Compare memory areas. The <b>memcmp()</b> function compares the first len bytes of the memory areas s1 and s2. The comparision is performed using unsigned char operations.</p>

<p><b>Returns</b></p>
<p>The <b>memcmp()</b> function returns an integer less than, equal to, or greater than zero if the first len bytes of s1 is found, respectively, to be less than, to match, or be greater than the first len bytes of s2.</p>
<p><b>Note</b></p>
<p>Be sure to store the result in a 16 bit variable since you may get incorrect results if you use an unsigned char or char due to truncation.</p>
<p><b>Warning</b></p>
<p>This function is not -mint8 compatible, although if you only care about testing for equality, this function should be safe to use.</p> <h3>void * memcpy (void * dest, const void * src, size_t len) [extern]</h3>
<p>Copy a memory area. The <b>memcpy()</b> function copies len bytes from memory area src to memory area dest. The memory areas may not overlap. Use <b>memmove()</b> if the memory areas do overlap.</p>

<p><b>Returns</b></p>
<p>The <b>memcpy()</b> function returns a pointer to dest.</p> <h3>void * memmem (const void * s1, size_t len1, const void * s2, size_t len2) [extern]</h3>
<p>The <b>memmem()</b> function finds the start of the first occurrence of the substring s2 of length len2 in the memory area s1 of length len1.</p>

<p><b>Returns</b></p>
<p>The <b>memmem()</b> function returns a pointer to the beginning of the substring, or NULL if the substring is not found. If len2 is zero, the function returns s1.</p> <h3>void * memmove (void * dest, const void * src, size_t len) [extern]</h3>
<p>Copy memory area. The <b>memmove()</b> function copies len bytes from memory area src to memory area dest. The memory areas may overlap.</p>

<p><b>Returns</b></p>
<p>The <b>memmove()</b> function returns a pointer to dest.</p> <h3>void * memrchr (const void * src, int val, size_t len) [extern]</h3>
<p>The <b>memrchr()</b> function is like the <b>memchr()</b> function, except that it searches backwards from the end of the len bytes pointed to by src instead of forwards from the front. (Glibc, GNU extension.)</p>

<p><b>Returns</b></p>
<p>The <b>memrchr()</b> function returns a pointer to the matching byte or NULL if the character does not occur in the given memory area.</p> <h3>void * memset (void * dest, int val, size_t len) [extern]</h3>
<p>Fill memory with a constant byte. The <b>memset()</b> function fills the first len bytes of the memory area pointed to by dest with the constant byte val.</p>

<p><b>Returns</b></p>
<p>The <b>memset()</b> function returns a pointer to the memory area dest.</p> <h3>int strcasecmp (const char * s1, const char * s2) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strcasecmp()</b> function compares the two strings s1 and s2, ignoring the case of the characters.</p>

<p><b>Returns</b></p>
<p>The <b>strcasecmp()</b> function returns an integer less than, equal to, or greater than zero if s1 is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strcasecmp()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>char * strcasestr (const char * s1, const char * s2) [extern]</h3>
<p>The <b>strcasestr()</b> function finds the first occurrence of the substring s2 in the string s1. This is like <b>strstr()</b>, except that it ignores case of alphabetic symbols in searching for the substring. (Glibc, GNU extension.)</p>

<p><b>Returns</b></p>
<p>The <b>strcasestr()</b> function returns a pointer to the beginning of the substring, or NULL if the substring is not found. If s2 points to a string of zero length, the function returns s1.</p> <h3>char * strcat (char * dest, const char * src) [extern]</h3>
<p>Concatenate two strings. The <b>strcat()</b> function appends the src string to the dest string overwriting the '\0' character at the end of dest, and then adds a terminating '\0' character. The strings may not overlap, and the dest string must have enough space for the result.</p>

<p><b>Returns</b></p>
<p>The <b>strcat()</b> function returns a pointer to the resulting string dest.</p> <h3>char * strchr (const char * src, int val) [extern]</h3>
<p>Locate character in string.</p>
<p><b>Returns</b></p>
<p>The <b>strchr()</b> function returns a pointer to the first occurrence of the character val in the string src, or NULL if the character is not found.</p><p> <br/> Here &quot;character&quot; means &quot;byte&quot; -- these functions do not work with wide or multi-byte characters.</p> <h3>char * strchrnul (const char * s, int c) [extern]</h3>
<p>The <b>strchrnul()</b> function is like <b>strchr()</b> except that if c is not found in s, then it returns a pointer to the null byte at the end of s, rather than NULL. (Glibc, GNU extension.)</p>

<p><b>Returns</b></p>
<p>The <b>strchrnul()</b> function returns a pointer to the matched character, or a pointer to the null byte at the end of s (i.e., s+strlen(s)) if the character is not found.</p> <h3>int strcmp (const char * s1, const char * s2) [extern]</h3>
<p>Compare two strings. The <b>strcmp()</b> function compares the two strings s1 and s2.</p>

<p><b>Returns</b></p>
<p>The <b>strcmp()</b> function returns an integer less than, equal to, or greater than zero if s1 is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strcmp()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>char * strcpy (char * dest, const char * src) [extern]</h3>
<p>Copy a string. The <b>strcpy()</b> function copies the string pointed to by src (including the terminating '\0' character) to the array pointed to by dest. The strings may not overlap, and the destination string dest must be large enough to receive the copy.</p>

<p><b>Returns</b></p>
<p>The <b>strcpy()</b> function returns a pointer to the destination string dest.</p>
<p><b>Note</b></p>
<p>If the destination string of a <b>strcpy()</b> is not large enough (that is, if the programmer was stupid/lazy, and failed to check the size before copying) then anything might happen. Overflowing fixed length strings is a favourite cracker technique.</p> <h3>size_t strcspn (const char * s, const char * reject) [extern]</h3>
<p>The <b>strcspn()</b> function calculates the length of the initial segment of s which consists entirely of characters not in reject.</p>

<p><b>Returns</b></p>
<p>The <b>strcspn()</b> function returns the number of characters in the initial segment of s which are not in the string reject. The terminating zero is not considered as a part of string.</p> <h3>char * strdup (const char * s1) [extern]</h3>
<p>Duplicate a string. The <b>strdup()</b> function allocates memory and copies into it the string addressed by s1, including the terminating null character.</p>

<p><b>Warning</b></p>
<p>The <b>strdup()</b> function calls malloc() to allocate the memory for the duplicated string! The user is responsible for freeing the memory by calling free().</p>
<p><b>Returns</b></p>
<p>The <b>strdup()</b> function returns a pointer to the resulting string dest. If malloc() cannot allocate enough storage for the string, <b>strdup()</b> will return NULL.</p>
<p><b>Warning</b></p>
<p>Be sure to check the return value of the <b>strdup()</b> function to make sure that the function has succeeded in allocating the memory!</p> <h3>size_t strlcat (char * dst, const char * src, size_t siz) [extern]</h3>
<p>Concatenate two strings. Appends src to string dst of size siz (unlike <b>strncat()</b>, siz is the full size of dst, not space left). At most siz-1 characters will be copied. Always '\0' terminated (unless siz &lt;= strlen(dst)).</p>

<p><b>Returns</b></p>
<p>The <b>strlcat()</b> function returns strlen(src) + MIN(siz, strlen(initial dst)). If retval &gt;= siz, truncation occurred.</p>
<p>Appends src to string dst of size siz (unlike <b>strncat()</b>, siz is the full size of dst, not space left). At most siz-1 characters will be copied. Always NULL terminates (unless siz &lt;= strlen(dst)).</p>

<p><b>Returns</b></p>
<p>The <b>strlcat()</b> function returns strlen(src) + MIN(siz, strlen(initial dst)). If retval &gt;= siz, truncation occurred.</p> <h3>size_t strlcpy (char * dst, const char * src, size_t siz) [extern]</h3>
<p>Copy a string. Copy src to string dst of size siz. At most siz-1 characters will be copied. Always '\0' terminated (unless siz == 0).</p>

<p><b>Returns</b></p>
<p>The <b>strlcpy()</b> function returns strlen(src). If retval &gt;= siz, truncation occurred.</p>
<p>Copy src to string dst of size siz. At most siz-1 characters will be copied. Always NULL terminates (unless siz == 0).</p>

<p><b>Returns</b></p>
<p>The <b>strlcpy()</b> function returns strlen(src). If retval &gt;= siz, truncation occurred.</p> <h3>size_t strlen (const char * src) [extern]</h3>
<p>Calculate the length of a string. The <b>strlen()</b> function calculates the length of the string src, not including the terminating '\0' character.</p>

<p><b>Returns</b></p>
<p>The <b>strlen()</b> function returns the number of characters in src.</p> <h3>char * strlwr (char * s) [extern]</h3>
<p>Convert a string to lower case. The <b>strlwr()</b> function will convert a string to lower case. Only the upper case alphabetic characters [A .. Z] are converted. Non-alphabetic characters will not be changed.</p>

<p><b>Returns</b></p>
<p>The <b>strlwr()</b> function returns a pointer to the converted string. Conversion is perfomed in-place.</p> <h3>int strncasecmp (const char * s1, const char * s2, size_t len) [extern]</h3>
<p>Compare two strings ignoring case. The <b>strncasecmp()</b> function is similar to <b>strcasecmp()</b>, except it only compares the first len characters of s1.</p>

<p><b>Returns</b></p>
<p>The <b>strncasecmp()</b> function returns an integer less than, equal to, or greater than zero if s1 (or the first len bytes thereof) is found, respectively, to be less than, to match, or be greater than s2. A consequence of the ordering used by <b>strncasecmp()</b> is that if s1 is an initial substring of s2, then s1 is considered to be &quot;less than&quot; s2.</p> <h3>char * strncat (char * dest, const char * src, size_t len) [extern]</h3>
<p>Concatenate two strings. The <b>strncat()</b> function is similar to <b>strcat()</b>, except that only the first len characters of src are appended to dest.</p>

<p><b>Returns</b></p>
<p>The <b>strncat()</b> function returns a pointer to the resulting string dest.</p> <h3>int strncmp (const char * s1, const char * s2, size_t len) [extern]</h3>
<p>Compare two strings. The <b>strncmp()</b> function is similar to <b>strcmp()</b>, except it only compares the first (at most) len characters of s1 and s2.</p>

<p><b>Returns</b></p>
<p>The <b>strncmp()</b> function returns an integer less than, equal to, or greater than zero if s1 (or the first len bytes thereof) is found, respectively, to be less than, to match, or be greater than s2.</p> <h3>char * strncpy (char * dest, const char * src, size_t len) [extern]</h3>
<p>Copy a string. The <b>strncpy()</b> function is similar to <b>strcpy()</b>, except that not more than len bytes of src are copied. Thus, if there is no null byte among the first len bytes of src, the result will not be null-terminated.</p>

<p>In the case where the length of src is less than that of len, the remainder of dest will be padded with nulls ('\0').</p>

<p><b>Returns</b></p>
<p>The <b>strncpy()</b> function returns a pointer to the destination string dest.</p> <h3>char * strndup (const char * s, size_t len) [extern]</h3>
<p>Duplicate a string. The <b>strndup()</b> function is similar to <b>strdup()</b>, but copies at most len bytes. If s is longer than len, only len bytes are copied, and a terminating null byte ('\0') is added.</p>

<p>Memory for the new string is obtained with malloc(), and can be freed with free().</p>

<p><b>Returns</b></p>
<p>The <b>strndup()</b> function returns the location of the newly malloc'ed memory, or NULL if the allocation failed.</p> <h3>size_t strnlen (const char * src, size_t len) [extern]</h3>
<p>Determine the length of a fixed-size string. The <b>strnlen()</b> function returns the number of characters in the string pointed to by src, not including the terminating '\0' character, but at most len. In doing this, <b>strnlen()</b> looks only at the first len characters at src and never beyond src + len.</p>

<p><b>Returns</b></p>
<p>The strnlen function returns strlen(src), if that is less than len, or len if there is no '\0' character among the first len characters pointed to by src.</p> <h3>char * strpbrk (const char * s, const char * accept) [extern]</h3>
<p>The <b>strpbrk()</b> function locates the first occurrence in the string s of any of the characters in the string accept.</p>

<p><b>Returns</b></p>
<p>The <b>strpbrk()</b> function returns a pointer to the character in s that matches one of the characters in accept, or NULL if no such character is found. The terminating zero is not considered as a part of string: if one or both args are empty, the result will be NULL.</p> <h3>char * strrchr (const char * src, int val) [extern]</h3>
<p>Locate character in string. The <b>strrchr()</b> function returns a pointer to the last occurrence of the character val in the string src.</p>

<p>Here &quot;character&quot; means &quot;byte&quot; -- these functions do not work with wide or multi-byte characters.</p>

<p><b>Returns</b></p>
<p>The <b>strrchr()</b> function returns a pointer to the matched character or NULL if the character is not found.</p> <h3>char * strrev (char * s) [extern]</h3>
<p>Reverse a string. The <b>strrev()</b> function reverses the order of the string.</p>

<p><b>Returns</b></p>
<p>The <b>strrev()</b> function returns a pointer to the beginning of the reversed string.</p> <h3>char * strstr (const char * s1, const char * s2) [extern]</h3>
<p>Locate a substring. The <b>strstr()</b> function finds the first occurrence of the substring s2 in the string s1. The terminating '\0' characters are not compared.</p>

<p><b>Returns</b></p>
<p>The <b>strstr()</b> function returns a pointer to the beginning of the substring, or NULL if the substring is not found. If s2 points to a string of zero length, the function returns s1.</p> <h3>char * strtok (char * s, const char * delim) [extern]</h3>
<p>Parses the string s into tokens. strtok parses the string s into tokens. The first call to strtok should have s as its first argument. Subsequent calls should have the first argument set to NULL. If a token ends with a delimiter, this delimiting character is overwritten with a '\0' and a pointer to the next character is saved for the next call to strtok. The delimiter string delim may be different for each call.</p>

<p><b>Returns</b></p>
<p>The <b>strtok()</b> function returns a pointer to the next token or NULL when no more tokens are found.</p>
<p><b>Note</b></p>
<p><b>strtok()</b> is NOT reentrant. For a reentrant version of this function see <b>strtok_r()</b><b>.</b></p> <h3>char * strtok_r (char * string, const char * delim, char ** last) [extern]</h3>
<p>Parses string into tokens. strtok_r parses string into tokens. The first call to strtok_r should have string as its first argument. Subsequent calls should have the first argument set to NULL. If a token ends with a delimiter, this delimiting character is overwritten with a '\0' and a pointer to the next character is saved for the next call to strtok_r. The delimiter string delim may be different for each call. last is a user allocated char* pointer. It must be the same while parsing the same string. strtok_r is a reentrant version of <b>strtok()</b>.</p>

<p><b>Returns</b></p>
<p>The <b>strtok_r()</b> function returns a pointer to the next token or NULL when no more tokens are found.</p> <h3>char * strupr (char * s) [extern]</h3>
<p>Convert a string to upper case. The <b>strupr()</b> function will convert a string to upper case. Only the lower case alphabetic characters [a .. z] are converted. Non-alphabetic characters will not be changed.</p>

<p><b>Returns</b></p>
<p>The <b>strupr()</b> function returns a pointer to the converted string. The pointer is the same as that passed in since the operation is perform in place.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
