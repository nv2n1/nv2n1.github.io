---

title: "kbxutil(1)"
name: "kbxutil"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kbxutil/"
description: "kbxutil – List, export, import Keybox data"
---

<p>kbxutil – List, export, import Keybox data</p>
 <h2>SYNOPSIS</h2>
<pre><code>kbxutil [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>List, export, import Keybox data</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>--stats</b></dt> 
<dd>show key statistics</dd> 
<dt><b>--import-openpgp</b></dt> 
<dd>import OpenPGP keyblocks</dd> 
<dt><b>--find-dups</b></dt> 
<dd>find duplicates</dd> 
<dt><b>--cut</b></dt> 
<dd>export records  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from</b><i> N</i></dt> 
<dd>first record to export</dd> 
<dt><b>--to</b><i> N</i></dt> 
<dd>last record to export</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>be somewhat more quiet</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>do not make any changes</dd> 
<dt><b>--debug</b></dt> 
<dd>set debugging flags</dd> 
<dt><b>--debug-all</b></dt> 
<dd>enable full debugging  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to &lt;https://dev.gnupg.org&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>This manpage was written by <b>Daniel Kahn Gillmor</b> for the Debian distribution (but may be used by others).</p>
