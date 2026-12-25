---

title: "errno(1)"
name: "errno"
section: "1"
letter: "e"
url: "/docs/linux/man/1-errno/"
description: "errno – look up errno names and descriptions"
---

<p>errno – look up errno names and descriptions</p> <h2>SYNOPSIS</h2>
<p>errno {name-or-code}</p><p>errno [-ls] [--list]</p><p>errno [-s] [--search] {word}</p><p>errno [-S] [--search-all-locales] {word}</p><h2>DESCRIPTION</h2>
<p><b>errno</b> looks up errno macro names, errno codes, and the corresponding descriptions. For example, if given ENOENT on a Linux system, it prints out the code 2 and the description &quot;No such file or directory&quot;. If given the code 2, it prints ENOENT and the same description.</p> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--list</b></p>
<p>List all errno values.</p>
<p><b>-s</b>, <b>--search</b></p>
<p>Search for errors whose description contains all the given words (case-insensitive).</p>
<p><b>-S</b>, <b>--search-all-locales</b></p>
<p>Like <b>--search</b>, but searches all installed locales.</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)</p>
