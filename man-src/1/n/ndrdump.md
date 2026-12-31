---

title: "ndrdump(1)"
name: "ndrdump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndrdump/"
description: "ndrdump – DCE/RPC Packet Parser and Dumper"
---

<p>ndrdump – DCE/RPC Packet Parser and Dumper</p> <h2>SYNOPSIS</h2>
<p>ndrdump [-c context] {pipe} {format} {in|out|struct} {filename}</p><p>ndrdump [pipe]</p><p>ndrdump</p><h2>DESCRIPTION</h2>
<p>ndrdump tries to parse the specified <i>filename</i> using Samba's parser for the specified pipe and format. The third argument should be either <i>in</i>, <i>out</i> or <i>struct</i>depending on whether the data should be parsed as a request, reply or a public structure.</p>
<p>Running ndrdump without arguments will list the pipes for which parsers are available.</p>
<p>Running ndrdump with one argument will list the functions and public structures that Samba can parse for the specified pipe.</p>
<p>The primary function of ndrdump is debugging Samba's internal DCE/RPC parsing functions. The file being parsed is usually one exported by wiresharks “Export selected packet bytes” function.</p>
<p>The context argument can be used to load context data from the request packet when parsing reply packets (such as array lengths).</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>wireshark, pidl</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>ndrdump was written by Andrew Tridgell.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Samba</dd>
</dl>
<p>http://www.samba.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>Samba Team</dd>
</dl>
<p>http://www.samba.org/samba/team/</p>
