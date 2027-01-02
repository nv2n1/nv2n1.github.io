---
title: "llt(1)"
name: "llt"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llt/"
description: "llt – list create, access and modification times of files"
---

<p>llt – list create, access and modification times of files</p> <h2>SYNOPSIS</h2>
<pre><code>        llt [-r] [-i] [-a|-m|-c] [files] [dirs]
or
        llt -e time</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd> <pre>    show this help
    </pre> </dd> 
<dt><b>--reverse</b>, <b>-r</b></dt> 
<dd> <pre>    sort in reverse order
    </pre> </dd> 
<dt><b>--insensitive</b>, <b>-i</b></dt> 
<dd> <pre>    case insensitively (not with -a, -m or -c)
    </pre> </dd> 
<dt><b>--access</b>, <b>-a</b></dt> 
<dd> <pre>    sort according to access time
    </pre> </dd> 
<dt><b>--modification</b>, <b>-m</b></dt> 
<dd> <pre>    sort according to modification time
    </pre> </dd> 
<dt><b>--creation</b>, <b>-c</b></dt> 
<dd> <pre>    sort according to creation time
    </pre> </dd> 
<dt><b>--unixTime</b>, <b>-u</b></dt> 
<dd> <pre>    show unix time (unsigned integer)
    </pre> </dd> 
<dt><b>-V</b></dt> 
<dd> <pre>    print version(s)
    </pre> </dd> 
<dt><b>--epoch</b>, <b>-e</b></dt> 
<dd> <pre>    parameter is the time since epoch
    llt print the date in a readable format
    this option can be repeated multiple times
    llt will stop executing if no other options or params are chosen
    </pre> </dd>
</dl>
<p>Sorting without [-a|-m|-c] is sorting according to file names.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version.</p>
