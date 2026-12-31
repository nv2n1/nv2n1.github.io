---

title: "shtool-slo(1)"
name: "shtool-slo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-slo/"
description: "shtool-slo – GNU shtool separate linker options by library class"
---

<p>shtool-slo – GNU shtool separate linker options by library class</p> <h2>SYNOPSIS</h2>
<pre><code>shtool slo [-p|--prefix str] -- -Ldir -llib [-Ldir -llib ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command separates the linker options ``<b>-L</b>'' and ``<b>-l</b>'' by library class. It's argument line can actually be an arbitrary command line where those options are contained. <b>slo</b> parses these two options only and ignores the remaining contents. The result is a trivial shell script on &quot;stdout&quot; which defines six variables containing the ``<b>-L</b>'' and ``<b>-l</b>'' options sorted by class:</p>
<p>``&quot;SLO_DIRS_OBJ&quot;'' and ``&quot;SLO_LIBS_OBJ&quot;'' contains the ``<b>-L</b>'' and ``<b>-l</b>'' options of static libraries, ``&quot;SLO_DIRS_PIC&quot;'' and ``&quot;SLO_LIBS_PIC&quot;'' contains the ``<b>-L</b>'' and ``<b>-l</b>'' options of static libraries containing PIC (&quot;Position Independent Code&quot;) and ``&quot;SLO_DIRS_DSO&quot;'' and ``&quot;SLO_LIBS_DSO&quot;'' contains the ``<b>-L</b>'' and ``<b>-l</b>'' options of shared libraries. The <b>-p</b> option can be used to change the default variable prefix from &quot;&quot;SLO_&quot;&quot; to <i>str</i>.</p>
<p>The intent of this separation is to provide a way between static and shared libraries which is important if one wants to link custom DSOs against libraries, because not all platforms all one to link these DSOs against shared libraries. So one first has to separate out the shared libraries and link the DSO only against the static libraries. One can use this command also to just sort the options.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-p</b>, <b>--prefix</b> <i>str</i></dt> 
<dd> <pre>    FIXME
    </pre> </dd> 
<dt><b>-L</b><i>dir</i></dt> 
<dd>Directory where libraries are searched in.</dd> 
<dt><b>-l</b><i>lib</i></dt> 
<dd>Library to search for.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   configure.in
 LINK_STD=&quot;$LDFLAGS $LIBS&quot;
 eval `shtool slo $LINK_STD`
 LINK_DSO=&quot;$SLO_DIRS_OBJ $SLO_LIBS_OBJ $SLO_DIRS_PIC $SLO_LIBS_PIC&quot;
   :
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>slo</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <b>Apache</b>. It was later taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1).</p>
