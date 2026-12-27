---
title: "File::Compare(3)"
name: "file-compare"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-compare/"
description: "File::Compare – Compare files or filehandles"
---

<p>File::Compare – Compare files or filehandles</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Compare;
        if (compare("file1", "file2") == 0) {
            print "They're equal\n";
        }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;File::Compare::compare&quot; function compares the contents of two sources, each of which can be a file or a file handle. It is exported from &quot;File::Compare&quot; by default.</p>
<p>&quot;File::Compare::cmp&quot; is a synonym for &quot;File::Compare::compare&quot;. It is exported from &quot;File::Compare&quot; only by request.</p>
<p>&quot;File::Compare::compare_text&quot; does a line by line comparison of the two files. It stops as soon as a difference is detected. compare_text() accepts an optional third argument: This must be a CODE reference to a line comparison function, which returns 0 when both lines are considered equal. For example:</p>

<pre>    compare_text($file1, $file2)
</pre>
<p>is basically equivalent to</p>

<pre>    compare_text($file1, $file2, sub {$_[0] ne $_[1]} )
</pre> <h2>RETURN</h2>
<p>&quot;File::Compare::compare&quot; and its sibling functions return 0 if the files are equal, 1 if the files are unequal, or -1 if an error was encountered.</p> <h2>AUTHOR</h2>
<p>&quot;File::Compare&quot; was written by Nick Ing-Simmons. Its original documentation was written by Chip Salzenberg.</p>
