---

title: "pcap-config(1)"
name: "pcap-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcap-config/"
description: "pcap-config – write libpcap compiler and linker flags to standard output"
---

<p>pcap-config – write libpcap compiler and linker flags to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>pcap-config [ --help ] [ --version ] [
    --cflags ] [ --libs | --additional-libs ] [
    --static | --static-pcap-only ]</code></pre><h2>DESCRIPTION</h2>
<p><i>pcap-config</i> writes to the standard output various compiler and linker flags required to build a user program with libpcap. By default, it writes flags appropriate for building with a dynamically-linked version of libpcap; see below for static linking. Depending on the manner of libpcap installation, some options or their combinations may produce empty output - this is by design.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Produce a help message and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Produce libpcap version and exit. The version is the contents of <i>VERSION</i> file in libpcap source tree rather than the result of <b>pcap_lib_version</b>(3PCAP).  </dd> 
<dt><b>--cflags</b></dt> 
<dd>Produce the <b>-I</b> compiler flag required to include libpcap's header files.  </dd> 
<dt><b>--libs</b></dt> 
<dd>Produce the <b>-L</b> and <b>-l</b> linker flags required to link with libpcap, including <b>-l</b> flags for libraries required by libpcap.  </dd> 
<dt><b>--additional-libs</b></dt> 
<dd>Produce the <b>-L</b> and <b>-l</b> linker flags for libraries required by libpcap, but not the <b>-l</b> flag to link with libpcap itself.  </dd> 
<dt><b>--static</b></dt> 
<dd>This option causes <b>--libs</b> and <b>--additional-libs</b> to produce linker flags appropriate for static linking with libpcap.  </dd> 
<dt><b>--static-pcap-only</b></dt> 
<dd>This option causes <b>--libs</b> and <b>--additional-libs</b> to produce linker flags appropriate for static linking with libpcap and dynamic linking with all other libraries, including libraries required by libpcap.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><i>pcap-config</i> exits with a non-zero status when invoked with an invalid command-line option, and with status 0 otherwise.</p>
 <h2>BACKWARD COMPATIBILITY</h2>
<p>Before libpcap release 1.10.2 <i>pcap-config</i> did not treat invalid command-line options as an error. The <b>--static-pcap-only</b> flag became available in libpcap release 1.10.2. The <b>--static</b> flag became available in libpcap release 1.1.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), <b>pcap</b>(3PCAP)</p>
