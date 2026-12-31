---
title: "oscap-vm(8)"
name: "oscap-vm"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-vm/"
description: "oscap-vm – Tool for offline SCAP evaluation of virtual machines."
---

<p>oscap-vm – Tool for offline SCAP evaluation of virtual machines.</p>
 <h2>SYNOPSIS</h2>
<p>oscap-vm [--oscap=&lt;oscap_binary&gt;] domain VM_DOMAIN [OSCAP_OPTIONS] INPUT_CONTENT</p><p>oscap-vm [--oscap=&lt;oscap_binary&gt;] image VM_STORAGE_IMAGE [OSCAP_OPTIONS] INPUT_CONTENT</p><h2>DESCRIPTION</h2>
<p><b>oscap-vm</b> performs SCAP evaluation of virtual machine domains or virtual machine images.</p>
<p>The tool mounts the filesystem of given virtual machine and runs <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> to asses the mounted filesystem. The virtual machine is mounted read only, which prevents damaging of the virtual machine during the scan. The evaluation is performed offline which means that it is performed from the host and no additional software is installed in the virtual machine.</p>
<p><b>oscap-vm</b> is a convenience wrapper on the top of the <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> utility. Most of the SCAP capabilities provided by <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> are available in <b>oscap-vm</b> as well.</p>
 <h2>NOTICE</h2>
<p>To mount the virtual machine filesystem, <b>oscap-vm</b> uses libguestfs to access the filestystem and FUSE (the &quot;filesystem in userspace&quot;) to make it a mountable device.</p>
<p>The tool requires bash, guestmount, mktemp and umount to work properly. If <b><a href="/docs/linux/man/1-guestmount/">guestmount</a>(1)</b> command is not present on your system, the tool will try to use older <b><a href="/docs/linux/man/1-fusermount/">fusermount</a>(1)</b> utility instead.</p>
 <h2>USAGE</h2>
<p>Usage of the tool mimics usage and options of <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> tool.</p>
<p>The type of scan target (either <i>domain</i> or <i>image</i>) has to be specified first. Then identify the target by the domain name (name of a named libvirt domain) or the image path, respectively. Domain UUIDs can be used instead of names. Any domains including the running domains can be scanned.</p>
<p>Optionally, as the very first argument, different <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> binary could be chosen to perform the scan, like --oscap=&lt;path/to/oscap&gt;.</p>
<p>The rest of the options are passed directly to <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> utility. For the detailed description of its options please refer to <b><a href="/docs/linux/man/8-oscap/">oscap</a>(8)</b> manual page. However some of its options are not supported in <b>oscap-vm</b> because offline evaluation is used.</p>
<p>Last argument is SCAP content input file.</p>
<p>Supported common options are: <br/> --verbose &lt;verbosity_level&gt; <br/> --verbose-log-file &lt;file&gt;</p>
 <h3>Evaluation of XCCDF content</h3>
<p><b>xccdf eval</b> module evaluates XCCDF files or SCAP source data streams. Result of each rule is printed to standard output, including rule title, rule id and security identifier (CVE, CCE).</p>

 <pre><b>oscap-vm image </b><i>VM_STORAGE_IMAGE </i><b>xccdf eval </b><i>[options] INPUT_CONTENT</i>
<b>oscap-vm domain </b><i>VM_DOMAIN </i><b>xccdf eval </b><i>[options] INPUT_CONTENT</i></pre> 
<p>Supported oscap xccdf eval options are: <br/> --profile &lt;name&gt; <br/> --rule &lt;name&gt; <br/> --tailoring-file &lt;file&gt; <br/> --tailoring-id &lt;component-id&gt; <br/> --cpe &lt;name&gt; (external OVAL dependencies are not supported yet!) <br/> --oval-results <br/> --check-engine-results <br/> --results &lt;file&gt; <br/> --results-arf &lt;file&gt; <br/> --thin-results <br/> --without-syschar <br/> --report &lt;file&gt; <br/> --skip-validation <br/> --fetch-remote-resources <br/> --local-files <br/> --progress <br/> --datastream-id &lt;id&gt; <br/> --xccdf-id &lt;id&gt; <br/> --benchmark-id &lt;id&gt;</p>
<p>Remediation of virtual machines is not supported.</p>
 <h3>Evaluation of OVAL content</h3>
<p><b>oval eval</b> module scans the system and evaluate definitions from given OVAL Definitions file.</p>

 <pre><b>oscap-vm image </b><i>VM_STORAGE_IMAGE </i><b>oval eval </b><i>[options] INPUT_CONTENT</i>
<b>oscap-vm domain </b><i>VM_DOMAIN </i><b>oval eval </b><i>[options] INPUT_CONTENT</i></pre> 
<p>Supported oscap oval eval options are: <br/> --id &lt;definition-id&gt; <br/> --variables &lt;file&gt; <br/> --directives &lt;file&gt; <br/> --without-syschar <br/> --results &lt;file&gt; <br/> --report &lt;file&gt; <br/> --skip-validation <br/> --datastream-id &lt;id&gt; <br/> --oval-id &lt;id&gt;</p>
 <h3>Collection of OVAL System Characteristic</h3>
<p><b>oval collect</b> module scans the system and collects items according to given OVAL Definitions file.</p>

 <pre><b>oscap-vm image </b><i>VM_STORAGE_IMAGE </i><b>oval collect </b><i>[options] INPUT_CONTENT</i>
<b>oscap-vm domain </b><i>VM_DOMAIN </i><b>oval collect </b><i>[options] INPUT_CONTENT</i></pre> 
<p>Supported oscap oval collect options are: <br/> --id &lt;object&gt; <br/> --syschar &lt;file&gt; <br/> --variables &lt;file&gt; <br/> --skip-validation</p>
 <h2>EXAMPLES</h2>
<p>Evaluate a Red Hat Enterprise Linux 7 virtual domain for compliance with the DISA STIG for Red Hat Enterprise Linux and generate a report.</p>
 <pre>oscap-vm domain rhel7 xccdf eval \
--report report.html --results results.xml \
--profile stig-rhel7-disa \
/usr/share/xml/scap/ssg/content/ssg-rhel7-ds.xml</pre> 
<p>Evaluate a Red Hat Enterprise Linux 6 virtual machine image for software vulnerabilities using OVAL definitions and generate a report.</p>
 <pre>oscap-vm image /var/lib/libvirt/images/rhel6.qcow2 oval eval \
--report report.html --results results.xml \
com.redhat.rhsa-RHEL6.xml</pre>  <h2>EXIT STATUS</h2>
<p>Normally, the exit status is 0 when operation finished successfully and 1 otherwise. In cases when oscap-vm performs evaluation of the system it may return 2 indicating success of the operation but incompliance of the assessed system.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using https://github.com/OpenSCAP/openscap/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-oscap/">oscap</a>(8), scap-security-guide(8)</p>
<p>For detailed information please visit OpenSCAP website: https://www.open-scap.org</p>
 <h2>AUTHORS</h2>
<pre>Martin Preisler &lt;mpreisle@redhat.com&gt;
Jan Černý &lt;jcerny@redhat.com&gt;</pre>
