---
title: "lumper(1)"
name: "lumper"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lumper/"
description: "lumper – lump a bunch of mac font resources into the same file"
---

<p>lumper – lump a bunch of mac font resources into the same file</p> <h2>SYNOPSIS</h2>
<pre><code>lumper font1.dfont font2.dfont ...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>lumper</b> adds to the file font1.dfont all the mac font resources ('sfnt', 'FOND', 'NFNT') found in the subsequent files. If there are any resource id conflicts it will generate a new resource id (and fix up any references to that id in the 'FOND' resources).</p>
<p>The first file should be a mac .dfont file, subsequent files may be macbinary files (.bin), binhex files (.hqx), bare Macintosh resource forks, or data fork resource files (.dfont, as used by MacOS X).</p>
<p>The mac 'FOND' resource is somewhat limited in the styles permitted in a mac font family. Now-a-days a mac font family seems to come in a sin- gle file with those fonts that fit into a traditional mac family in one FOND and several other FONDs to accomidate the other styles. Thus if you have the styles: <br/> <br/> <br/> Regular, Bold, Italic, BoldItalic, Condensed, Oblique, Light, LightItalic <br/> <br/> for a font &quot;Foo&quot;, you might find a file called Foo.dfont containing the following FONDs: <br/> <br/> Foo <br/> Regular <br/> Bold <br/> Italic <br/> BoldItalic <br/> Condensed <br/> FooOblique <br/> Oblique <br/> FooLight <br/> Light <br/> LightItalic <br/>
</p> <h2>AUTHOR</h2>
<p>George Williams (gww@silcom.com).</p>
