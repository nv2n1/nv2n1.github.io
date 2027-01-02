---
title: "dictdconfig(8)"
name: "dictdconfig"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dictdconfig/"
description: "dicodconfig – write dicod database configuration section"
---

<p>dicodconfig – write dicod database configuration section</p> <h2>SYNOPSIS</h2>
<pre><code>dicodconfig [-hlovw] [--help] [--list] [--order] [--version] [--write]</code></pre><h2>DESCRIPTION</h2>
<p><b>dicodconfig</b> generates a complete <b>dicod</b> database configuration section for available dictionary databases found in <i>/usr/share/dictd/</i> (or possibly elsewhere if an optional order override file is present). If a dictionary database contains a &lt;basename&gt;.suffix and/or a &lt;basename&gt;.word file, appropriate index_suffix and index_word entries are created.</p>
<p>Its output file <i>/var/lib/dicod/dictorg-db.list</i> may then be included from the <b>dicod</b> configuration file <i>/etc/dicod.conf</i> with an ``#include /var/lib/dicod/dictorg-db.list'' line. See <b>info</b>dico for an explanation of <b>dicod</b> configuration.</p>
<p>In Debian, <b>dicodconfig</b> is automatically invoked upon installation or removal of dictionary database packages, so most users will never need to invoke it by hand.</p> <h3>DATABASE ORDER</h3>
<p>The default order in which database entries are written is hard coded into <b>dicodconfig</b>, but it may be overridden via the optional order override file <i>/etc/dicod/dicod.order</i>. This may be desired because <b>dicod</b> returns definitions from dictionary databases in the order in which they are listed in its configuration file. The order override file may also be used to include local dictionary databases which may not necessarily reside in <i>/usr/share/dictd/</i>.</p>
<p><i>/etc/dicod/dicod.order</i>, if present, should be a whitespace separated list of basenames and directories. It may also include comments starting with # and extending to the end of the line.</p>
<p>Dictionary database entries will be generated only for those databases found via basename and directory entries in the default order (or the order override file, if present), and they will be generated in the order in which these entries appear. No more than one dictionary database entry of any given name will be generated.</p>
<p>Entries without a leading / are relative to <i>/usr/share/dictd/</i>.</p>
<p>Entries without a trailing / are basenames. A dictionary database entry is generated if <i>&lt;basename&gt;.index</i> and <i>&lt;basename&gt;.dict.dz</i> or <i>&lt;basename&gt;.dict</i> are present.</p>
<p>Entries with a trailing / are directories. A dictionary database entry is generated for each &lt;name&gt; where <i>&lt;directory&gt;/&lt;name&gt;.index</i> and <i>&lt;directory&gt;/&lt;name&gt;.dict.dz</i> or <i>&lt;directory&gt;/&lt;name&gt;.dict</i> are present.</p>
<p>The default order includes the directories <i>/usr/share/dictd/</i> , <i>/usr/share/dico/</i> as its final entry so that if a previously unknown dictionary database (one not explicitly mentioned in the default order) is installed, its dictionary database entry will still be generated. An order override file should also use this technique, both for <i>/usr/share/dictd/</i> , <i>/usr/share/dico/</i> and for any other directory where local dictionary database might be installed.</p>
<p>The -o option may be used to make <b>dicodconfig</b> display the default order information along with the order override information if <i>/etc/dicod/dicod.order</i> is present.</p> <h3>DUMMY ENTRY</h3>
<p>If no dictionary databases are found (via basename or directory entries in the default order or the order override file), a dummy dictionary database entry will be generated with <i>/dev/null</i> for both data and index. This allows dicod to start without error.</p> <h3>DATABASE ALIASES</h3>
<p>If an executable script named <i>/etc/dicod/dicodconfig.alias</i> exists, dicodconfig will filter database names through it. The script can be bash, sed, perl, or whatever. Although <i>dico -D</i> will display database names of any length, names longer than 16 characters are displayed in a ragged format. Appropriate entries in this alias file can be used to cause <i>dico -D</i> to display the database names in a reasonable format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-w, --write</i></dt> 
<dd>Write database section to <i>/var/lib/dicod/dictorg-db.list</i>.</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List database section to standard out.</dd> 
<dt><i>-o, --order</i></dt> 
<dd>Display database order information.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display a usage message and exit.</dd> 
<dt><i>-v, --version</i></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/dicod/dictorg-db.list</i></dt> 
<dd>Output of <b>dicodconfig</b>.</dd> 
<dt><i>/etc/dicod.conf</i></dt> 
<dd><b>dicod</b> configuration file which &quot;includes&quot; <i>/var/lib/dicod/dictorg-db.list</i>.</dd> 
<dt><i>/etc/dicod/dicod.order</i></dt> 
<dd>Optional <b>dicodconfig</b> order override file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dicod(8)</p> <h2>BUGS</h2>
<p>Older dictionary database packages did not automatically invoke <b>dicodconfig</b> upon installation and removal, so you may need to do so manually (after which, you should restart dicod).</p> <h2>AUTHOR</h2>
<p>أحمد المحمودي (Ahmed El-Mahmoudy) Based on dictdconfig(8) By Kirk Hilliard &lt;kirk@debian.org&gt;.</p>
