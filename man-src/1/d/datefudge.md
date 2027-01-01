---

title: "datefudge(1)"
name: "datefudge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datefudge/"
description: "datefudge – pretend the system time is different"
---

<p>datefudge – pretend the system time is different</p> <h2>SYNOPSIS</h2>
<pre><code>datefudge [-s|--static] [-l|--add-ld-preload lib] at_date program [arguments ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>datefudge</b> is a small utility that pretends that the system time is different by pre-loading a small library which modifies the <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2) and <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) system calls.</p> <h2>DATE FORMAT</h2>
<p>The <i>at_date</i> argument can be given in any format accepted by the <b><a href="/docs/linux/man/1-date/">date</a></b>(1) program, for example &quot;2007-04-01 12:21&quot; or &quot;yesterday&quot;, or &quot;next Friday&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--static</b>, <b>-s</b></dt> 
<dd>Mark the date as a `static' one. The above mentioned system calls will always return the date given in the <i>at_date</i> argument, regardless of time passing. Please note that sub-seconds part of the returned date is always set to 0. See EXAMPLES below.</dd> 
<dt><b>--add-ld-preload</b> <i>lib</i>, <b>-l</b> <i>lib</i></dt> 
<dd>Prepend <i>lib</i> to <i>LD_PRELOAD</i> environment variable before executing given <i>program</i>. This option might be useful for example to inject sanitizer libraries (e.g. from Address Sanitizer) to the list of preloaded libraries before the internal <b>datefudge</b>'s library. See EXAMPLES below.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print short usage information and exit.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Basic examples:</h3>
<pre><i>$ datefudge &quot;2007-04-01 10:23&quot; date -R</i>
Sun, 01 Apr 2007 10:23:00 +0200
<i>$ datefudge &quot;1 May 2007&quot; date -R</i>
Tue, 01 May 2007 00:00:00 +0200
<i>$ datefudge &quot;2 weeks ago&quot; date -R</i>
Wed, 16 Jan 2008 13:32:12 +0100</pre> <h3>Non-static vs. static example:</h3>
<pre><i>$ datefudge &quot;2007-04-01 10:23&quot; sh -c &quot;</i><b>sleep 3</b><i>; date -R&quot;</i>
Sun, 01 Apr 2007 10:23:<b>03</b> +0200
<i>$ datefudge </i><b>--static</b><i> &quot;2007-04-01 10:23&quot; sh -c &quot;</i><b>sleep 3</b><i>; date -R&quot;</i>
Sun, 01 Apr 2007 10:23:<b>00</b> +0200</pre> <h3>Non-static with sub-seconds example:</h3>
<pre><i>$ datefudge </i><b>--static</b><i> &quot;2007-04-01 10:23:45</i><b>.123456</b><i>&quot; date +&quot;%F %T %N&quot;</i>
2007-04-01 10:23:45 <b>000000000</b></pre>
 <h3>Prepending LD_PRELOAD example:</h3>
<pre><i>$ datefudge </i><b>--add-ld-preload /path/to/libclang_rt.asan-x86_64.so</b><i> &quot;2007-04-01 10:23&quot; command</i>
If the <i>command</i> was compiled by 'clang -fsanitize=address -shared-libasan', then the above
command might display some errors, for example:
==7625==ERROR: AddressSanitizer: heap-use-after-free on address 0x614000000044 at pc ....
Without the <b>--add-ld-preload</b> argument, this would not work at all.</pre> <h2>AUTHOR</h2>
<p>Written by Matthias Urlichs &lt;smurf@noris.de&gt;. Modified by Robert Luberda &lt;robert@debian.org&gt;.</p> <h2>BUGS</h2>
<p>There is no attempt to make this change undetectable by the program. In particular, file modification times are <b>not</b> modified. (Note that such a functionality might be provided by <b><a href="/docs/linux/man/1-faketime/">faketime</a></b>(1) program available in libfaketime Debian package.)</p>
<p>On systems using 32-bit representation of time, <b>datefudge</b> is affected by the year 2038 problem, which might cause dates to be wrapped around, for instance:</p>
<pre><i>$ TZ=UTC datefudge &quot;</i><b>2038</b><i>-01-19 03:14:07&quot; sh -c &quot;sleep 1; date -R&quot;</i>
Fri Dec 13 20:45:53 UTC <b>1901</b></pre> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Matthias Urlichs. <br/> Copyright © 2008-2024 by Robert Luberda.</p>
<p>There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. You may redistribute copies of datefudge under the terms of the GNU General Public License. <br/> For more information about these matters, see the file named COPYING.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b>ld.so</b>(1), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/1-faketime/">faketime</a></b>(1)</p>
