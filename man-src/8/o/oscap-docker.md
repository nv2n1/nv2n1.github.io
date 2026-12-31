---
title: "oscap-docker(8)"
name: "oscap-docker"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-docker/"
description: "oscap-docker – Tool for running oscap within docker container or image"
---

<p>oscap-docker – Tool for running oscap within docker container or image</p> <h2>DESCRIPTION</h2>
<p>oscap-docker tool can asses vulnerabilities or security compliance of running Docker containers or cold Docker images. OpenSCAP tool <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> is used underneath. Definition of vulnerabilities (CVE stream) is downloaded from product vendor.</p>
 <h3>Compliance scan of Docker image</h3>
<p>Usage: oscap-docker image IMAGE_NAME OSCAP_ARGUMENT [OSCAP_ARGUMENT...]</p>
<p>Run any OpenSCAP <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> command within chroot of mounted docker image. Learn more about arguments in <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> man page.</p>
 <h3>Compliance scan of Docker container</h3>
<p>Usage: oscap-docker container CONTAINER_NAME OSCAP_ARGUMENT [OSCAP_ARGUMENT...]</p>
<p>Run any OpenSCAP <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> command within chroot of mounted docker container. Result of this command may differ from scanning just an image due to defined mount points.</p>
 <h3>Vulnerability scan of Docker image</h3>
<p>Usage: oscap-docker image-cve IMAGE_NAME [--results oval-results-file.xml [--report report.html]]</p>
<p>Attach docker image, determine OS variant/version, download CVE stream applicable to the given OS, and finally run vulnerability scan.</p>
 <h3>Vulnerability scap of Docker container</h3>
<p>Usage: oscap-docker container-cve CONTAINER_NAME [--results oval-results-file.xml [--report report.html]]</p>
<p>Chroot to running container, determine OS variant/version, download CVE stream applicable to the given OS and finally run a vulnerability scan.</p>
<p>In order to use different <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> binary pass it like --oscap=&lt;path/to/oscap&gt;, as the first argument.</p>
 <h2>SECURITY POLICIES</h2>
<dl> 
<dt><b> SCAP-Security-Guide</b> package contains multiple configuration policies.</dt> 
 
<dt><b> Red Hat CVE stream can be found online</b> - <i>https://www.redhat.com/security/data/metrics/</i></dt> 

</dl> <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Šimon Lukašík &lt;slukasik@redhat.com&gt;</pre>
