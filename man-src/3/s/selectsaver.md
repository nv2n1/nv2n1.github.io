---
title: "SelectSaver(3)"
name: "selectsaver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selectsaver/"
description: "SelectSaver – save and restore selected file handle"
---

<p>SelectSaver – save and restore selected file handle</p> <h2>SYNOPSIS</h2>
<pre><code>    use SelectSaver;
    {
       my $saver = SelectSaver-&gt;new(FILEHANDLE);
       # FILEHANDLE is selected
    }
    # previous handle is selected
    {
       my $saver = SelectSaver-&gt;new;
       # new handle may be selected, or not
    }
    # previous handle is selected</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;SelectSaver&quot; object contains a reference to the file handle that was selected when it was created. If its &quot;new&quot; method gets an extra parameter, then that parameter is selected; otherwise, the selected file handle remains unchanged.</p>
<p>When a &quot;SelectSaver&quot; is destroyed, it re-selects the file handle that was selected when it was created.</p>
