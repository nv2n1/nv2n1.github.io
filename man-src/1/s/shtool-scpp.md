---

title: "shtool-scpp(1)"
name: "shtool-scpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-scpp/"
description: "shtool-scpp – GNU shtool C source file pre-processor"
---

<p>shtool-scpp – GNU shtool C source file pre-processor</p> <h2>SYNOPSIS</h2>
<pre><code>shtool scpp [-v|--verbose] [-p|--preserve] [-f|--filter filter] [-o|--output ofile] [-t|--template tfile] [-M|--mark mark] [-D|--define dname] [-C|--class cname] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command is an additional ANSI C source file pre-processor for sharing <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) code segments, internal variables and internal functions. The intention for this comes from writing libraries in ANSI C. Here a common shared internal header file is usually used for sharing information between the library source files.</p>
<p>The operation is to parse special constructs in <i>file</i>s, generate a few things out of these constructs and insert them at position <i>mark</i> in <i>tfile</i> by writing the output to <i>ofile</i>. Additionally the <i>file</i>s are never touched or modified. Instead the constructs are removed later by the <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) phase of the build process. The only prerequisite is that every <i>file</i> has a ``&quot;#include &quot;&quot;<i>ofile</i>&quot;&quot;&quot;'' at the top.</p>
<p>This command provides the following features: First it avoids namespace pollution and reduces prototyping efforts for internal symbols by recognizing functions and variables which are defined with the storage class identifier ``<i>cname</i>''. For instance if <i>cname</i> is ``intern'', a function ``&quot;intern void *foobar(int quux)&quot;'' in one of the <i>file</i>s is translated into both a ``&quot;#define foobar __foobar&quot;'' and a ``&quot;extern void *foobar(int quux);&quot;'' in <i>ofile</i>. Additionally a global ``&quot;#define&quot; <i>cname</i> &quot;/**/&quot;'' is also created in <i>ofile</i> to let the compiler silently ignore this additional storage class identifier.</p>
<p>Second, the library source files usually want to share &quot;typedef&quot;s, &quot;#define&quot;s, etc. over the source file boundaries. To achieve this one can either place this stuff manually into <i>tfile</i> or use the second feature of <b>scpp</b>: All code in <i>file</i>s encapsulated with ``&quot;#if &quot;<i>dname</i> ... &quot;#endif&quot;'' is automatically copied to <i>ofile</i>. Additionally a global ``&quot;#define&quot; <i>dname</i> 0'' is also created in <i>ofile</i> to let the compiler silently skip this parts (because it was already found in the header).</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-p</b>, <b>--preserve</b></dt> 
<dd>Preserves <i>ofile</i> independent of the generated ``#line'' lines. This is useful for Makefiles if the real contents of <i>ofile</i> will not change, just line numbers. Default is to overwrite.</dd> 
<dt><b>-f</b>, <b>--filter</b> <i>filter</i></dt> 
<dd>Apply one or more pre-processing <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) <i>filter</i> commands (usually of type ``&quot;s/.../.../&quot;'') to each input file before their input is parsed. This option can occur multiple times.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>ofile</i></dt> 
<dd>Output file name. Default is &quot;lib.h&quot;.</dd> 
<dt><b>-t</b>, <b>--template</b> <i>tfile</i></dt> 
<dd>Template file name. Default is &quot;lib.h.in&quot;.</dd> 
<dt><b>-M</b>, <b>--mark</b> <i>mark</i></dt> 
<dd>Mark to be replaced by generated constructs. Default is &quot;%%MARK%%&quot;.</dd> 
<dt><b>-D</b>, <b>--define</b> <i>dname</i></dt> 
<dd>FIXME. Default is &quot;cpp&quot;.</dd> 
<dt><b>-C</b>, <b>--class</b> <i>cname</i></dt> 
<dd>FIXME. Default is &quot;intern&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile
 SRCS=foo_bar.c foo_quux.c
 foo_p.h: foo_p.h.in
      shtool scpp -o foo_p.h -t foo_p.h.in \
                  -M %%MARK%% -D cpp -C intern $(SRCS)
 /* foo_p.h.in */
 #ifndef FOO_P_H
 #define FOO_P_H
 %%MARK%%
 #endif /* FOO_P_H */
 /* foo_bar.c */
 #include &quot;foo_p.h&quot;
 #if cpp
 #define OURS_INIT 4711
 #endif
 intern int ours;
 static int myone = 0815;
 intern int bar(void)
 {
     ours += myone;
 }
 /* foo_quux.c */
 #include &quot;foo_p.h&quot;
 int main(int argc, char *argv[])
 {
     int i;
     ours = OURS_INIT
     for (i = 0; i &lt; 10; i++) {
         bar();
         printf(&quot;ours now %d\n&quot;, ours);
     }
     return 0;
 }
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>scpp</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1999 for <b>GNU shtool</b>. Its was prompted by the need to have a pre-processing facility in the <b>GNU pth</b> project.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1).</p>
