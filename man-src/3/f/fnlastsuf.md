---
title: "fnlastsuf(3)"
name: "fnlastsuf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fnlastsuf/"
description: "fnbase, fndelbeg, fndelend, fndelsuf, fndir, fnhome, fnjoin, fnlastsuf, fnsetsuf – filename manipulation"
---

<p>fnbase, fndelbeg, fndelend, fndelsuf, fndir, fnhome, fnjoin, fnlastsuf, fnsetsuf – filename manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *fnbase(const char *fname);
void fndelbeg(char *fname);
void fndelend(char *fname);
int fndelsuf(char *fname, const char *suffix);
void fndir(char *dir, const char *fname);
int fnhome(char *homedir, const char *username);
void fnjoin(char *res, const char *f1, const char *f2);
char *fnlastsuf(const char *fname);
size_t fnsetsuf(char *fname, const char *suf, size_t max);</code></pre><h2>DESCRIPTION</h2>
<p>These routines manipulate POSIX-style filenames. This manual page is still under construction.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
