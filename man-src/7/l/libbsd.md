---
title: "libbsd(7)"
name: "libbsd"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libbsd/"
description: "libbsd – utility functions from BSD systems"
---

<p><code>libbsd</code> – utility functions from BSD systems</p> <h2>DESCRIPTION</h2>
<p>The <code>libbsd</code> library provides a set of compatibility macros and functions commonly found on BSD-based systems. Its purpose is to make those available on non-BSD based systems to ease portability.</p>
<p>The library can be used in an overlay mode, which is the preferred way, so that the code is portable and requires no modification to the original BSD code. This can be done easily with the pkgconf(1) library named libbsd-overlay. Or by adding the system-specific include directory with the bsd/ suffix to the list of system include paths. With <code>gcc</code> this could be <var>-isystem ${includedir}/bsd</var>. In addition the <code>LIBBSD_OVERLAY</code> pre-processor variable needs to be defined. The includes in this case should be the usual system ones, such as <code>&lt;unistd.h&gt;</code>.</p>
<p>The other way to use the library is to use the namespaced headers, which is a discouraged way, being less portable as it makes using <code>libbsd</code> mandatory and it will not work on BSD-based systems, and requires modifying original BSD code. This can be done with the pkgconf(1) library named libbsd. The includes in this case should be namespaced with bsd/, such as <code>&lt;bsd/unistd.h&gt;</code>.</p>
<p>The package also provides a <code>libbsd-ctor</code> static library that can be used to inject automatic constructors into a program so that the setproctitle_init(3bsd) function gets invoked automatically at startup time. This can be done with the pkgconf(1) library named libbsd-ctor.</p> <h2>HEADERS</h2>
<p>The following are the headers provided by <code>libbsd</code>, that extend the standard system headers. They can work in normal or overlay modes, for the former they need to be prefixed with bsd/.</p>

<dl> 
<dt><code>&lt;bitstring.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;err.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;getopt.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;grp.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;inttypes.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;libutil.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;md5.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;netinet/ip_icmp.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;nlist.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;pwd.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;readpassphrase.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;stdio.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;stdlib.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;string.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;stringlist.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/bitstring.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/cdefs.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/endian.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/param.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/poll.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/queue.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/time.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;sys/tree.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;timeconv.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;unistd.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;vis.h&gt;</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&lt;wchar.h&gt;</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>The following is a libbsd specific convenience header, that includes some of the extended headers. It only works in non-overlay mode.</p>

<dl> 
<dt><code>&lt;bsd/bsd.h&gt;</code></dt> <dd style="width: auto;"> </dd>
</dl> <h2>VARIANTS</h2>
<p>Some functions have different prototypes depending on the BSD where they originated from, and these various implementations provided are selectable at build-time.</p>
<p>This is the list of functions that provide multiple implementations:</p>

<dl> 
<dt>strnvis(3bsd)</dt> <dd style="width: auto;"> </dd> 
<dt>strnunvis(3bsd)</dt> 
<dd>NetBSD added strnvis(3bsd) and strnunvis(3bsd) but unfortunately made it incompatible with the existing one in OpenBSD and Freedesktop's libbsd (the former having existed for over ten years). Despite this incompatibility being reported during development (see http://gnats.netbsd.org/44977) they still shipped it. Even more unfortunately FreeBSD and later macOS picked up this incompatible implementation. <p>Provide both implementations and default for now to the historical one to avoid breakage, but we will switch to the NetBSD one in a later release, which is internally consistent with the other <a href="/docs/linux/man/3-vis/">vis</a>(3bsd) functions and is now more widespread. Define <code>LIBBSD_NETBSD_VIS</code> to switch to the NetBSD one now. Define <code>LIBBSD_OPENBSD_VIS</code> to keep using the OpenBSD one.</p> </dd>
</dl> <h2>DEPRECATED</h2>
<p>Some functions have been deprecated, they will emit warnings at compile time and possibly while being linked at run-time. This might be due to the functions not being portable at all to other systems, making the package not buildable there; not portable in a correct or non-buggy way; or because there are better more portable replacements now.</p>
<p>This is the list of currently deprecated macros and functions:</p>
<dl> 
<dt><a href="/docs/linux/man/3-fgetln/">fgetln</a>(3bsd)</dt> 
<dd>Unportable, requires assistance from the stdio layer. An implementation has to choose between leaking buffers or being reentrant for a limited amount of streams (this implementation chose the latter with a limit of 32). Use <a href="/docs/linux/man/3-getline/">getline</a>(3) instead, which is available in many systems and required by IEEE Std 1003.1-2008 (“POSIX.1”).</dd> 
<dt><a href="/docs/linux/man/3-fgetwln/">fgetwln</a>(3bsd)</dt> 
<dd>Unportable, requires assistance from the stdio layer. An implementation has to choose between leaking buffers or being reentrant for a limited amount of streams (this implementation chose the latter with a limit of 32). Use <a href="/docs/linux/man/3-fgetwc/">fgetwc</a>(3) instead, which is available in many systems and required by ISO/IEC 9899:1999 (“ISO C99”) and IEEE Std 1003.1-2001 (“POSIX.1”).</dd> 
<dt><a href="/docs/linux/man/3-funopen/">funopen</a>(3bsd)</dt> 
<dd>Unportable, requires assistance from the stdio layer or some hook framework. On glibc- and musl-based systems the <a href="/docs/linux/man/3-fopencookie/">fopencookie</a>(3) function can be used. Otherwise the code needs to be prepared for neither of these functions being available.</dd>
</dl> <h2>SUPERSEDED</h2>
<p>Some functions have been superseded by implementations in other system libraries, and might disappear on the next SONAME bump, assuming those other implementation have widespread deployment, or the implementations are present in all major <code>libc</code> for example.</p>

