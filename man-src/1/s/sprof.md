---

title: "sprof(1)"
name: "sprof"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sprof/"
description: "sprof – read and display shared object profiling data"
---

<p>sprof – read and display shared object profiling data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sprof</code></td> <td>[<i>option</i> ...] <i>shared-object-path</i> [<i>profile-data-path</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>sprof</b> command displays a profiling summary for the shared object (shared library) specified as its first command-line argument. The profiling summary is created using previously generated profiling data in the (optional) second command-line argument. If the profiling data pathname is omitted, then <b>sprof</b> will attempt to deduce it using the soname of the shared object, looking for a file with the name <i>&lt;soname&gt;.profile</i> in the current directory.</p> <h2>OPTIONS</h2>
<p>The following command-line options specify the profile output to be produced:</p>
<dl> 
<dt><b>--call-pairs</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Print a list of pairs of call paths for the interfaces exported by the shared object, along with the number of times each path is used.</dd> 
<dt><b>--flat-profile</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>Generate a flat profile of all of the functions in the monitored object, with counts and ticks.</dd> 
<dt><b>--graph</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Generate a call graph.</dd>
</dl>
<p>If none of the above options is specified, then the default behavior is to display a flat profile and a call graph.</p>
<p>The following additional command-line options are available:</p>
<dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Display a summary of command-line options and arguments and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Display the program version and exit.</dd>
</dl> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The following example demonstrates the use of <b>sprof</b>. The example consists of a main program that calls two functions in a shared object. First, the code of the main program:</p>

<pre>$<b> cat prog.c</b>;
#include &lt;stdlib.h&gt;
void x1(void);
void x2(void);
int
main(int argc, char *argv[])
{
    x1();
    x2();
    exit(EXIT_SUCCESS);
}
</pre><p>The functions <i>x1</i>() and <i>x2</i>() are defined in the following source file that is used to construct the shared object:</p>

<pre>$<b> cat libdemo.c</b>;
#include &lt;unistd.h&gt;
void
consumeCpu1(int lim)
{
    for (unsigned int j = 0; j &lt; lim; j++)
	getppid();
}
void
x1(void) {
    for (unsigned int j = 0; j &lt; 100; j++)
	consumeCpu1(200000);
}
void
consumeCpu2(int lim)
{
    for (unsigned int j = 0; j &lt; lim; j++)
	getppid();
}
void
x2(void)
{
    for (unsigned int j = 0; j &lt; 1000; j++)
	consumeCpu2(10000);
}
</pre><p>Now we construct the shared object with the real name <i>libdemo.so.1.0.1</i>, and the soname <i>libdemo.so.1</i>:</p>

<pre>$<b> cc -g -fPIC -shared -Wl,-soname,libdemo.so.1 \</b>
<b>        -o libdemo.so.1.0.1 libdemo.c</b>;
</pre><p>Then we construct symbolic links for the library soname and the library linker name:</p>

<pre>$<b> ln -sf libdemo.so.1.0.1 libdemo.so.1</b>;
$<b> ln -sf libdemo.so.1 libdemo.so</b>;
</pre><p>Next, we compile the main program, linking it against the shared object, and then list the dynamic dependencies of the program:</p>

<pre>$<b> cc -g -o prog prog.c -L. -ldemo</b>;
$<b> ldd prog</b>;
	linux-vdso.so.1 =&gt;  (0x00007fff86d66000)
	libdemo.so.1 =&gt; not found
	libc.so.6 =&gt; /lib64/libc.so.6 (0x00007fd4dc138000)
	/lib64/ld-linux-x86-64.so.2 (0x00007fd4dc51f000)
</pre><p>In order to get profiling information for the shared object, we define the environment variable <b>LD_PROFILE</b> with the soname of the library:</p>

<pre>$<b> export LD_PROFILE=libdemo.so.1</b>;
</pre><p>We then define the environment variable <b>LD_PROFILE_OUTPUT</b> with the pathname of the directory where profile output should be written, and create that directory if it does not exist already:</p>

<pre>$<b> export LD_PROFILE_OUTPUT=$(pwd)/prof_data</b>;
$<b> mkdir -p $LD_PROFILE_OUTPUT</b>;
</pre><p><b>LD_PROFILE</b> causes profiling output to be <i>appended</i> to the output file if it already exists, so we ensure that there is no preexisting profiling data:</p>

<pre>$<b> rm -f $LD_PROFILE_OUTPUT/$LD_PROFILE.profile</b>;
</pre><p>We then run the program to produce the profiling output, which is written to a file in the directory specified in <b>LD_PROFILE_OUTPUT</b>:</p>

<pre>$<b> LD_LIBRARY_PATH=. ./prog</b>;
$<b> ls prof_data</b>;
libdemo.so.1.profile
</pre><p>We then use the <b>sprof -p</b> option to generate a flat profile with counts and ticks:</p>

<pre>$<b> sprof -p libdemo.so.1 $LD_PROFILE_OUTPUT/libdemo.so.1.profile</b>;
Flat profile:
Each sample counts as 0.01 seconds.
  %   cumulative   self              self     total
 time   seconds   seconds    calls  us/call  us/call  name
 60.00      0.06     0.06      100   600.00           consumeCpu1
 40.00      0.10     0.04     1000    40.00           consumeCpu2
  0.00      0.10     0.00        1     0.00           x1
  0.00      0.10     0.00        1     0.00           x2
</pre><p>The <b>sprof -q</b> option generates a call graph:</p>

<pre>$<b> sprof -q libdemo.so.1 $LD_PROFILE_OUTPUT/libdemo.so.1.profile</b>;
index % time    self  children    called     name
                0.00    0.00      100/100         x1 [1]
[0]    100.0    0.00    0.00      100         consumeCpu1 [0]
-----------------------------------------------
                0.00    0.00        1/1           &lt;UNKNOWN&gt;
[1]      0.0    0.00    0.00        1         x1 [1]
                0.00    0.00      100/100         consumeCpu1 [0]
-----------------------------------------------
                0.00    0.00     1000/1000        x2 [3]
[2]      0.0    0.00    0.00     1000         consumeCpu2 [2]
-----------------------------------------------
                0.00    0.00        1/1           &lt;UNKNOWN&gt;
[3]      0.0    0.00    0.00        1         x2 [3]
                0.00    0.00     1000/1000        consumeCpu2 [2]
-----------------------------------------------
</pre><p>Above and below, the &quot;&lt;UNKNOWN&gt;&quot; strings represent identifiers that are outside of the profiled object (in this example, these are instances of <i>main()</i>).</p>
<p>The <b>sprof -c</b> option generates a list of call pairs and the number of their occurrences:</p>

<pre>$<b> sprof -c libdemo.so.1 $LD_PROFILE_OUTPUT/libdemo.so.1.profile</b>;
&lt;UNKNOWN&gt;                  x1                                 1
x1                         consumeCpu1                      100
&lt;UNKNOWN&gt;                  x2                                 1
x2                         consumeCpu2                     1000
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprof/">gprof</a></b>(1), <b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1), <b>ld.so</b>(8)</p>
