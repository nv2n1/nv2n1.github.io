---

title: "rngtest(1)"
name: "rngtest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rngtest/"
description: "rngtest – Check the randomness of data using FIPS 140-2 tests"
---

<p>rngtest – Check the randomness of data using FIPS 140-2 tests</p>
 <h2>SYNOPSIS</h2>
<pre><code>rngtest [-c n | --blockcount=n] [-b n | --blockstats=n] [-t n | --timedstats=n] [-p | --pipe] [-?] [--help] [-V] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><i>rngtest</i> works on blocks of 20000 bits at a time, using the FIPS 140-2 (errata of 2001-10-10) tests to verify the randomness of the block of data.</p>
<p>It takes input from <i>stdin</i>, and outputs statistics to <i>stderr</i>, optionally echoing blocks that passed the FIPS tests to <i>stdout</i> (when operating in <i>pipe mode</i>). Errors are sent to <i>stderr</i>.</p>
<p>At startup, <i>rngtest</i> will trow away the first 32 bits of data when operating in <i>pipe mode</i>. It will use the next 32 bits of data to bootstrap the FIPS tests (even when not operating in <i>pipe mode</i>). These bits are not tested for randomness.</p>
<p>Statistics are dumped to <i>stderr</i> when the program exits.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--pipe</b></dt> 
<dd>Enable <i>pipe mode</i>. All data blocks that pass the FIPS tests are echoed to <i>stdout</i>, and <i>rngtest</i> operates in silent mode.</dd> 
<dt><b>-c</b> <i>n</i>, <b>--blockcount=</b><i>n</i> (default: 0)</dt> 
<dd>Exit after processing n input blocks, if n is not zero.</dd> 
<dt><b>-b</b> <i>n</i>, <b>--blockstats=</b><i>n</i> (default: 0)</dt> 
<dd>Dump statistics every n blocks, if n is not zero.</dd> 
<dt><b>-t</b> <i>n</i>, <b>--timedstats=</b><i>n</i> (default: 0)</dt> 
<dd>Dump statistics every n seconds, if n is not zero.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Give a short summary of all program options.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version  </dd>
</dl> <h2>STATISTICS</h2>
<p><i>rngtest</i> will dump statistics to <i>stderr</i> when it exits, and when told to by <i>blockstats</i> or <i>timedstats</i>.</p>
<p><b>FIPS 140-2 successes</b> and <b>FIPS 140-2 failures</b> counts the number of 20000-bit blocks either accepted or rejected by the FIPS 140-2 tests. The other statistics show a breakdown of the FIPS 140-2 failures by FIPS 140-2 test. See the FIPS 140-2 document for more information (note that these tests are defined on FIPS 140-1 and FIPS 140-2 errata of 2001-10-10. They were removed in FIPS 140-2 errata of 2002-12-03).</p>
<p>The speed statistics are taken for every 20000-bit block transferred or processed.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b> if no errors happen, and no blocks fail the FIPS tests.</dt> 
 
<dt><b>1</b> if no errors happen, but at least one block fails the FIPS tests.</dt> 
 
<dt><b>10</b> if there are problems with the parameters.</dt> 
 
<dt><b>11</b> if an input/output error happens.</dt> 
 
<dt><b>12</b> if an operating system or resource starvation error happens.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-random/">random</a>(4), <a href="/docs/linux/man/8-rngd/">rngd</a>(8)</p>
<dl> 
<dt>FIPS PUB 140-2 Security Requirements for Cryptographic Modules, NIST,</dt> 
<dd>http://csrc.nist.gov/groups/STM/cmvp/standards.html  </dd>
</dl> <h2>AUTHORS</h2>
<p>Henrique de Moraes Holschuh &lt;hmh@debian.org&gt;</p>
