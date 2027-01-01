---
title: "string.h(3)"
name: "string-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-h/"
description: "string.h"
---

<p>string.h</p> <h2>SYNOPSIS</h2>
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
size_t strspn (const char *__s, const char *__accept)
char * strstr (const char *, const char *)
char * strtok (char *, const char *)
char * strtok_r (char *, const char *, char **)
char * strupr (char *)</code></pre><h2>Function Documentation</h2> <h3>size_t strspn (const char * s, const char * accept) [extern]</h3>
<p>The <b>strspn()</b> function calculates the length of the initial segment of s which consists entirely of characters in accept.</p>

<p><b>Returns</b></p>
<p>The <b>strspn()</b> function returns the number of characters in the initial segment of s which consist only of characters from accept. The terminating zero is not considered as a part of string.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
