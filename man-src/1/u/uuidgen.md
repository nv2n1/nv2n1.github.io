---

title: "uuidgen(1)"
name: "uuidgen"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuidgen/"
description: "uuidgen – create a new UUID value"
---

<p>uuidgen – create a new UUID value</p> <h2>SYNOPSIS</h2>
<pre><code>uuidgen [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuidgen</b> program creates (and prints) a new universally unique identifier (UUID) using the <b>libuuid</b>(3) library. The new UUID can reasonably be considered unique among all UUIDs created on the local system, and among UUIDs created on other systems in the past and in the future.</p>
<p>There are three types of UUIDs which <b>uuidgen</b> can generate: time-based UUIDs, random-based UUIDs, and hash-based UUIDs. By default <b>uuidgen</b> will generate a random-based UUID if a high-quality random number generator is present. Otherwise, it will choose a time-based UUID. It is possible to force the generation of one of these first two UUID types by using the <b>--random</b> or <b>--time</b> options.</p>
<p>The third type of UUID is generated with the <b>--md5</b> or <b>--sha1</b> options, followed by <b>--namespace</b> <i>namespace</i> and <b>--name</b> <i>name</i>. The <i>namespace</i> may either be a well-known UUID, or else an alias to one of the well-known UUIDs defined in RFC 4122, that is <b>@dns</b>, <b>@url</b>, <b>@oid</b>, or <b>@x500</b>. The <i>name</i> is an arbitrary string value. The generated UUID is the digest of the concatenation of the namespace UUID and the name value, hashed with the MD5 or SHA1 algorithms. It is, therefore, a predictable value which may be useful when UUIDs are being used as handles or nonces for more complex values or values which shouldn’t be disclosed directly. See the RFC for more information.</p> <h2>OPTIONS</h2>
<p><b>-r</b>, <b>--random</b></p>
<p>Generate a random-based UUID. This method creates a UUID consisting mostly of random bits. It requires that the operating system has a high quality random number generator, such as <i>/dev/random</i>.</p>
<p><b>-t</b>, <b>--time</b></p>
<p>Generate a time-based UUID. This method creates a UUID based on the system clock plus the system’s ethernet hardware address, if present.</p>
<p><b>-m</b>, <b>--md5</b></p>
<p>Use MD5 as the hash algorithm.</p>
<p><b>-s</b>, <b>--sha1</b></p>
<p>Use SHA1 as the hash algorithm.</p>
<p><b>-6</b>, <b>--time-v6</b></p>
<p>Generate a time-based UUID. This method creates a UUID based on the system clock and is lexicographically sortable according to the contained timestamp.</p>
<p><b>-7</b>, <b>--time-v7</b></p>
<p>Generate a time-based UUID. This method creates a UUID based on the system clock and is lexicographically sortable according to the contained timestamp.</p>
<p><b>-n</b>, <b>--namespace</b> <i>namespace</i></p>
<p>Generate the hash with the <i>namespace</i> prefix. The <i>namespace</i> is UUID, or '@ns' where &quot;ns&quot; is well-known predefined UUID addressed by namespace name (see above).</p>
<p><b>-N</b>, <b>--name</b> <i>name</i></p>
<p>Generate the hash of the <i>name</i>.</p>
<p><b>-C</b>, <b>--count</b> <i>num</i></p>
<p>Generate multiple UUIDs using the enhanced capability of the libuuid to cache time-based UUIDs, thus resulting in improved performance. However, this holds no significance for other UUID types.</p>
<p><b>-x</b>, <b>--hex</b></p>
<p>Interpret name <i>name</i> as a hexadecimal string.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>CONFORMING TO</h2>
<p>OSF DCE 1.1</p> <h2>EXAMPLES</h2>
<p>uuidgen --sha1 --namespace @dns --name &quot;www.example.com&quot;</p> <h2>AUTHORS</h2>
<p><b>uuidgen</b> was written by Andreas Dilger for <b>libuuid</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uuidparse/">uuidparse</a></b>(1), <b>libuuid</b>(3), <i>RFC 4122</i> &lt;https://tools.ietf.org/html/rfc4122&gt; <i>RFC XXXX</i> &lt;https://tools.ietf.org/html/rfcXXXX&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>uuidgen</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
