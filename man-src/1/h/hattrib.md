---
title: "hattrib(1)"
name: "hattrib"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hattrib/"
description: "hattrib – change HFS file or directory attributes"
---

<p>hattrib – change HFS file or directory attributes</p> <h2>SYNOPSIS</h2>
<p>hattrib [-t TYPE] [-c CREA] [-|+i] [-|+l] hfs-path [...]</p><p>hattrib -b hfs-path</p><h2>DESCRIPTION</h2>
<p><b>hattrib</b> permits the alteration of HFS file attributes. In the first form, the MacOS-defined <i>type</i> and <i>creator</i> attributes can be set using the -t and -c flags, respectively. A file's <i>invisible</i> flag can be set or cleared with +i and -i, respectively. Finally, a file's <i>locked</i> flag can be set or cleared with +l and -l.</p>
<p>All files mentioned on the command line will receive the specified attributes, regardless of the file's current attributes. Any attribute not mentioned in the command line is left unchanged.</p>
<p>In the second form, a single HFS pathname refering to a folder is given with the -b option, causing it to become &quot;blessed&quot; as the MacOS System Folder. For this to be useful, the folder should contain valid Macintosh System and Finder files.</p>
<p>Note that the <i>locked</i> and &quot;blessed&quot; attributes have little consequence to hfsutils.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hls(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
