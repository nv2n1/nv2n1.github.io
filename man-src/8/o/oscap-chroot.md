---
title: "oscap-chroot(8)"
name: "oscap-chroot"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-chroot/"
description: "oscap-chroot – Tool for offline SCAP evaluation of filesystems mounted at arbitrary paths."
---

<p>oscap-chroot – Tool for offline SCAP evaluation of filesystems mounted at arbitrary paths.</p> <h2>DESCRIPTION</h2>
<p>oscap-chroot runs oscap tool on it in a filesystem mounted at given path.</p>
<p>Usage of the tool mimics usage and options of <a href="/docs/linux/man/8-oscap/">oscap</a>(8) tool.</p>
 <h2>USAGE</h2> <h3>Evaluation of XCCDF content</h3>
<p>$ oscap-chroot CHROOT_PATH xccdf eval [options] INPUT_CONTENT</p>
<p>supported oscap xccdf eval options are: <br/> --profile <br/> --tailoring-file <br/> --tailoring-id <br/> --cpe (external OVAL dependencies are not supported yet!) <br/> --oval-results <br/> --check-engine-results <br/> --results <br/> --results-arf <br/> --report <br/> --skip-validation <br/> --fetch-remote-resources <br/> --local-files <br/> --progress <br/> --datastream-id <br/> --xccdf-id <br/> --benchmark-id</p>
 <h3>Evaluation of OVAL content</h3>
<p>$ oscap-chroot image CHROOT_PATH oval eval [options] INPUT_CONTENT</p>
<p>supported oscap oval eval options are: <br/> --id <br/> --variables <br/> --directives <br/> --results <br/> --report <br/> --skip-validation <br/> --datastream-id <br/> --oval-id</p>
 <h3>Collection of OVAL System Characteristic</h3>
<p>$ oscap-chroot CHROOT_PATH oval collect [options] INPUT_CONTENT</p>
<p>supported oscap oval collect options are: <br/> --id <br/> --syschar <br/> --variables <br/> --skip-validation</p>

 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Martin Preisler &lt;mpreisle@redhat.com&gt;</pre>
