---

title: "arc4random_uniform(3)"
name: "arc4random_uniform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-arc4random_uniform/"
description: "arc4random, arc4random_uniform, arc4random_buf – cryptographically-secure pseudorandom number generator"
---

<p>arc4random, arc4random_uniform, arc4random_buf – cryptographically-secure pseudorandom number generator</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
uint32_t arc4random(void);
uint32_t arc4random_uniform(uint32_t upper_bound);
void arc4random_buf(size_t n;
                    void buf[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>These functions give cryptographically-secure pseudorandom numbers.</p>
<p><b>arc4random</b>() returns a uniformly-distributed value.</p>
<p><b>arc4random_uniform</b>() returns a uniformly-distributed value less than <i>upper_bound</i> (see BUGS).</p>
<p><b>arc4random_buf</b>() fills the memory pointed to by <i>buf</i>, with <i>n</i> bytes of pseudorandom data.</p>
<p>The <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3) and <b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3) families of functions should only be used where the quality of the pseudorandom numbers is not a concern <i>and</i> there's a need for repeatability of the results. Unless you meet both of those conditions, use the <b>arc4random</b>() functions.</p> <h2>RETURN VALUE</h2>
<p><b>arc4random</b>() returns a pseudorandom number.</p>
<p><b>arc4random_uniform</b>() returns a pseudorandom number less than <i>upper_bound</i> for valid input, or <b>0</b> when <i>upper_bound</i> is invalid.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>arc4random (), arc4random_uniform (), arc4random_buf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>OpenBSD 2.1, FreeBSD 3.0, NetBSD 1.6, DragonFly 1.0, libbsd, glibc 2.36.</p> <h2>BUGS</h2>
<p>An <i>upper_bound</i> of <b>0</b> doesn't make sense in a call to <b>arc4random_uniform</b>(). Such a call will fail, and return <b>0</b>. Be careful, since that value is <i>not</i> less than <i>upper_bound</i>. In some cases, such as accessing an array, using that value could result in undefined behavior.</p> <h2>SEE ALSO</h2>
<p><b>getrandom</b>(3), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3), <b><a href="/docs/linux/man/7-random/">random</a></b>(7)</p>
