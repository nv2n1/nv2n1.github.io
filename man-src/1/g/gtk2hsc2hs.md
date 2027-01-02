---
title: "gtk2hsC2hs(1)"
name: "gtk2hsc2hs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk2hsc2hs/"
description: "gtk2hsC2hs – C->Haskell Interface Generator"
---

<p>gtk2hsC2hs – C-&gt;Haskell Interface Generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtk2hsC2hs [OPTIONS]... [ header-file ] binding-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly describes the <b>gtk2hsC2hs</b> command. It's a modified version of the <b>c2hs</b>(1) command, which is a helper program necessary to build the Gtk2Hs suite of libraries.</p> <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below. For a complete description, see the other documentation.</p>
<p><b>gtk2hsC2hs</b> accepts the following options:</p>
<dl> 
<dt><b>-h, -?, --help</b></dt> 
<dd>brief help</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show version information</dd> 
<dt><b>-c</b><i> CPP,</i><b> --cpp=</b><i>CPP</i></dt> 
<dd>use executable <i>CPP</i> to invoke C preprocessor</dd> 
<dt><b>-C</b> CPPOPTS,<b> --cppopts=</b>CPPOPTS</dt> 
<dd>pass CPPOPTS to the C preprocessor</dd> 
<dt><b>-o</b><i> FILE,</i><b> --output=</b><i>FILE</i></dt> 
<dd>output result to <i>FILE</i> (should end in <i>.hs</i>)</dd> 
<dt><b>-t</b><i> PATH,</i><b> --output-dir=</b><i>PATH</i></dt> 
<dd>place generated files in PATH</dd> 
<dt><b>-p  PLATFORM, --platform=PLATFORM</b></dt> 
<dd>platform to use for cross compilation</dd> 
<dt><b>-k, --keep</b></dt> 
<dd>keep pre-processed C header</dd> 
<dt><b>-l  NAME, --lock=NAME</b></dt> 
<dd>wrap each foreign call with the function NAME</dd> 
<dt><b>-d</b> TYPE,<b> --dump=</b>TYPE</dt> 
<dd>dump internal information (for debugging), where TYPE is one of:</dd>
</dl> <dl> 
<dt>• <b>trace</b></dt> 
<dd>trace compiler phases</dd> 
<dt>• <b>genbind</b></dt> 
<dd>trace binding generation</dd> 
<dt>• <b>ctrav</b></dt> 
<dd>trace C declaration traversal</dd> 
<dt>• <b>chs</b></dt> 
<dd>dump the binding file (adds <i>.dump</i> to the name)</dd>
</dl> <p><i>header-file</i> is the header file belonging to the marshalled library. It must end with suffix <i>.h</i>.</p>
<p><i>binding-file</i> is the corresponding Haskell binding file, which must end with suffix <i>.chs</i>.</p>
<p><i>PLATFORM</i> The platform name can be one of: <i>x86_64-linux</i>. <i>i686-linux</i>. <i>m68k-palmos</i>. This allows for cross-compilation, assuming the rest of your toolchain supports that. The default is the current host platform.</p>
<p>The most useful of these options is probably <b>--cppopts</b> (or <b>-C</b>). If the C header file needs any special options (like -D or -I) to go through the C pre-processor, here is the place to pass them.</p>
 <h2>EXAMPLES</h2>
<p>When used directly, <b>gtk2hsC2hs</b> is usually called as:</p>
<p><b>gtk2hsC2hs</b> <i>lib.h Lib.chs</i></p>
<p>where <i>lib.h</i> is the header file and <i>Lib.chs</i> the Haskell binding module, which define the C- and Haskell-side interface, respectively. If no errors occur, the result is a pure Haskell module <i>Lib.hs</i>, which implements the Haskell API of the library.</p>
<p>A more advanced call may look like this:</p>
<p><b>gtk2hsC2hs</b> --cppopts=-I<i>/some/obscure/dir</i> --cppopts=-DEXTRA <i>lib.h Lib.chs</i></p>
<p>Often, <i>lib.h</i> will not be in the current directory, but in one of the header file directories. Apart from the current directory, C-&gt;Haskell looks in two places for the header: first, in the standard include directory of the used system, this is usually <i>/usr/include</i> and <i>/usr/local/include</i>; and second, it will look in every directory that is mentioned in a -I<i>DIR</i> option passed to the pre-processor via <b>--cppopts</b>.</p>
 <h2>CAVEATS</h2>
<p>If you have more than one option that you want to give to the pre-processor, use multiple <b>--cppopts=</b> flags.</p>
 <h2>BUGS</h2>
<p>Please report bugs and feature requests in the Gtk2Hs trac</p>
<p><i>http://hackage.haskell.org/trac/gtk2hs/</i></p>
<p>or to the Gtk2Hs mailing list <i>gtk2hs-devel@lists.sourceforge.net</i></p>
 <h2>COPYRIGHT</h2>
<p>C-&gt;Haskell Compiler, version 0.13.4 (gtk2hs branch) Copyright (c) [1999..2004] Manuel M T Chakravarty &lt;chak@cse.unsw.edu.au&gt;</p>
 <h2>AUTHOR</h2>
<p>This page was addapted from the <b>c2hs</b>(1) manpage, by Marco Túlio Gontijo e Silva &lt;marcot@debian.org&gt; for the Debian GNU/Linux system (but may be used by others), which was mainly assembled from the original documentation of c2hs.</p>
<p>The <b>c2hs</b>(1) was written by Michael Weber &lt;michael.weber@post.rwth-aachen.de&gt; for the Debian GNU/Linux system (but may be used by others).</p>
