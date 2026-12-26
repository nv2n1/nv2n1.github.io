---

title: "perlriscos(1)"
name: "perlriscos"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlriscos/"
description: "perlriscos – Perl version 5 for RISC OS"
---

<p>perlriscos – Perl version 5 for RISC OS</p> <h2>DESCRIPTION</h2>
<p>This document gives instructions for building Perl for RISC OS. It is complicated by the need to cross-compile. There is a binary version of perl available from &lt;https://www.cp15.org/perl/&gt; which you may wish to use instead of trying to compile it yourself.</p> <h2>BUILD</h2>
<p>You need an installed and working GCCSDK &lt;https://www.riscos.info/downloads/gccsdk/latest/&gt; cross-compiler and REXEN &lt;https://www.cp15.org/programming/&gt;.</p>
<p>First, copy the source and build a native copy of perl for your host system. Then, in the source to be cross-compiled:</p>
<dl> 
<dt>1.</dt> 
<dd> <pre>    $ ./Configure
    </pre> </dd> 
<dt>2.</dt> 
<dd>Select the RISC OS hint file (<i>hints/riscos.sh</i>). The default answers for the rest of the questions are usually sufficient. <p>Note that, if you wish to run &quot;Configure&quot; non-interactively (see the <i>INSTALL</i> document for details), to have it select the correct hint file, you'll need to provide the argument &quot;-Dhintfile=riscos&quot; on the &quot;Configure&quot; command-line.</p> </dd> 
<dt>3.</dt> 
<dd> <pre>    $ make miniperl
    </pre> </dd> 
<dt>4.</dt> 
<dd>This should build &quot;miniperl&quot; and then fail when it tries to run it.</dd> 
<dt>5.</dt> 
<dd>Copy the <i>miniperl</i> executable from the native build done earlier to replace the cross-compiled <i>miniperl</i>.</dd> 
<dt>6.</dt> 
<dd> <pre>    $ make
    </pre> </dd> 
<dt>7.</dt> 
<dd>This will use &quot;miniperl&quot; to complete the rest of the build.</dd>
</dl> <h2>AUTHOR</h2>
<p>Alex Waugh &lt;alex@alexwaugh.com&gt;</p>
