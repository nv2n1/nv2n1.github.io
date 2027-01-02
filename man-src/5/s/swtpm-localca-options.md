---
title: "swtpm-localca.options(5)"
name: "swtpm-localca-options"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swtpm-localca-options/"
description: "swtpm-localca.options – Options file for swtpm_localca"
---

<p>swtpm-localca.options – Options file for swtpm_localca</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/swtpm-localca.options</i> contains command line options to pass to the <i>swtpm_cert</i> program and should hold options that apply to the creation of all TPM Endorsement Key (EK) and platform certificates.</p>
<p>Users may write their own options into <i>${XDG_CONFIG_HOME}/swtpm-localca.options</i> or if XDG_CONFIG_HOME is not set it may be in <i>${HOME}/.config/swtpm-localca.options</i>.</p> <h2>EXAMPLE</h2>
<p>An example <i>swtpm-localca.options</i> file may look as follows:</p>

<pre>  --platform-manufacturer Fedora
  --platform-version 2.1
  --platform-model QEMU
</pre> <h2>SEE ALSO</h2>
<p><b>swtpm_localca</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Stefan Berger &lt;stefanb@linux.vnet.ibm.com&gt;</p>
