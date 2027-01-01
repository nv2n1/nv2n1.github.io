---
title: "stapex(3)"
name: "stapex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stapex/"
description: "stapex – systemtap examples"
---

<p>stapex – systemtap examples</p>

 <h2>LANGUAGE BASICS</h2>
<p>These examples give a feel for basic systemtap syntax and control structures.</p>

 <pre>global odds, evens
probe begin {
  # &quot;no&quot; and &quot;ne&quot; are local integers
  for (i=0; i&lt;10; i++) {
    if (i % 2) odds [no++] = i
    else evens [ne++] = i 
  }
  delete odds[2]
  delete evens[3]
  exit ()
}
probe end {
  foreach (x+ in odds) {
    printf (&quot;odds[%d] = %d\n&quot;, x, odds[x])
  }
  foreach (x in evens-) {
    printf (&quot;evens[%d] = %d\n&quot;, x, evens[x])
  }
}</pre><p>This prints:</p>
 <pre>odds[1] = 1
odds[3] = 5
odds[4] = 7
odds[5] = 9
evens[5] = 8
evens[4] = 6
evens[2] = 2
evens[1] = 0</pre><p>Note that all variables types are inferred, and that all locals and globals are automatically initialized.</p>

<p>This script prints the primes between 0 and 49.</p>
 <pre>function isprime (x) {
  if (x &lt; 2) return 0
  for (i=2; i&lt;x; i++) {
    if (x % i == 0) return 0
    if (i * i &gt; x) break
  }
  return 1
}
probe begin {
  for (i=0; i&lt;50; i++)
    if (isprime (i)) printf(&quot;%d\n&quot;, i)
  exit()
}</pre>

<p>This script demonstrates recursive functions.</p>
 <pre>function fibonacci(i) {
  if (i &lt; 1) error (&quot;bad number&quot;)
  if (i == 1) return 1
  if (i == 2) return 2
  return fibonacci (i-1) + fibonacci (i-2)
}
probe begin {
  printf (&quot;11th fibonacci number: %d\n&quot;, fibonacci (11))
  exit ()
}</pre><p>Any larger number may exceed the MAXACTION or MAXNESTING limits, and result in an error.</p>

 <h2>PROBING</h2>
<p>To trace entry and exit from a function, use a pair of probes:</p>
 <pre>probe kernel.function(&quot;sys_mkdir&quot;) { println (&quot;enter&quot;) }
probe kernel.function(&quot;sys_mkdir&quot;).return { println (&quot;exit&quot;) }</pre>
<p>To list the probeable functions in the kernel, use the listings mode.</p>
 <pre>% stap -l 'kernel.function(&quot;*&quot;)'</pre>
<p>To list the probeable functions and local variables in the kernel, use another listings mode.</p>
 <pre>% stap -L 'kernel.function(&quot;*&quot;)'</pre>
 <h2>MORE EXAMPLES</h2>
<p>The directory to find more examples can be found in the stappaths (7) manual page, and online at <b>http://sourceware.org/systemtap/examples/</b></p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1)
<i>stapprobes</i>(3stap)
<i>stappaths</i>(7)
</pre>
