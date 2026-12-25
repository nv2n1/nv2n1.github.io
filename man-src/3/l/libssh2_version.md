---

title: "libssh2_version(3)"
name: "libssh2_version"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_version/"
description: "libssh2_version – return the libssh2 version number"
---

<p>libssh2_version – return the libssh2 version number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
const char *
libssh2_version(int required_version);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>required_version</i> is lower than or equal to the version number of the libssh2 in use, the version number of libssh2 is returned as a pointer to a zero terminated string.</p>
<p>The <i>required_version</i> should be the version number as constructed by the LIBSSH2_VERSION_NUM define in the libssh2.h public header file, which is a 24 bit number in the 0xMMmmpp format. MM for major, mm for minor and pp for patch number.</p> <h2>RETURN VALUE</h2>
<p>The version number of libssh2 is returned as a pointer to a zero terminated string or NULL if the <i>required_version</i> is not fulfilled.</p> <h2>EXAMPLE</h2>
<p>To make sure you run with the correct libssh2 version:</p>

<pre>if(!libssh2_version(LIBSSH2_VERSION_NUM)) {
  fprintf(stderr, &quot;Runtime libssh2 version too old.&quot;);
  exit(1);
}</pre>
<p>Unconditionally get the version number:</p>

<pre>printf(&quot;libssh2 version: %s&quot;, libssh2_version(0));</pre> <h2>AVAILABILITY</h2>
<p>This function was added in libssh2 1.1, in previous versions there way no way to extract this info in run-time.</p>
