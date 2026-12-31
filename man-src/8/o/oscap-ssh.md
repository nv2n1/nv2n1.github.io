---
title: "oscap-ssh(8)"
name: "oscap-ssh"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-ssh/"
description: "oscap-ssh – Tool for running oscap over SSH and collecting results."
---

<p>oscap-ssh – Tool for running oscap over SSH and collecting results.</p> <h2>DESCRIPTION</h2>
<p>oscap-ssh runs oscap tool on a remote system through SSH connection. The input files are transferred to the target system and after the scan finishes result files are transferred back. No temporary data remains on the remote machine.</p>
<p>The tool requires bash, ssh, scp and mktemp to perform OVAL and XCCDF evaluation of remote machines. The remote machine also has to have oscap installed and in $PATH. This can be accomplished by installing openscap-scanner.</p>
<p>Usage of the tool mimics usage and options of <a href="/docs/linux/man/8-oscap/">oscap</a>(8) tool.</p>
 <h2>USAGE</h2> <h3>Evaluation of XCCDF content</h3>
<p>$ oscap-ssh user@host 22 xccdf eval [options] INPUT_CONTENT</p>
<p>Only source data streams are supported as INPUT_CONTENT!</p>
<p>Supported options are: <br/> --profile <br/> --tailoring-file <br/> --tailoring-id <br/> --cpe <br/> --results <br/> --results-arf <br/> --report <br/> --skip-validation <br/> --fetch-remote-resources <br/> --local-files <br/> --progress <br/> --datastream-id <br/> --xccdf-id <br/> --benchmark-id <br/> --remediate</p>
 <h3>Evaluation of OVAL content</h3>
<p>$ oscap-ssh user@host 22 oval eval [options] INPUT_CONTENT</p>
<p>Supported options are: <br/> --id <br/> --variables <br/> --directives <br/> --results <br/> --report <br/> --skip-validation <br/> --datastream-id <br/> --oval-id</p>
 <h3>Collection of OVAL System Characteristic</h3>
<p>$ oscap-ssh user@host 22 oval collect [options] INPUT_CONTENT</p>
<p>Supported options are: <br/> --id <br/> --syschar <br/> --variables <br/> --skip-validation</p>
<p>Specific option for oscap-ssh (must be first argument): <br/> --sudo</p>
 <h3>Environment variables</h3>
<p>oscap-ssh checks out the SSH_ADDITIONAL_OPTIONS environment variable, and pastes its contents into the command-line of ssh to the location where options are expected. Supply the variable in form of a string that corresponds to a section of the ssh command-line and that consists of options you want to pass.</p>
 <h3>Using --local-files option</h3>
<p>The oscap-ssh command supports the --local-files option, but it isn't possible to pass './' and '../' as an argument. Use a full directory path instead.</p>
 <h2>EXAMPLE USAGE</h2> <h3>Simple XCCDF evaluation</h3>
<p>The following command evaluates a remote Fedora machine as root. HTML report is written out as report.html on the local machine. Can be executed from any machine that has ssh, scp and bash. The local machine does not need to have openscap installed. It also uses the SSH_ADDITIONAL_OPTIONS variable to configure ssh in such way that contents of the known_hosts file are ignored.</p>
<p>$ export SSH_ADDITIONAL_OPTIONS=&quot;-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null&quot; $ oscap-ssh root@192.168.1.13 22 xccdf eval --profile xccdf_org.ssgproject.content_profile_common --report report.html /usr/share/xml/scap/ssg/content/ssg-fedora-ds.xml</p>
 <h3>XCCDF Evaluation with tailoring file</h3>
<p>The following command uses a tailoring file and also copies back ARF and XCCDF results. The tailoring file is automatically copied from local machine to remote.</p>
<p>$ oscap-ssh --sudo oscap-user@192.168.1.13 22 xccdf eval --profile xccdf_org.ssgproject.content_profile_common --report report.html --results results.xml --results-arf arf.xml --tailoring-file ssg-fedora-ds-tailoring.xml /usr/share/xml/scap/ssg/content/ssg-fedora-ds.xml</p>
 <h3>Running remotely as root</h3>
<p>Note that the openscap scanner is best run by the 'root' user as in the first example above. To do this, the &quot;PermitRootLogin&quot; directive must be enabled in /etc/ssh/sshd_config, which is itself a security violation. A safer approach is to enable a non-privileged user ('oscap-user' in the second example above) to run only the oscap binary as root (with the '--sudo' flag) by updating the remote machine's 'sudoers' file or adding a file like /etc/sudoers.d/99-oscap-user: <br/> # allow oscap-user to run openscap scanner <br/> Defaults!/usr/bin/oscap !requiretty <br/> oscap-user ALL=(root) NOPASSWD: /usr/bin/oscap</p>
 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Martin Preisler &lt;mpreisle@redhat.com&gt;
Šimon Lukašík &lt;slukasik@redhat.com&gt;</pre>
