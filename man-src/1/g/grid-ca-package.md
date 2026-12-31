---

title: "grid-ca-package(1)"
name: "grid-ca-package"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-ca-package/"
description: "grid-ca-package – Prepare a CA certificate, configuration, and policy for distribution"
---

<p>grid-ca-package – Prepare a CA certificate, configuration, and policy for distribution</p> <h2>SYNOPSIS</h2>
<p>grid-ca-sign [-ca HASH] [-g] [-b] [-r] [-d]</p><p>grid-ca-sign [ -help| -h| -usage| -version| -versions ]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-ca-sign</b> utility creates a tarball containing an RPM spec file and the files needed to use a CA with grid tools.</p>
<p>By default, the <b>grid-ca-sign</b> utility displays a list of installed grid CA and prompts for which CA to package. It then creates a tarball containing the CA certificate, signing policy, CA configuration files, and an spec script to generate a binary RPM package containing the CA. If the CA hash is known prior to running <b>grid-ca-sign</b>, it may provided as an argument to the <i>-ca</i> parameter to avoid prompting.</p>
<p>The <b>grid-ca-sign</b> utility writes the package tarballs to the current working directory.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-ca-sign</b> follows:</p>
<p><b>-help, -h, -usage</b></p>
<p>Display the command-line options to <b>grid-ca-sign</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-ca-sign</b> command. The second form includes more details.</p>
<p><b>-ca </b><b></b><i>CA</i></p>
<p>Use the CA whose name matches the hash string <i>CA</i>. When invoked with this option, <b>grid-ca-sign</b> runs non-interactively.</p>
<p><b>-r</b></p>
<p>Create a binary RPM package for the CA. This option currently only works on RPM-based distributions.</p>
<p><b>-d</b></p>
<p>Create a binary Debian package for the CA. This option currently only works on Debian-based distributions.</p> <h2>EXAMPLES</h2>
<p>Package a Simple CA with hash 0146c503.</p>
 <pre>% grid-ca-sign -ca 0146c503</pre>  <pre>Creating RPM source tarball... done
globus_simple_ca_0146c503.tar.gz</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-ca-sign</b>:</p>
<p>GLOBUS_LOCATION</p>
<p>Non-standard installation path of the Grid Community Toolkit.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grid-cert-request/">grid-cert-request</a>(1), <a href="/docs/linux/man/1-grid-ca-sign/">grid-ca-sign</a>(1), grid-default-ca(1), <a href="/docs/linux/man/1-grid-ca-create/">grid-ca-create</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
