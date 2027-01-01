---
title: "oscap-im(8)"
name: "oscap-im"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-im/"
description: "oscap-im – Tool for building hardened bootable container images"
---

<p>oscap-im – Tool for building hardened bootable container images</p>
 <h2>DESCRIPTION</h2>
<p>The oscap-im tool is a convenience script that makes building hardened bootable container images easier. This tool is designed to be used during the build of the bootable container image. Include oscap-im in your Containerfile that will be used to build your bootable container image. The oscap-im runs oscap tool on a given container image.</p>
<p>The oscap-im tool can't be used anywhere else than in a Containerfile.</p>
 <h2>USAGE</h2>
<p>oscap-im [OPTION...] DATASTREAM_FILE</p>
<p>Usage of the tool mimics usage and options of <a href="/docs/linux/man/8-oscap/">oscap</a>(8) tool.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--profile PROFILE_ID</b></dt> 

</dl>
<p>ID of the profile to be evaluated.</p>
<dl> 
<dt><b>--tailoring-file TAILORING_FILE</b></dt> 

</dl>
<p>Use given file for XCCDF tailoring. Select profile from tailoring file to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</p>
<dl> 
<dt><b>--tailoring-id COMPONENT_REF_ID</b></dt> 

</dl>
<p>Use tailoring component in input source data stream for XCCDF tailoring. The tailoring component must be specified by its Ref-ID (value of component-ref/@id attribute in input source data stream). Select profile from tailoring component to apply using --profile. If both --tailoring-file and --tailoring-id are specified, --tailoring-file takes priority.</p>
<dl> 
<dt><b>--results-arf FILE</b></dt> 

</dl>
<p>Writes results to a given FILE in Asset Reporting Format.</p>
<dl> 
<dt><b>--report FILE</b></dt> 

</dl>
<p>Write HTML report into FILE.</p>
 <h2>REPORTING BUGS</h2>
<pre>Please report bugs using https://github.com/OpenSCAP/openscap/issues
</pre> <h2>AUTHORS</h2>
<pre>Jan Černý &lt;jcerny@redhat.com&gt;</pre>