<dl> 
<dt>MD5Init(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5Update(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5Pad(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5Final(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5Transform(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5End(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5File(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5FileChunk(3)</dt> <dd style="width: auto;"> </dd> 
<dt>MD5Data(3)</dt> 
<dd>The set of MD5 digest functions are now proxies for the implementations provided by the <code>libmd</code> companion library, so it is advised to switch to use that directly instead.</dd> 
<dt><a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a>(3bsd)</dt> 
<dd>This function is provided by <code>glibc</code> 2.25, and <code>musl</code> 1.1.20.</dd> 
<dt><a href="/docs/linux/man/3-reallocarray/">reallocarray</a>(3bsd)</dt> 
<dd>This function is provided by <code>glibc</code> 2.26, and <code>musl</code> 1.2.2.</dd> 
<dt>closefrom(3bsd)</dt> 
<dd>This function is provided by <code>glibc</code> 2.34.</dd> 
<dt><a href="/docs/linux/man/3-arc4random/">arc4random</a>(3bsd)</dt> <dd style="width: auto;"> </dd> 
<dt><a href="/docs/linux/man/3-arc4random_buf/">arc4random_buf</a>(3bsd)</dt> <dd style="width: auto;"> </dd> 
<dt><a href="/docs/linux/man/3-arc4random_uniform/">arc4random_uniform</a>(3bsd)</dt> 
<dd>These functions are provided by <code>glibc</code> 2.36. Note that it does not provide the <a href="/docs/linux/man/3-arc4random_stir/">arc4random_stir</a>(3bsd) and <a href="/docs/linux/man/3-arc4random_addrandom/">arc4random_addrandom</a>(3bsd) functions.</dd> 
<dt><a href="/docs/linux/man/3-strlcpy/">strlcpy</a>(3bsd)</dt> <dd style="width: auto;"> </dd> 
<dt><a href="/docs/linux/man/3-strlcat/">strlcat</a>(3bsd)</dt> 
<dd>These functions are provided by <code>glibc</code> 2.38, and <code>musl</code> 0.5.0.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-arc4random/">arc4random</a>(3bsd), <a href="/docs/linux/man/3-bitstring/">bitstring</a>(3bsd), <a href="/docs/linux/man/3-byteorder/">byteorder</a>(3bsd), closefrom(3bsd), errc(3bsd), <a href="/docs/linux/man/3-expand_number/">expand_number</a>(3bsd), <a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a>(3bsd), <a href="/docs/linux/man/3-fgetln/">fgetln</a>(3bsd), <a href="/docs/linux/man/3-fgetwln/">fgetwln</a>(3bsd), <a href="/docs/linux/man/3-flopen/">flopen</a>(3bsd), <a href="/docs/linux/man/3-fmtcheck/">fmtcheck</a>(3bsd), <a href="/docs/linux/man/3-fparseln/">fparseln</a>(3bsd), <a href="/docs/linux/man/3-fpurge/">fpurge</a>(3bsd), <a href="/docs/linux/man/3-funopen/">funopen</a>(3bsd), getbsize(3bsd), <a href="/docs/linux/man/3-getpeereid/">getpeereid</a>(3bsd), <a href="/docs/linux/man/3-getprogname/">getprogname</a>(3bsd), <a href="/docs/linux/man/3-heapsort/">heapsort</a>(3bsd), <a href="/docs/linux/man/3-humanize_number/">humanize_number</a>(3bsd), md5(3bsd), <a href="/docs/linux/man/3-nlist/">nlist</a>(3bsd), <a href="/docs/linux/man/3-pidfile/">pidfile</a>(3bsd), pwcache(3bsd), <a href="/docs/linux/man/3-queue/">queue</a>(3bsd), <a href="/docs/linux/man/3-radixsort/">radixsort</a>(3bsd), <a href="/docs/linux/man/3-readpassphrase/">readpassphrase</a>(3bsd), <a href="/docs/linux/man/3-reallocarray/">reallocarray</a>(3bsd), <a href="/docs/linux/man/3-reallocf/">reallocf</a>(3bsd), <a href="/docs/linux/man/3-setmode/">setmode</a>(3bsd), <a href="/docs/linux/man/3-setproctitle/">setproctitle</a>(3bsd), stringlist(3bsd), <a href="/docs/linux/man/3-strlcpy/">strlcpy</a>(3bsd), <a href="/docs/linux/man/3-strmode/">strmode</a>(3bsd), <a href="/docs/linux/man/3-strnstr/">strnstr</a>(3bsd), strtoi(3bsd), <a href="/docs/linux/man/3-strtonum/">strtonum</a>(3bsd), strtou(3bsd), <a href="/docs/linux/man/3-timeradd/">timeradd</a>(3bsd), <a href="/docs/linux/man/3-timeval/">timeval</a>(3bsd), <a href="/docs/linux/man/3-tree/">tree</a>(3bsd), <a href="/docs/linux/man/3-unvis/">unvis</a>(3bsd), <a href="/docs/linux/man/3-vis/">vis</a>(3bsd), <a href="/docs/linux/man/3-wcslcpy/">wcslcpy</a>(3bsd).</p> <h2>HISTORY</h2>
<p>The <code>libbsd</code> project started in the Debian GNU/kFreeBSD port as a way to ease porting code from FreeBSD to the GNU-based system. Pretty early on it was generalized and a project created on FreeDesktop.org for other distributions and projects to use.</p>
<p>It is now distributed as part of most non-BSD distributions.</p>
