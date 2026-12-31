---

title: "shtool-arx(1)"
name: "shtool-arx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-arx/"
description: "shtool-arx – GNU shtool ar(1) extensional command"
---

<p>shtool-arx – GNU shtool <a href="/docs/linux/man/1-ar/">ar</a>(1) extensional command</p> <h2>SYNOPSIS</h2>
<pre><code>shtool arx [-t|--trace] [-C|--command cmd] op archive file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>shtool arx</b> is a wrapper around the archiving tool <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1). It provides the ability to create archives out of existing archives, i.e., if one of <i>file</i> matches &quot;&quot;*.a&quot;&quot;, the archive member files of <i>file</i> are used instead of <i>file</i> itself.</p>
<p>The trick of this command is the automatic handling of archive members which is especially interesting if one wants to construct a (usually top-level) library archive out of pre-built sub-library archives (usually staying inside subdirs) in a large source tree. For <b>GNU</b> <b>libtool</b> based projects, a similar functionality is provided by <b>GNU</b> <b>libtool</b> internally, too.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Shows the actually involved shell commands.</dd> 
<dt><b>-C</b>, <b>--command</b> <i>cmd</i></dt> 
<dd>Set the used <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1) command to <i>cmd</i> instead of just &quot;ar&quot; (searched in $PATH).</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile
 AR=ar
 RANLIB=ranlib
   :
 OBJS=foo.o bar.o
 LIBS=baz/libbaz.a quux/libquux.a
   :
 libfoo.a: $(OBJS) $(LIBS)
     shtool arx -C $(AR) rc libfoo.a $(OBJS) $(LIBS)
     $(RANLIB) libfoo.a
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>arx</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for <b>GNU shtool</b>. It was prompted by need to build libraries out of sub-libraries inside the <b>OSSP</b> project.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1).</p>
