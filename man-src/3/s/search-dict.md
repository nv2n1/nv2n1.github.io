---
title: "Search::Dict(3)"
name: "search-dict"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-dict/"
description: "Search::Dict – look - search for key in dictionary file"
---

<p>Search::Dict – look - search for key in dictionary file</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::Dict;
    look *FILEHANDLE, $key, $dict, $fold;
    use Search::Dict;
    look *FILEHANDLE, $key, $params;</code></pre><h2>DESCRIPTION</h2>
<p>Sets file position in FILEHANDLE to be first line greater than or equal (stringwise) to <i>$key</i><i></i>. Returns the new file position, or -1 if an error occurs.</p>
<p>The flags specify dictionary order and case folding:</p>
<p>If <i>$dict</i><i></i> is true, search by dictionary order (ignore anything but word characters and whitespace). The default is honour all characters.</p>
<p>If <i>$fold</i><i></i> is true, ignore case. The default is to honour case.</p>
<p>If there are only three arguments and the third argument is a hash reference, the keys of that hash can have values &quot;dict&quot;, &quot;fold&quot;, and &quot;comp&quot; or &quot;xfrm&quot; (see below), and their corresponding values will be used as the parameters.</p>
<p>If a comparison subroutine (comp) is defined, it must return less than zero, zero, or greater than zero, if the first comparand is less than, equal, or greater than the second comparand.</p>
<p>If a transformation subroutine (xfrm) is defined, its value is used to transform the lines read from the filehandle before their comparison.</p>
